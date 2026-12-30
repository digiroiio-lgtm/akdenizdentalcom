/* Loads the reviews box and the form check shortly before the visitor reaches them. */
(function () {
	var widgets = [
		['[class*="elfsight-app-"]', 'https://static.elfsight.com/platform/platform.js'],
		['.g-recaptcha', 'https://www.google.com/recaptcha/api.js']
	];
	widgets.forEach(function (w) {
		var box = document.querySelector(w[0]), done = false, watcher;
		if (!box) return;
		function load() {
			if (done) return;
			done = true;
			if (watcher) watcher.disconnect();
			var s = document.createElement('script');
			s.src = w[1];
			s.async = true;
			if (w[1].indexOf('elfsight') > 0) s.setAttribute('data-use-service-core', '');
			document.body.appendChild(s);
		}
		var form = box.closest('form');
		if (form) {
			form.addEventListener('focusin', load);
			form.addEventListener('submit', load);
		}
		if (!('IntersectionObserver' in window)) return load();
		watcher = new IntersectionObserver(function (entries) {
			if (entries.some(function (e) { return e.isIntersecting; })) load();
		}, { rootMargin: '1000px 0px' });
		/* the empty reviews box has no height, so watch its parent */
		watcher.observe(form || box.parentElement);
	});
})();
