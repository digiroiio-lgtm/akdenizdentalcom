"""Build site/404.html: shown by Vercel for every address that does not exist. One block per language; the page shows
the language of the wrong address (/de/… -> German), English otherwise. No outside files except the logo and icon.
Usage: python3 tools/page_404.py site
"""
import html, pathlib, sys, urllib.parse as U
e = html.escape
L = {  # name, title, text, home label, home, treatments label, treatments, WhatsApp label, number, message
 "en": ("English", "Page not found", "This address does not exist or the page has moved. Go to the home page or ask us on WhatsApp.", "Home page", "/", "Treatments", "/services", "Ask on WhatsApp", "905412483562", "Hello Elif! Can I get detailed information about treatments? (EN-404)"),
 "de": ("Deutsch", "Seite nicht gefunden", "Diese Adresse gibt es nicht oder die Seite ist umgezogen. Gehen Sie zur Startseite oder fragen Sie uns auf WhatsApp.", "Startseite", "/de", "Behandlungen", "/de/zahnbehandlungen", "Auf WhatsApp fragen", "905074524049", "Hallo Dilek! Kann ich detaillierte Informationen über Behandlungen erhalten? (DE-404)"),
 "pl": ("Polski", "Nie znaleziono strony", "Ten adres nie istnieje lub strona została przeniesiona. Przejdź na stronę główną albo napisz do nas na WhatsApp.", "Strona główna", "/pl", "Leczenie", "/pl/services", "Napisz na WhatsApp", "905353998999", "Dzień dobry, Pani Joanno! Czy mogę uzyskać szczegółowe informacje o leczeniu? (PL-404)"),
 "ro": ("Română", "Pagina nu a fost găsită", "Această adresă nu există sau pagina a fost mutată. Mergeți la pagina principală sau scrieți-ne pe WhatsApp.", "Pagina principală", "/ro", "Tratamente", "/ro/tratamente", "Scrieți pe WhatsApp", "905412483530", "Bună, Sorina! Pot obține informații detaliate despre tratamente? (RO-404)"),
 "ru": ("Русский", "Страница не найдена", "Такого адреса нет или страница переехала. Перейдите на главную страницу или напишите нам в WhatsApp.", "Главная", "/ru", "Лечение", "/ru/lechenie", "Написать в WhatsApp", "905549874049", "Здравствуйте, Алиман! Могу ли я получить подробную информацию о лечении? (RU-404)"),
 "nl": ("Nederlands", "Pagina niet gevonden", "Dit adres bestaat niet of de pagina is verplaatst. Ga naar de homepage of stel je vraag via WhatsApp. We antwoorden in het Engels.", "Homepage", "/nl", "Prijzen", "/nl/prijzen-tandarts-turkije", "Vraag via WhatsApp", "905412483562", "Hallo Elif, ik wil graag een gratis behandelplan en een prijs. (NL-404)"),
 "pt": ("Português", "Página não encontrada", "Este endereço não existe ou a página mudou de lugar. Vá à página inicial ou escreva-nos no WhatsApp.", "Página inicial", "/pt", "Preços", "/pt/precos-dentista-turquia", "Escrever no WhatsApp", "905016920749", "Olá Thuani, gostaria de receber um plano de tratamento gratuito e um preço. O que preciso de enviar? (PT-404)"),
 "es": ("Español", "Página no encontrada", "Esta dirección no existe o la página ha cambiado de sitio. Ve a la página de inicio o escríbenos por WhatsApp.", "Página de inicio", "/es", "Precios", "/es/precios-dentista-turquia", "Escribir por WhatsApp", "905016920749", "Hola Thuani, me gustaría recibir un plan de tratamiento gratis y un precio. ¿Qué necesitas que te envíe? (ES-404)")}
wa = lambda n, m: f"https://api.whatsapp.com/send/?phone=%2B{n}&text={U.quote_plus(m)}&type=phone_number&app_absent=0"
blocks = "\n".join(f'''<section lang="{l}" data-l="{l}"{"" if l == "en" else " hidden"}>
<h1>{e(t)}</h1>
<p>{e(p)}</p>
<div class="b"><a class="m" href="{h}">{e(hl)}</a><a class="o" href="{tr}">{e(trl)}</a><a class="w" href="{e(wa(n, m))}" target="_blank" rel="noopener">{e(wl)}</a></div>
</section>''' for l, (_, t, p, hl, h, trl, tr, wl, n, m) in L.items())
nav = "".join(f'<a href="{v[4]}" hreflang="{l}" lang="{l}">{v[0]}</a>' for l, v in L.items())
page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Page not found | Akdeniz Dental Clinic</title>
<link rel="icon" href="/images/fevicon.png">
<style>
*{{box-sizing:border-box}}body{{margin:0;min-height:100vh;display:flex;flex-direction:column;background:#edf2fb;color:#12275a;font:17px/1.6 "Plus Jakarta Sans",system-ui,-apple-system,"Segoe UI",sans-serif}}
header{{background:#fff;padding:18px 24px;text-align:center}}header img{{width:218px;height:auto;display:inline-block}}
main{{flex:1;display:flex;align-items:center;justify-content:center;padding:32px 20px}}section{{max-width:640px;text-align:center}}section[hidden]{{display:none}}
h1{{font-size:clamp(28px,6vw,42px);line-height:1.2;color:#164293;margin:0 0 12px}}p{{margin:0 0 26px}}
.b{{display:flex;flex-wrap:wrap;gap:12px;justify-content:center}}.b a{{min-height:48px;padding:11px 24px;border-radius:999px;font-weight:700;text-decoration:none;border:2px solid #164293}}
.m{{background:#164293;color:#fff}}.o{{background:#fff;color:#164293}}.b a.w{{background:#0f7a3f;border-color:#0f7a3f;color:#fff}}.b a:hover,.b a:focus{{opacity:.88}}
nav{{background:#fff;padding:14px 16px;display:flex;flex-wrap:wrap;gap:4px 10px;justify-content:center}}nav a{{color:#164293;padding:9px 8px;min-height:44px;text-decoration:none}}nav a:hover,nav a:focus{{text-decoration:underline}}
@media(max-width:480px){{.b{{flex-direction:column}}}}
</style>
</head>
<body>
<header><a href="/"><img src="/images/logo.png" width="363" height="91" alt="Akdeniz Dental Clinic, Antalya"></a></header>
<main>
{blocks}
</main>
<nav aria-label="Languages">{nav}</nav>
<script>
(function(){{var l=location.pathname.split("/")[1],s=document.querySelector('section[data-l="'+(/^[a-z]{{2}}$/.test(l)?l:"en")+'"]');
if(s&&s.hidden){{document.querySelectorAll("section").forEach(function(x){{x.hidden=x!==s}});document.documentElement.lang=l;document.title=s.querySelector("h1").textContent+" | Akdeniz Dental Clinic";document.querySelector("header a").href=s.querySelector(".m").getAttribute("href")}}}})();
</script>
</body>
</html>
'''
(pathlib.Path(sys.argv[1]) / "404.html").write_text(page, "utf-8"); print("404.html", len(page), "bytes,", len(L), "languages")
