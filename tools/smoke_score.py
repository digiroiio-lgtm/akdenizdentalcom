"""Internal smoke test + score (0-100) for the site: SEO, internal links, breadcrumb, robots, AI visibility, FAQ, guides.
Read-only for site/. Writes seo-content/smoke/report.html (Turkish) and appends to seo-content/smoke/history.json.

Usage: python3 tools/smoke_score.py site [--live] [--drafts] [--out DIR]
  --live    also open every sitemap URL on the live site and sample pages with AI bot names (about a minute)
  --drafts  also check the unpublished price guides (never part of the score)
Exit code 1 when a critical error is found (result "KALDI"), whatever the score is.
"""
import collections, concurrent.futures as cf, datetime, html, json, pathlib, re, subprocess, sys, time, urllib.parse as up, urllib.robotparser
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from page_lang import HIDDEN, content_lang, folder_lang, read_sitemaps, slug_of

ARGS = sys.argv[1:]; ROOT = pathlib.Path(ARGS[0]); REPO = pathlib.Path(__file__).resolve().parent.parent
LIVE, DRAFTS = "--live" in ARGS, "--drafts" in ARGS
OUT = pathlib.Path(ARGS[ARGS.index("--out") + 1]) if "--out" in ARGS else REPO / "seo-content" / "smoke"
BASE = "https://akdenizdental.com"; LANGS = ["en", "de", "pl", "ro", "ru"]
LNAME = dict(en="İngilizce", de="Almanca", pl="Lehçe", ro="Romence", ru="Rusça")
BOTS = ["Googlebot", "Bingbot", "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "PerplexityBot", "Google-Extended"]
# Coordinator per language (same table as TODO.md, "WhatsApp danışman hatları")
WHATSAPP = {"en": ("905412483562", "Elif"), "pl": ("905077054049", "Joann"), "ru": ("905549874049", "Алиман"),
            "ro": ("905412483530", "Sorina"), "de": ("905074524049", "Dilek")}
DOCTORS = {"ali-burak-bozkurt", "ali-burak-kacmaz", "ayse-boharali", "ayse-kuskacmaz", "duygu-kolay-toklu", "funda-ozen", "mehmet-buyuktarakci",
           "mehmet-onur-merey", "mustafa-akca", "omer-isen", "ozer-ilhan", "selen-elif-merey"}
TREAT = {"dental-implants", "all-on-4", "all-on-6", "hollywood-smile", "zirconium-crowns", "e-max"}
CORE = {"index", "our-history", "our-team", "before-after", "faq", "services", "contact-us", "clinic-gallery", "akdeniz-dental-lab", "blog",
        "dental-finance-turkey", "privacy-policy", "cookie-policy"}
NOT_SOURCE = re.compile(r"akdenizdental\.|google\.|whatsapp|wa\.me|youtube|facebook|instagram|trustpilot|ideal4finance|tiktok|linkedin")

# section -> (title, points, what it means). Points add up to 100.
SECTIONS = {
 "seo": ("Temel SEO", 20), "link": ("İç linkler", 15), "crumb": ("Breadcrumb (sayfa yolu)", 10), "robots": ("robots.txt ve erişim", 10),
 "ai": ("Yapay zekâ görünürlüğü", 20), "faq": ("SSS", 10), "guide": ("Rehberler (yazılar)", 15)}
# rule -> (section, weight inside the section, label, what to do)
RULES = {
 "title_len": ("seo", 15, "Başlık 10–60 karakter", "Uzun başlıkları kısalt"),
 "title_uniq": ("seo", 10, "Başlık başka sayfayla aynı değil", "Tekrar eden başlıkları ayır"),
 "desc_len": ("seo", 15, "Açıklama 70–160 karakter", "Google açıklamasını uygun uzunluğa getir"),
 "desc_uniq": ("seo", 5, "Açıklama başka sayfayla aynı değil", "Tekrar eden açıklamaları ayır"),
 "h1": ("seo", 15, "Sayfada tek ana başlık (H1)", "Eksik veya fazla ana başlığı düzelt"),
 "canon": ("seo", 15, "Sayfa Google'a kendi adresini gösteriyor", "Canonical adresini düzelt"),
 "hreflang": ("seo", 15, "Dil bağlantıları tam ve karşılıklı", "Dil bağlantılarını düzelt"),
 "htmllang": ("seo", 5, "Sayfanın dil etiketi doğru", "Dil etiketini düzelt"),
 "sitemap": ("seo", 5, "Site haritasında var", "Site haritasına ekle"),
 "link_ok": ("link", 35, "Bütün iç linkler doğrudan açılıyor", "Kırık veya yönlenen linkleri düzelt"),
 "link_in1": ("link", 25, "Sayfa içinden en az 1 link alıyor", "Bu sayfalara başka sayfalardan link ver"),
 "link_in3": ("link", 15, "Sayfa içinden en az 3 link alıyor", "Az link alan sayfalara ek link ver"),
 "link_lang": ("link", 25, "Metin içi linkler aynı dilde", "Başka dile giden linkleri düzelt"),
 "bc_has": ("crumb", 30, "Google için sayfa yolu var (tek)", "Sayfa yolu bilgisini ekle"),
 "bc_valid": ("crumb", 25, "Sıra, isim ve adresler doğru biçimde", "Sayfa yolunun biçimini düzelt"),
 "bc_target": ("crumb", 25, "Yol açılan sayfalardan geçip bu sayfada bitiyor", "Sayfa yolundaki adresleri düzelt"),
 "bc_visible": ("crumb", 20, "Sayfa yolu ziyaretçiye de görünüyor", "Görünür sayfa yolu ekle"),
 "rb_bots": ("robots", 50, "Google ve yapay zekâ botlarına izin var", "robots.txt iznini aç"),
 "rb_map": ("robots", 15, "robots.txt site haritasını gösteriyor", "robots.txt'ye site haritasını ekle"),
 "rb_meta": ("robots", 35, "Sayfa botlara gizlenmemiş", "Gizleme etiketini kaldır"),
 "ai_llms": ("ai", 20, "llms.txt listesinde var", "llms.txt listesini güncelle"),
 "ai_facts": ("ai", 10, "llms.txt klinik bilgilerini içeriyor", "Adres, telefon ve dilleri ekle"),
 "ai_clinic": ("ai", 15, "Sayfa klinik kimliğine bağlı", "Klinik bilgisini sayfaya bağla"),
 "ai_question": ("ai", 15, "Soru biçiminde alt başlık var", "Hastanın sorduğu soruyla alt başlık ekle"),
 "ai_date": ("ai", 15, "Güncelleme tarihi botlara bildiriliyor", "Güncelleme tarihini ekle"),
 "ai_review": ("ai", 15, "Tedavi ve yazılarda doktor onayı var", "Metni bir doktora okutup onayını ekle"),
 "ai_person": ("ai", 10, "Doktor sayfasında doktor kimliği var", "Doktor kimlik bilgisini ekle"),
 "faq_has": ("faq", 30, "En az 3 soru var", "Sayfaya SSS ekle"),
 "faq_one": ("faq", 15, "Google'a tek ve eksiksiz SSS veriliyor", "SSS verisini tekleştir"),
 "faq_match": ("faq", 30, "Google'a verilen SSS sayfadakiyle aynı", "SSS verisini sayfadaki metinle eşitle"),
 "faq_lang": ("faq", 15, "SSS sayfanın dilinde", "SSS dilini düzelt"),
 "faq_dup": ("faq", 10, "Aynı soru iki kez yok", "Tekrar eden soruyu çıkar"),
 "g_words": ("guide", 20, "En az 600 kelime", "Kısa yazıları genişlet"),
 "g_h2": ("guide", 15, "En az 3 alt başlık", "Alt başlık ekle"),
 "g_treat": ("guide", 20, "Aynı dildeki tedavi sayfasına link", "Tedavi sayfasına link ekle"),
 "g_links": ("guide", 10, "En az 3 iç link", "İç link ekle"),
 "g_source": ("guide", 20, "Dış kaynak gösteriyor", "Güvenilir bir tıbbi kaynak ekle"),
 "g_wa": ("guide", 10, "WhatsApp düğmesi doğru danışmana gidiyor", "WhatsApp düğmesini düzelt"),
 "g_alt": ("guide", 5, "Görsellerin açıklaması var", "Görsel açıklaması ekle")}

def plain(s): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()
def norm(s): return re.sub(r"[\W_]+", "", plain(s).lower())
def url_of(rel): return BASE + "/" if rel == "index" else f"{BASE}/{rel[:-6]}" if rel.endswith("/index") else f"{BASE}/{rel}"
def key(u): return u.split("#")[0].split("?")[0].rstrip("/")
def typ(s): return "doktor" if s in DOCTORS else "tedavi" if s in TREAT else "ana" if s in CORE else "yazi"
def attr(tag, name): m = re.search(rf'\b{name}\s*=\s*"([^"]*)"|\b{name}\s*=\s*\'([^\']*)\'', tag, re.I); return html.unescape(m[1] if m and m[1] is not None else m[2]) if m else None
def meta(t, name):
    for m in re.findall(r"<meta\b[^>]*>", t, re.I):
        if (attr(m, "name") or "").lower() == name: return attr(m, "content") or ""
    return ""
def walk(o):
    if isinstance(o, list):
        for x in o: yield from walk(x)
    elif isinstance(o, dict):
        yield o
        for v in o.values(): yield from walk(v)
def is_type(o, *names): t = o.get("@type"); return any(x in names for x in (t if isinstance(t, list) else [t]))

protected = {l.strip() for l in (REPO / "seo-content/gsc_protected_pages.txt").read_text("utf-8").splitlines() if l.strip() and not l.startswith("#")}
cfg = ROOT.parent / "vercel.json"
redirected = {key(BASE + r["source"]) for r in (json.loads(cfg.read_text("utf-8")).get("redirects", []) if cfg.exists() else []) if ":" not in r["source"]}
critical = []; P = {}
for f in sorted(ROOT.rglob("*.html")):
    rel = str(f.relative_to(ROOT))[:-5]; t = re.sub(r"<!--.*?-->", "", f.read_text("utf-8", "replace"), flags=re.S); url = url_of(rel)
    nodes, bad = [], 0
    for m in re.findall(r"<script[^>]*ld\+json[^>]*>(.*?)</script>", t, re.S):
        try: nodes += list(walk(json.loads(m)))
        except ValueError: bad += 1
    code = re.sub(r"<(script|style|noscript)\b.*?</\1>", " ", t, flags=re.S)
    body = code.split("</header>", 1)[-1].split("<footer", 1)[0]
    base = (re.search(r'<base[^>]*href="([^"]+)"', t) or [0, url])[1]
    def links(s): return [up.urljoin(base, html.unescape(h.strip())) for h in re.findall(r'<a\b[^>]*?\bhref="([^"#][^"]*)"', s)]
    P[rel] = dict(url=url, lang=content_lang(rel), slug=slug_of(rel), typ=typ(slug_of(rel)), t=t, code=code, body=body, nodes=nodes, badld=bad,
        title=plain((re.findall(r"<title>(.*?)</title>", t, re.S) or [""])[0]), desc=meta(t, "description"), robots=meta(t, "robots").lower(),
        canon=next((attr(x, "href") for x in re.findall(r"<link\b[^>]*>", t) if attr(x, "rel") == "canonical"), ""),
        hre=[(attr(x, "hreflang"), attr(x, "href")) for x in re.findall(r"<link\b[^>]*>", t) if attr(x, "hreflang")],
        alllinks=links(code), links=links(body), text=norm(code))
I = {r: p for r, p in P.items() if p["slug"] != "thank-you" and r not in HIDDEN}
URLS = {key(p["url"]): r for r, p in P.items()}

R = collections.defaultdict(lambda: [0, 0]); F = collections.defaultdict(list)      # (rule, lang) -> [pass, total]; rule -> [(rel, why)]
def mark(rule, rel, ok, why=""):
    c = R[rule, I[rel]["lang"]]; c[0] += bool(ok); c[1] += 1
    if not ok: F[rule].append((rel, str(why)[:140]))
def mark_all(rule, ok, why=""):
    for l in LANGS: R[rule, l][0] += bool(ok); R[rule, l][1] += 1
    if not ok: F[rule].append(("(bütün site)", why))

def internal(u): return up.urlparse(u).netloc in ("akdenizdental.com", "www.akdenizdental.com")
def is_file(u): return bool(re.search(r"\.(?!html$)\w{2,5}$", up.urlparse(u).path))
def link_state(u):
    k = key(u.replace("//www.", "//"))
    if is_file(u): return "" if (ROOT / up.unquote(up.urlparse(u).path).lstrip("/")).exists() else "yok"
    if k in URLS and k not in redirected and not u.split("#")[0].split("?")[0].endswith((".html", "//")): return ""
    plainkey = re.sub(r"(/index)?\.html$", "", k)
    return "yönleniyor" if k in redirected or plainkey in URLS else "yok"
BYLANG = {(p["lang"], p["slug"]) for p in I.values()}
inbound = collections.defaultdict(set)
for r, p in I.items():
    for u in p["links"]:
        t = URLS.get(re.sub(r"(/index)?\.html$", "", key(u))) if internal(u) else None
        if t and t != r: inbound[t].add(r)

tcount = collections.Counter(p["title"] for p in I.values()); dcount = collections.Counter(p["desc"] for p in I.values())
smap = {key(u) for u in re.findall(r"<loc>([^<]+)</loc>", read_sitemaps(ROOT))}
llms = (ROOT / "llms.txt").read_text("utf-8") if (ROOT / "llms.txt").exists() else ""
llms_urls = {key(u) for u in re.findall(r"\((https?://[^)\s]+)\)", llms)}
rtxt = (ROOT / "robots.txt").read_text("utf-8") if (ROOT / "robots.txt").exists() else ""
rp = urllib.robotparser.RobotFileParser(); rp.parse(rtxt.splitlines())
STOP = {"en": r"\b(the|is|are|and|you|how|can|what|do)\b", "de": r"\b(der|die|das|ist|und|wie|ich|sie|kann|was)\b", "pl": r"\b(jest|czy|się|jak|na|nie|ile|to|są|co)\b",
        "ro": r"\b(este|și|cum|sunt|cât|de|nu|pot|ce|la)\b", "ru": r"[а-яё]{2,}"}
def guess(s): return "ru" if len(re.findall(r"[а-яё]", s.lower())) > len(s) * .3 else max(LANGS[:4], key=lambda l: len(re.findall(STOP[l], s.lower())))

for r, p in I.items():
    own = key(p["url"])
    mark("title_len", r, 10 <= len(p["title"]) <= 60, f'{len(p["title"])} karakter')
    mark("title_uniq", r, tcount[p["title"]] == 1, p["title"])
    mark("desc_len", r, 70 <= len(p["desc"]) <= 160, f'{len(p["desc"])} karakter')
    mark("desc_uniq", r, dcount[p["desc"]] == 1)
    n = len(re.findall(r"<h1\b", p["code"])); mark("h1", r, n == 1, f"{n} adet")
    mark("canon", r, key(p["canon"] or "") == own, p["canon"])
    hre = dict(p["hre"]); why = []
    if p["lang"] not in hre or key(hre.get(p["lang"]) or "") != own: why.append("kendi dili yok")
    if "x-default" not in hre: why.append("x-default yok")
    if len(hre) != len({(c, key(u or "")) for c, u in p["hre"]}): why.append("aynı kod iki farklı adrese gidiyor")  # identical repeats are harmless
    for c, u in hre.items():
        tr = URLS.get(key(u or ""))
        if tr not in I: why.append(f"{c} hedefi yok")
        elif c != "x-default" and own not in {key(x or "") for _, x in I[tr]["hre"]}: why.append(f"{c} geri link vermiyor")
    mark("hreflang", r, not why, ", ".join(why[:2]))
    mark("htmllang", r, (attr((re.findall(r"<html\b[^>]*>", p["t"]) or [""])[0], "lang") or "")[:2] == p["lang"])
    mark("sitemap", r, own in smap)
    st = sorted({(u, link_state(u)) for u in p["alllinks"] if internal(u) and link_state(u)}); mark("link_ok", r, not st, ", ".join(f"{u.replace(BASE, '')} {s}" for u, s in st[:3]))
    k = len(inbound[r]); mark("link_in1", r, k >= 1, "0 link"); mark("link_in3", r, k >= 3, f"{k} link")
    cross = sorted({URLS[key(u)] for u in p["links"] if internal(u) and key(u) in URLS and P[URLS[key(u)]]["lang"] != p["lang"]
                    and (p["lang"], P[URLS[key(u)]]["slug"]) in BYLANG})  # only an error when the page exists in this language
    mark("link_lang", r, not cross, ", ".join(cross[:3]))
    if p["slug"] != "index":
        bl = [o for o in p["nodes"] if is_type(o, "BreadcrumbList")]; mark("bc_has", r, len(bl) == 1, f"{len(bl)} adet")
        if bl:
            it = bl[0].get("itemListElement") or []; ad = [(x.get("item") or {}).get("@id") if isinstance(x.get("item"), dict) else x.get("item") for x in it]
            mark("bc_valid", r, len(it) >= 2 and [x.get("position") for x in it] == list(range(1, len(it) + 1)) and all(x.get("name") for x in it) and all(str(a or "").startswith(BASE) for a in ad[:-1]))
            mark("bc_target", r, bool(ad) and key(ad[-1] or own) == own and all(key(a or "") in URLS for a in ad[:-1]), ad[-1] if ad else "")
        vis = re.search(r'<(?:nav|div|ol|ul|section)\b[^>]*breadcrumb[^>]*>(.{0,1500})', p["code"], re.S | re.I)
        mark("bc_visible", r, bool(vis and re.search(r"<a\b|<span", vis[1])))
    hidden = re.search(r"noindex|nosnippet|max-snippet:\s*0\b", p["robots"]); mark("rb_meta", r, not hidden, p["robots"])
    if hidden: critical.append(f"Sayfa arama motorlarına kapalı: {r}")
    if p["badld"]: critical.append(f"Google'a verilen bilgi bozuk: {r}")
    mark("ai_llms", r, own in llms_urls)
    mark("ai_clinic", r, any(is_type(o, "Dentist") or str(o.get("@id", "")).endswith("#clinic") for o in p["nodes"]))
    if p["typ"] in ("tedavi", "yazi"):
        heads = [plain(x) for x in re.findall(r"<h[23]\b[^>]*>(.*?)</h[23]>", p["body"].split('id="faq"')[0], re.S)]
        mark("ai_question", r, any(h.rstrip().endswith("?") for h in heads))
        mark("ai_date", r, any(o.get("dateModified") for o in p["nodes"]))
        mark("ai_review", r, any(o.get("reviewedBy") for o in p["nodes"]))
    if p["typ"] == "doktor": mark("ai_person", r, any(is_type(o, "Person") and o.get("name") and o.get("jobTitle") for o in p["nodes"]))
    if p["slug"] != "blog":
        fp = [o for o in p["nodes"] if is_type(o, "FAQPage")]; qa = [(q.get("name") or "", (q.get("acceptedAnswer") or {}).get("text") or "") for o in fp for q in (o.get("mainEntity") or [])]
        mark("faq_has", r, len(qa) >= 3, f"{len(qa)} soru")
        if qa:
            mark("faq_one", r, len(fp) == 1 and all(q and a for q, a in qa), f"{len(fp)} SSS verisi")
            miss = [q for q, a in qa if norm(q) not in p["text"] or norm(a) not in p["text"]]; mark("faq_match", r, not miss, f"{len(miss)}/{len(qa)} farklı: {miss[0] if miss else ''}")
            g = guess(" ".join(q + " " + a for q, a in qa)); mark("faq_lang", r, g == p["lang"], g)
            vis = [norm(x) for x in re.findall(r'<(?:button|h[2-6])\b[^>]*>(.*?)</(?:button|h[2-6])>', p["body"], re.S) if plain(x).endswith("?")]
            # a <button> inside its own <h2> is one question, so only count repeated buttons
            btn = collections.Counter(norm(x) for x in re.findall(r"<button\b[^>]*>(.*?)</button>", p["body"], re.S) if plain(x).endswith("?"))
            dup = [q for q, _ in qa if btn[norm(q)] > 1] or [q for q, n in collections.Counter(norm(q) for q, _ in qa).items() if n > 1]; mark("faq_dup", r, not dup, dup[0] if dup else "")
    # WhatsApp: every button must reach the coordinator of the page language
    num, name = WHATSAPP[p["lang"]]
    seen = [(re.sub(r"\D", "", up.unquote(m[0])), up.unquote_plus(m[1])) for m in re.findall(r'(?:api\.whatsapp\.com/send/?\?phone=|wa\.me/)([%+\dBb]*\d)(?:[^"\']*?text=([^&"\']*))?', p["t"])]
    seen = [(re.sub(r"^2?B?(?=90)", "", n), t) for n, t in seen]
    js = re.search(r"whatsapp_se_btn_phone *= *'([^']*)'.*?whatsapp_se_btn_msg *= *'([^']*)'", p["t"], re.S)
    if js: seen.append((re.sub(r"\D", "", js[1]), js[2]))
    wrong = [n for n, t in seen if n != num or (t and name not in t)]
    if wrong: critical.append(f"WhatsApp yanlış danışmana gidiyor: {r} ({LNAME[p['lang']]} metin, numara {wrong[0]})")
    if not seen: critical.append(f"WhatsApp düğmesi yok: {r}")
    if p["typ"] == "yazi":
        words = len(re.findall(r"[^\W\d_]{2,}", plain(p["body"]))); mark("g_words", r, words >= 600, f"{words} kelime")
        n = len(re.findall(r"<h2\b(?![^>]*accordion)", p["body"])); mark("g_h2", r, n >= 3, f"{n} alt başlık")
        targets = {URLS[key(u)] for u in p["links"] if internal(u) and key(u) in URLS} - {r}
        mark("g_treat", r, any(P[x]["typ"] == "tedavi" and P[x]["lang"] == p["lang"] for x in targets)); mark("g_links", r, len(targets) >= 3, f"{len(targets)} link")
        mark("g_source", r, any(u.startswith("http") and not NOT_SOURCE.search(up.urlparse(u).netloc) for u in p["links"]))
        mark("g_wa", r, bool(seen) and not wrong)
        noalt = [x for x in re.findall(r"<img\b[^>]*>", p["body"]) if not re.search(r"facebook\.com/tr|yandex\.ru/watch|1x1", x) and not (attr(x, "alt") or "").strip()]; mark("g_alt", r, not noalt, f"{len(noalt)} görsel")

blocked = [b for b in BOTS if not all(rp.can_fetch(b, p["url"]) for p in I.values())] if rtxt else ["robots.txt yok"]
mark_all("rb_bots", not blocked, ", ".join(blocked)); mark_all("rb_map", f"Sitemap: {BASE}/sitemap.xml" in rtxt)
if blocked: critical.append("Engellenen bot: " + ", ".join(blocked))
fact = [n for n, x in (("adres", "07100"), ("telefon", "+90"), ("e-posta", "@akdenizdental.com"), ("diller", "Languages:"), ("çalışma saatleri", "Opening hours")) if x not in llms]
mark_all("ai_facts", not fact, "eksik: " + ", ".join(fact))
extra = sorted(smap - {key(p["url"]) for p in I.values()}); dead = sorted(u for u in llms_urls if u.startswith(BASE) and u not in URLS)
if extra: critical.append(f"Site haritasında olmayan sayfa: {extra[0]}")
if dead: F["ai_llms"].append(("llms.txt", f"olmayan adres: {dead[0]}"))

live_note = "Canlı deneme yapılmadı."
if LIVE:
    end = time.time() + 70
    def get(job):
        u, ua = job; got = "cevap yok"
        while time.time() < end:
            h = subprocess.run(["curl", "-sI", "-m", "8", "-A", ua, u], capture_output=True, text=True).stdout.lower()
            if "server: vercel" in h:
                got = h.split()[1]
                if got == "200" and "x-robots-tag" in h and "noindex" in h: got = "200 ama gizli"
                if got not in ("429", "503"): break
            time.sleep(1)
        return u, ua, got
    jobs = [(u or BASE, "Mozilla/5.0 smoke") for u in sorted(smap)] + [(u, b) for b in BOTS for u in (BASE + "/", BASE + "/dental-implants", BASE + "/de/all-on-4", BASE + "/llms.txt", BASE + "/robots.txt")]
    with cf.ThreadPoolExecutor(12) as ex: res = list(ex.map(get, jobs))
    fail = [x for x in res if x[2] != "200"]; critical += [f"Canlıda açılmıyor: {u} ({s}{'' if 'smoke' in b else ', ' + b})" for u, b, s in fail]
    live_note = f"Canlı deneme: site haritasındaki {len(smap)} sayfa ve {len(BOTS)} bot adıyla {len(res) - len(smap)} istek. Sorunlu: {len(fail)}. Bot adıyla istek attık; gerçek botun kendi adresinden gelişini deneyemeyiz."

# ---- scores
def sec_score(sec, langs):
    w = got = 0
    for k, (s, weight, *_ ) in RULES.items():
        if s != sec: continue
        a = sum(R[k, l][0] for l in langs); b = sum(R[k, l][1] for l in langs)
        if b: w += weight; got += weight * a / b
    return 100 * got / w if w else 100.0
S = {s: round(sec_score(s, LANGS), 1) for s in SECTIONS}; SL = {l: {s: round(sec_score(s, [l]), 1) for s in SECTIONS} for l in LANGS}
tot = lambda d: round(sum(d[s] * SECTIONS[s][1] for s in SECTIONS) / 100, 1)
TOTAL = tot(S); TL = {l: tot(SL[l]) for l in LANGS}; critical = list(dict.fromkeys(critical)); VERDICT = "KALDI" if critical else "GEÇTİ"
todo = []
for k, (s, w, label, fix) in RULES.items():
    a = sum(R[k, l][0] for l in LANGS); b = sum(R[k, l][1] for l in LANGS)
    if b and a < b:
        ws = sum(RULES[x][1] for x in RULES if RULES[x][0] == s and sum(R[x, l][1] for l in LANGS))
        todo.append(dict(rule=k, sec=s, label=label, fix=fix, ok=a, n=b, loss=round(SECTIONS[s][1] * w / ws * (1 - a / b), 2), prot=sum(r in protected for r, _ in F[k]), pages=F[k]))
todo.sort(key=lambda x: -x["loss"])

drafts = []
if DRAFTS:
    for f in sorted((REPO / "seo-content/drafts").glob("*-implant-fiyat-rehberi.html")):
        l = f.name.split("-")[2]
        if l == "pl": continue                                    # not published on .com by decision
        if (m := re.search(r"<th>Adres</th><td>[^<]*?\.com/([^<]+)<", f.read_text("utf-8"))) and m[1] in P: continue   # already published
        t = f.read_text("utf-8"); main = t.split("Sayfa metni burada başlıyor")[-1]; cell = lambda n: plain((re.search(rf"<th>{n}</th><td[^>]*>(.*?)</td>", t) or [0, ""])[1])
        ro = re.sub(r'<(p|div) class="(tr|mut)">.*?</\1>', "", main, flags=re.S); slug = cell("Adres").split(".com/")[-1]
        chk = [("Boş yer yok", 'class="wait"' not in main and "____" not in main), ("Başlık en çok 60", 0 < len(cell("Başlık")) <= 60), ("Açıklama 70–160", 70 <= len(cell("Açıklama")) <= 160),
               ("Tek ana başlık", len(re.findall(r"<h1\b", main)) == 1), ("En az 3 soru", len(re.findall(r"<h3\b", ro)) >= 3), ("En az 600 kelime", len(re.findall(r"[^\W\d_]{2,}", plain(ro))) >= 600),
               ("Tedavi linkleri işaretli", main.count("<a>") >= 3), ("Dili doğru", guess(plain(ro)) == l), ("Adres sitede boş", key(BASE + "/" + slug) not in URLS)]
        drafts.append(dict(lang=l, slug=slug, checks=chk))

# ---- history + report
OUT.mkdir(parents=True, exist_ok=True); hf = OUT / "history.json"; hist = json.loads(hf.read_text("utf-8")) if hf.exists() else []
sha = subprocess.run(["git", "-C", str(REPO), "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
prev = hist[-1] if hist else None; now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
hist.append(dict(date=now, commit=sha, live=LIVE, total=TOTAL, verdict=VERDICT, critical=len(critical), sections=S, langs=TL))
hf.write_text(json.dumps(hist[-100:], ensure_ascii=False, indent=1) + "\n", "utf-8")
E = html.escape; tr = lambda x: f"{x:g}".replace(".", ","); col = lambda x: "g" if x >= 90 else "y" if x >= 70 else "r"
def diff(a, b): return "" if b is None else "aynı" if abs(a - b) < .05 else f"{'+' if a > b else '−'}{tr(round(abs(a - b), 1))}"
def pages(x): return "".join(f"<li>{E(url_of(r).replace(BASE, '') if r in P else r)}{' <b class=p>trafik alıyor</b>' if r in protected else ''}{' <i>' + E(w) + '</i>' if w else ''}</li>" for r, w in x)
rows = "".join(f"<tr><td>{t}</td><td class=n>{w}</td><td class='n {col(S[s])}'><b>{tr(S[s])}</b></td>" + "".join(f"<td class='n {col(SL[l][s])}'>{tr(round(SL[l][s]))}</td>" for l in LANGS) + f"<td class=n>{diff(S[s], prev['sections'].get(s)) if prev else 'ilk ölçüm'}</td></tr>" for s, (t, w) in SECTIONS.items())
rows += f"<tr class=sum><td>Toplam</td><td class=n>100</td><td class='n {col(TOTAL)}'><b>{tr(TOTAL)}</b></td>" + "".join(f"<td class='n {col(TL[l])}'>{tr(round(TL[l]))}</td>" for l in LANGS) + f"<td class=n>{diff(TOTAL, prev['total']) if prev else 'ilk ölçüm'}</td></tr>"
items = "".join(f"<details><summary><span class=l>−{tr(x['loss'])}</span> <b>{E(x['fix'])}</b><small>{SECTIONS[x['sec']][0]} · {x['n'] - x['ok']} / {x['n']} sayfa{' · ' + str(x['prot']) + ' tanesi trafik alıyor' if x['prot'] else ''}</small></summary><p>Kural: {E(x['label'])}</p><ul>{pages(x['pages'])}</ul></details>" for x in todo)
okl = "".join(f"<li>{E(RULES[k][2])} <small>({SECTIONS[RULES[k][0]][0]})</small></li>" for k in RULES if any(R[k, l][1] for l in LANGS) and k not in {x["rule"] for x in todo})
dr = "" if not drafts else "<h2>Fiyat rehberi taslakları</h2><p>Yayında olmadıkları için puana katılmaz. Doktor okuması ve yayın onayı ayrıca gerekir.</p><div class=s><table><tr><th>Kontrol</th>" + "".join(f"<th>{LNAME[d['lang']]}</th>" for d in drafts) + "</tr>" + "".join(f"<tr><td>{n}</td>" + "".join(f"<td class='{'g' if d['checks'][i][1] else 'r'}'>{'Tamam' if d['checks'][i][1] else 'Eksik'}</td>" for d in drafts) + "</tr>" for i, (n, _) in enumerate(drafts[0]["checks"])) + "</table></div>"
crit = f"<div class='card bad'><h2>Önce bunlar: {len(critical)} kritik hata</h2><ul>" + "".join(f"<li>{E(c)}</li>" for c in critical[:40]) + "</ul></div>" if critical else ""
(OUT / "report.html").write_text(f"""<!doctype html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Site sağlık raporu</title><style>
:root{{color-scheme:light dark;--bg:#f6f7f9;--c:#fff;--t:#1b2430;--m:#5c6675;--b:#dde2e9;--g:#17693c;--gb:#e2f3e8;--y:#7a5200;--yb:#fdf1d2;--r:#a3261d;--rb:#fce5e2}}
@media(prefers-color-scheme:dark){{:root{{--bg:#12161c;--c:#1b212a;--t:#e8ecf1;--m:#a3adba;--b:#313a46;--g:#8fdcae;--gb:#173524;--y:#f3cf7a;--yb:#3a2e10;--r:#ffaaa1;--rb:#431d1a}}}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--t);font:16px/1.55 system-ui,sans-serif}}main{{max-width:960px;margin:auto;padding:28px 16px 60px}}h1{{font-size:26px;margin:0 0 4px}}h2{{font-size:20px;margin:32px 0 8px}}p{{margin:6px 0}}small,.mut{{color:var(--m)}}
.top{{display:flex;gap:18px;align-items:center;flex-wrap:wrap;margin:18px 0}}.big{{font-size:52px;font-weight:700;line-height:1}}.v{{padding:5px 12px;border-radius:6px;font-weight:700}}.card{{background:var(--c);border:1px solid var(--b);border-radius:8px;padding:4px 16px 12px}}.bad{{background:var(--rb);border-color:var(--r)}}.bad h2{{margin-top:12px}}
.s{{overflow-x:auto;background:var(--c);border:1px solid var(--b);border-radius:8px}}table{{border-collapse:collapse;width:100%}}th,td{{text-align:left;padding:9px 10px;border-bottom:1px solid var(--b)}}th{{font-size:13px;color:var(--m)}}.n{{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}}th.n{{text-align:right}}.sum td{{font-weight:700;border-bottom:0}}
.g{{color:var(--g);background:var(--gb)}}.y{{color:var(--y);background:var(--yb)}}.r{{color:var(--r);background:var(--rb)}}details{{background:var(--c);border:1px solid var(--b);border-radius:8px;margin:8px 0;padding:10px 14px}}summary{{cursor:pointer}}summary small{{display:block;margin-left:58px}}.l{{display:inline-block;min-width:44px;color:var(--r);font-weight:700;font-variant-numeric:tabular-nums}}
ul{{padding-left:20px;margin:8px 0}}li{{overflow-wrap:anywhere;margin:3px 0}}details ul{{max-height:320px;overflow:auto;font-size:14px}}.p{{color:var(--y);font-size:12px}}i{{color:var(--m);font-style:normal}}</style></head><body><main>
<h1>Site sağlık raporu</h1><p class="mut">akdenizdental.com · {now} · {len(I)} sayfa</p>
<div class="top"><div class="big">{tr(TOTAL)}<small style="font-size:20px"> / 100</small></div><span class="v {'r' if critical else 'g'}">{VERDICT}</span></div>
{crit}<h2>Bölüm ve dil puanları</h2><div class="s"><table><tr><th>Bölüm</th><th class=n>Ağırlık</th><th class=n>Puan</th>{''.join(f'<th class=n>{LNAME[l]}</th>' for l in LANGS)}<th class=n>Önceye göre</th></tr>{rows}</table></div>
<p class="mut">Yeşil 90 ve üstü, sarı 70–89, kırmızı 70 altı. Kritik hata varsa puan yüksek olsa da sonuç KALDI olur.</p>
<h2>Yapılacaklar, puan etkisine göre</h2><p class="mut">Soldaki sayı, eksik tamamlanınca toplam puana gelecek katkı. Satıra dokununca sayfalar açılır. “Trafik alıyor” yazan sayfalara onayınız olmadan dokunulmaz.</p>{items}
{dr}<h2>Sorunsuz geçenler</h2><div class="card"><ul>{okl}</ul></div>
<h2>Bu puan neyi ölçmez?</h2><p>Sitenin iç kalitesini ölçer. Google sırasını, ziyaret sayısını veya yapay zekânın sizi kaç kez önerdiğini ölçmez.</p><p class="mut">{E(live_note)}</p></main></body></html>""", "utf-8")
print(f"{VERDICT}  {TOTAL}/100  sayfa {len(I)}  kritik {len(critical)}\n" + "\n".join(f"  {SECTIONS[s][0]:28}{S[s]:6}  " + " ".join(f"{l}:{SL[l][s]:.0f}" for l in LANGS) for s in SECTIONS))
for c in critical[:12]: print("  !!", c)
for x in todo: print(f"  -{x['loss']:<5} {x['label']}  {x['n'] - x['ok']}/{x['n']} (trafik {x['prot']}) örn: {'; '.join(r + ' ' + w for r, w in x['pages'][:3])[:230]}")
for d in drafts: print("  taslak", d["lang"], "eksik:", [n for n, ok in d["checks"] if not ok])
print(" ", live_note); sys.exit(1 if critical else 0)
