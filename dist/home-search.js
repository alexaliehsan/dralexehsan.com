/* Instant search over the original guides, medicines and MedlinePlus topics (MedlinePlus results open medlineplus.gov). Loads the index only when someone starts searching. */
(function () {
  var form = document.getElementById('find'), input = document.getElementById('find-q'), box = document.getElementById('find-results');
  if (!form || !input || !box) return;
  var es = document.documentElement.lang === 'es';
  var T = es ? { all: 'Ver todos los resultados para', none: 'Sin guías con ese nombre. Buscar en la biblioteca de guías:', en: 'Inglés', sp: 'Español', med: 'Medicamento' }
             : { all: 'See all results for', none: 'No guide with that name. Search the guide library for', en: 'English', sp: 'Spanish', med: 'Medicine' };
  var data = null, loading = null;
  var norm = function (s) { return String(s).normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim(); };
  function load() {
    var get = function (u) { return fetch(u).then(function (r) { return r.json(); }).catch(function () { return []; }); };
    return loading || (loading = Promise.all([get('medicines-index.json'), get('patient-guide-index.json')]).then(function (all) {
      data = all[0].concat(all[1]).map(function (g) {
        return { id: g.id, url: g.url, med: g.kind === 'med', orig: g.kind === 'original', title: g.title, lang: g.language, t: norm(g.title), k: norm(g.title + ' ' + (g.terms || '')) };
      });
    }));
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function libraryUrl(q) { return 'patient-guides.html?q=' + encodeURIComponent(q) + '&lang=' + (es ? 'es' : 'en'); }
  function render() {
    var q = input.value.trim(), nq = norm(q);
    if (nq.length < 2) { box.hidden = true; box.innerHTML = ''; return; }
    if (!data) { load().then(render); return; }
    var words = nq.split(' ');
    var want = es ? 'Spanish' : 'English';
    var hits = data.filter(function (g) { return !(g.med && g.lang !== want) && words.every(function (w) { return g.k.indexOf(w) > -1; }); })
      .map(function (g) {
        var s = g.t === nq ? 0 : g.t.indexOf(nq) === 0 ? 1 : g.t.indexOf(nq) > -1 ? 2 : 3;
        if (g.med) s = Math.min(s, 1) - 0.5;
        if (g.orig) s -= 1.5; /* Dr. Ehsan's own pages first */
        return { g: g, s: s + (g.lang === want ? 0 : (g.med ? 5 : 0.5)) };
      })
      .sort(function (a, b) { return a.s - b.s || a.g.title.length - b.g.title.length; })
      .slice(0, 7);
    var html = hits.map(function (h) {
      return '<a href="' + (h.g.url || 'guides/' + h.g.id + '.html') + '"><strong>' + esc(h.g.title) + '</strong><span>' + (h.g.med ? T.med : h.g.lang === 'Spanish' ? T.sp : T.en) + (h.g.med || h.g.orig ? '' : ' · MedlinePlus') + '</span></a>';
    }).join('');
    html += '<a class="all" href="' + libraryUrl(q) + '">' + (hits.length ? T.all : T.none) + ' “' + esc(q) + '” →</a>';
    box.innerHTML = html; box.hidden = false;
  }
  var timer;
  input.addEventListener('focus', load, { once: true });
  input.addEventListener('input', function () { clearTimeout(timer); timer = setTimeout(render, 80); });
  input.addEventListener('keydown', function (e) {
    if (e.key === 'ArrowDown' && !box.hidden) { e.preventDefault(); var a = box.querySelector('a'); if (a) a.focus(); }
    if (e.key === 'Escape') { box.hidden = true; }
  });
  box.addEventListener('keydown', function (e) {
    var links = [].slice.call(box.querySelectorAll('a')), i = links.indexOf(document.activeElement);
    if (e.key === 'ArrowDown') { e.preventDefault(); (links[i + 1] || links[i]).focus(); }
    if (e.key === 'ArrowUp') { e.preventDefault(); (i > 0 ? links[i - 1] : input).focus(); }
    if (e.key === 'Escape') { box.hidden = true; input.focus(); }
  });
  document.addEventListener('click', function (e) { if (!form.contains(e.target)) box.hidden = true; });
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var q = input.value.trim(); if (!q) { input.focus(); return; }
    var first = box.hidden ? null : box.querySelector('a:not(.all)');
    var exact = first && (norm(first.textContent.replace(/(English|Spanish|Inglés|Español|Medicine|Medicamento)( · MedlinePlus)?$/, '')) === norm(q) || /medicines/.test(first.getAttribute('href')));
    location.href = exact ? first.getAttribute('href') : libraryUrl(q);
  });

  /* Video placeholders: load YouTube only when someone presses play. */
  [].forEach.call(document.querySelectorAll('.video button[data-yt]'), function (b) {
    b.addEventListener('click', function () {
      var f = document.createElement('iframe');
      f.src = 'https://www.youtube-nocookie.com/embed/' + b.dataset.yt + '?autoplay=1&rel=0';
      f.title = b.getAttribute('aria-label'); f.allow = 'autoplay; encrypted-media; picture-in-picture'; f.allowFullscreen = true;
      b.replaceWith(f);
    });
  });

  /* Latest social posts (social-posts.json is refreshed by the update job). */
  var postsBox = document.getElementById('posts');
  if (postsBox && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (en) {
      if (!en[0].isIntersecting) return; io.disconnect();
      fetch('social-posts.json').then(function (r) { return r.json(); }).then(function (d) {
        var list = (d.posts || d).filter(function (p) { return p.text && p.text.length > 60 && p.url; })
          .sort(function (a, b) { return String(b.date).localeCompare(String(a.date)); }).slice(0, 4);
        if (!list.length) return;
        var fmt = function (s) { s = String(s); var dt = new Date(s.slice(0, 4) + '-' + s.slice(4, 6) + '-' + s.slice(6, 8) + 'T12:00:00');
          return isNaN(dt) ? '' : dt.toLocaleDateString(es ? 'es-US' : 'en-US', { month: 'short', day: 'numeric', year: 'numeric' }); };
        postsBox.innerHTML = list.map(function (p) {
          return '<a class="post" href="' + esc(p.url) + '" target="_blank" rel="noopener"><span class="src"><b>' + esc(p.platform) + '</b><span>' + fmt(p.date) + '</span></span><p>' + esc(p.text) + '</p></a>';
        }).join('') + '<p><a href="social-updates.html">' + esc(postsBox.dataset.all) + '</a></p>';
      }).catch(function () {});
    }, { rootMargin: '400px' });
    io.observe(postsBox);
  }

  /* Old links to sections that moved (e.g. /#mental-health) go to the full resource page. */
  function legacy() {
    var id = decodeURIComponent(location.hash.slice(1));
    if (id && !document.getElementById(id) && !/^find/.test(id)) location.replace('all-resources.html' + location.search + location.hash);
  }
  legacy();
  window.addEventListener('hashchange', legacy);
  if (/[?&](q|category)=/.test(location.search) && !location.hash) location.replace('all-resources.html' + location.search + '#library');

  /* Quick-question links open their answer. */
  function openFaq() { var d = document.getElementById(location.hash.slice(1)); if (d && d.tagName === 'DETAILS') d.open = true; }
  openFaq(); window.addEventListener('hashchange', openFaq);
  [].forEach.call(document.querySelectorAll('[data-open]'), function (a) { a.addEventListener('click', function () { var d = document.getElementById(a.dataset.open); if (d) d.open = true; }); });

  /* Close the phone menu after choosing a destination. */
  var menu = document.querySelector('.menu');
  if (menu) menu.addEventListener('click', function (e) { if (e.target.closest('a')) menu.open = false; });
})();
