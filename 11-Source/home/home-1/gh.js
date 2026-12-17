(function () {
  'use strict';
  var RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  /* The live page's groups, services and activities (read from hustlexp.app/get-help, 2026-12-16). x = not offered yet. */
  var CATS = [
    { k: 'yard', t: 'Yard work', img: 'img/yard.webp', d: 'Mowing, leaves and trees', s: [
      { t: 'Lawn care', a: ['Mowing', 'Weeding', 'Edging', 'String trimming', 'Leaf raking', 'Routine lawn maintenance', 'Shrub and hedge trimming'] },
      { t: 'Yard cleanup', a: ['Yard maintenance and clearing'], x: ['Dog waste pickup only', 'Refuse only collection'] },
      { t: 'Landscaping', a: ['Planting and garden beds', 'Landscape installation'] },
      { t: 'Tree service', a: ['Tree trimming and pruning', 'Tree removal'] },
      { t: 'Irrigation', a: ['Sprinkler installation', 'Sprinkler repair'] } ] },
    { k: 'clean', t: 'Cleaning', img: 'img/clean.webp', d: 'Homes, gutters and washing', s: [
      { t: 'Residential cleaning', a: ['Home cleaning'], x: ['Specialized home cleanup'] },
      { t: 'Commercial cleaning', a: ['Business cleaning'], x: ['Specialized business cleanup'] },
      { t: 'Specialty cleaning', a: ['Post-construction cleanup', 'Exterior pressure or soft washing', 'Roof and gutter cleaning', 'Grout cleaning and sealing', 'Air duct cleaning', 'Kitchen exhaust hood cleaning', 'Equipment cleaning'], x: ['Hazardous remediation'] } ] },
    { k: 'move', t: 'Moving help', img: 'img/move.webp', d: 'Loading and carrying', s: [
      { t: 'Moving labor', a: ['Help loading or unloading only', 'Unpacking only', 'Carry or rearrange furniture'], x: ['Loading as part of the move', 'Furniture assembly or reassembly only'] } ] },
    { k: 'handy', t: 'Handyman & Assembly', img: 'img/handy.webp', d: 'Mounting, assembly, repairs', s: [
      { t: 'Furniture assembly', a: [] },
      { t: 'Mounting & installation', a: ['Wall shelf mounting', 'Mirror mounting', 'TV mounting'] },
      { t: 'Minor repairs', a: ['Door and cabinet hardware', 'Caulking and weatherstripping', 'Screen and blind repair'] },
      { t: 'Carpentry', a: ['Trim, molding and baseboards', 'Shelving and cabinets', 'Interior doors', 'Fence or deck board replacement'] },
      { t: 'Drywall', a: ['Drywall patching', 'Drywall hanging and finishing'] },
      { t: 'Flooring', a: ['Floor installation', 'Floor repair', 'Hardwood refinishing'] } ] },
    { k: 'reno', t: 'Renovation & Construction', img: 'img/reno.webp', d: 'Interior remodels', s: [
      { t: 'General construction', a: ['Interior remodel (nonstructural)'], x: ['Structural work'] } ] },
    { k: 'auto', soon: true, t: 'Auto help', img: 'img/auto.webp', d: 'Detailing and maintenance', s: [
      { t: 'Mobile detailing', a: ['Interior detailing', 'Waterless exterior clean', 'Wax and polish', 'Exterior hand wash'] },
      { t: 'Mobile maintenance', a: ['Wiper blade replacement', 'Air filter replacement', 'Battery test', 'Check-engine code reading', 'Battery replacement', 'Oil change'], x: ['Jump start'] } ] },
    { k: 'paint', t: 'Painting', img: 'img/paint.webp', d: 'Inside and out', s: [
      { t: 'Interior painting', a: ['Interior painting'] },
      { t: 'Exterior painting', a: ['Exterior painting'] } ] },
    { k: 'plumb', soon: true, t: 'Plumbing', img: 'img/plumb.webp', d: 'Leaks, clogs, water heaters', s: [
      { t: 'Plumbing service', a: ['Leaks, clogs and fixtures', 'Pipes and water heaters'] } ] },
    { k: 'elec', soon: true, t: 'Electrical', img: 'img/elec.webp', d: 'Outlets, switches, lights', s: [
      { t: 'Electrical service', a: ['Find what’s wrong', 'Outlets, switches and light fixtures'] } ] }
  ];
  var CHECK = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3.5 8.5l3 3 6-7" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  var ARROW = '<svg width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 10h12"/><path d="m11 5 5 5-5 5"/></svg>';
  var X = '<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" aria-hidden="true"><path d="M18 6 6 18"/><path d="m6 6 12 12"/></svg>';
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function sentence(list) {
    if (!list.length) return '';
    return list.map(function (x, i) { return i && !/^[A-Z]{2}/.test(x) ? x.charAt(0).toLowerCase() + x.slice(1) : x; }).join(', ');
  }

  /* chosen services, per group: { yard: ['Lawn care', ...] } */
  var chosen = {};

  /* ---------- service tiles ---------- */
  var grid = $('[data-gs-grid]');
  grid.innerHTML = CATS.filter(function (c) { return !c.soon; }).concat(CATS.filter(function (c) { return c.soon; })).map(function (c, i) {
    var ph = '<img class="gs-ph" src="' + c.img + '" alt="" width="960" height="600" loading="lazy">';
    if (c.soon) return '<li class="rv" style="transition-delay:' + (i % 3) * 50 + 'ms"><div class="gs soon" aria-label="' + esc(c.t) + ', coming soon"><span class="title">' + esc(c.t) + '</span><p class="gs-d">' + esc(c.d) + '</p><span class="gs-soon">Coming soon</span>' + ph + '</div></li>';
    return '<li class="rv" style="transition-delay:' + (i % 3) * 50 + 'ms"><button class="gs" type="button" data-cat="' + c.k + '" aria-haspopup="dialog">' +
      '<span class="title">' + esc(c.t) + '</span><p class="gs-d">' + esc(c.d) + '</p>' +
      '<span class="gs-sel" data-sel></span>' +
      '<span class="gs-go">' + ARROW + '</span>' + ph + '</button></li>';
  }).join('');

  /* ---------- picker ---------- */
  var gp = $('[data-gp]'), scrim = $('[data-gp-scrim]'), list = $('[data-gp-list]'), go = $('[data-gp-go]'), count = $('[data-gp-count]');
  var cur = null, opener = null, closeT = 0;
  function picked() { return $$('input:checked', list).map(function (i) { return i.value; }); }
  function syncBar() {
    var p = picked();
    go.setAttribute('aria-disabled', p.length ? 'false' : 'true');
    count.textContent = p.length ? p.join(', ') : 'Nothing selected yet';
    $('[data-gp-go-l]').textContent = p.length ? 'Add ' + p.length + (p.length === 1 ? ' service' : ' services') : 'Add services';
  }
  function openPicker(cat, from) {
    cur = cat; opener = from || null;
    clearTimeout(closeT);
    $('[data-gp-title]').textContent = cat.t;
    var fig = $('[data-gp-fig]'); fig.src = cat.img;
    var have = chosen[cat.k] || [];
    list.innerHTML = '<legend class="sr-only">' + esc(cat.t) + ' services</legend>' + cat.s.map(function (s, i) {
      var id = 'gpi-' + cat.k + '-' + i;
      var a = s.a.length ? '<span class="gpi-a">' + esc(sentence(s.a)) + '</span>' : '';
      var x = s.x && s.x.length ? '<span class="gpi-x"><b>Not offered yet:</b> ' + esc(sentence(s.x)).replace(/^./, function (c) { return c.toLowerCase(); }) + '</span>' : '';
      return '<label class="gpi" for="' + id + '"><input type="checkbox" id="' + id + '" value="' + esc(s.t) + '"' + (have.indexOf(s.t) > -1 ? ' checked' : '') + '>' +
        '<span class="gpi-t">' + esc(s.t) + '</span>' + a + x + '<span class="gpi-c">' + CHECK + '</span></label>';
    }).join('');
    syncBar();
    gp.hidden = false; scrim.hidden = false;
    document.documentElement.classList.add('gp-open');
    setInert(true);
    $('[data-gp-body]').scrollTop = 0;
    requestAnimationFrame(function () { requestAnimationFrame(function () { gp.classList.add('on'); scrim.classList.add('on'); }); });
    setTimeout(function () { var f = $('input', list); (f || $('.gp-back', gp)).focus({ preventScroll: true }); }, RM ? 0 : 60);
  }
  function setInert(on) { $$('body > header, body > main, body > footer, .skip').forEach(function (el) { if (on) el.setAttribute('inert', ''); else el.removeAttribute('inert'); }); }
  function closePicker(restore) {
    gp.classList.remove('on'); scrim.classList.remove('on');
    document.documentElement.classList.remove('gp-open');
    setInert(false);
    closeT = setTimeout(function () { gp.hidden = true; scrim.hidden = true; }, RM ? 0 : 320);
    if (restore !== false && opener) opener.focus({ preventScroll: true });
  }
  $$('.gk').forEach(function (b) { b.addEventListener('click', function () { openPicker(CATS.filter(function (c) { return c.k === b.dataset.k; })[0], b); }); });
  grid.addEventListener('click', function (e) {
    var b = e.target.closest('[data-cat]'); if (!b) return;
    openPicker(CATS.filter(function (c) { return c.k === b.dataset.cat; })[0], b);
  });
  list.addEventListener('change', syncBar);
  $$('[data-gp-close]').forEach(function (b) { b.addEventListener('click', function () { closePicker(); }); });
  scrim.addEventListener('click', function () { closePicker(); });
  gp.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') { e.preventDefault(); closePicker(); return; }
    if (e.key !== 'Tab') return;
    var f = $$('button, input, [href]', gp).filter(function (el) { return el.offsetParent !== null || el.type === 'checkbox'; });
    var first = f[0], last = f[f.length - 1];
    if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
    else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
  });
  go.addEventListener('click', function () {
    var p = picked(); if (!p.length) return;
    chosen[cur.k] = p;
    renderAttached(); markTiles();
    closePicker(false);
    status.textContent = cur.t + ' added: ' + p.join(', ') + '.';
    var ask = $('#ask');
    ask.scrollIntoView({ behavior: RM ? 'auto' : 'smooth', block: 'center' });
    setTimeout(function () { text.focus({ preventScroll: true }); }, RM ? 0 : 420);
  });

  /* ---------- composer ---------- */
  var form = $('[data-gx]'), text = $('[data-gx-text]'), send = $('[data-gx-send]'), status = $('[data-gx-status]');
  var attached = $('[data-gx-attached]'), photosEl = $('[data-gx-photos]'), file = $('[data-gx-file]');
  var photos = [];
  var PH = text.getAttribute('placeholder');
  function grow() { text.style.height = 'auto'; text.style.height = Math.min(text.scrollHeight, 260) + 'px'; }
  function syncSend() { var on = text.value.trim().length > 0; form.classList.toggle('used', on || photos.length > 0); send.classList.toggle('on', on); }
  text.addEventListener('input', function () { grow(); syncSend(); syncChips(); status.textContent = ''; });
  function renderAttached() {
    var tags = CATS.filter(function (c) { return chosen[c.k] && chosen[c.k].length; }).map(function (c) {
      return '<span class="gx-tag"><b>' + esc(c.t) + ':</b> ' + esc(chosen[c.k].join(', ')) +
        '<button type="button" data-unattach="' + c.k + '" aria-label="Remove ' + esc(c.t) + '">' + X + '</button></span>';
    });
    attached.innerHTML = tags.join('');
    attached.hidden = !tags.length;
    text.setAttribute('placeholder', tags.length ? 'Tell us about the job: what, where and when' : PH);
  }
  attached.addEventListener('click', function (e) {
    var b = e.target.closest('[data-unattach]'); if (!b) return;
    delete chosen[b.dataset.unattach]; renderAttached(); markTiles(); text.focus();
  });
  function markTiles() {
    $$('[data-cat]', grid).forEach(function (b) {
      var n = (chosen[b.dataset.cat] || []).length;
      b.classList.toggle('has-sel', n > 0);
      $('[data-sel]', b).textContent = n ? n + ' selected' : '';
    });
  }
  file.addEventListener('change', function () {
    Array.prototype.slice.call(file.files || []).slice(0, 6 - photos.length).forEach(function (f) {
      if (!/^image\//.test(f.type)) return;
      photos.push({ name: f.name, url: URL.createObjectURL(f) });
    });
    file.value = '';
    renderPhotos();
  });
  function renderPhotos() {
    photosEl.innerHTML = photos.map(function (p, i) {
      return '<li><img src="' + p.url + '" alt="' + esc(p.name) + '"><button type="button" data-rm="' + i + '" aria-label="Remove photo ' + (i + 1) + '">' + X + '</button></li>';
    }).join('');
    photosEl.hidden = !photos.length;
  }
  photosEl.addEventListener('click', function (e) {
    var b = e.target.closest('[data-rm]'); if (!b) return;
    var i = +b.dataset.rm; URL.revokeObjectURL(photos[i].url); photos.splice(i, 1); renderPhotos(); text.focus();
  });
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (!text.value.trim()) { text.focus(); status.textContent = 'Describe the job first, in your own words.'; return; }
    status.textContent = 'Design preview: on the live page, this starts your request and the follow-up questions.';
  });
  var FINE = matchMedia('(hover: hover) and (pointer: fine)');
  text.addEventListener('keydown', function (e) {
    if (e.key !== 'Enter' || e.isComposing) return;
    if (e.metaKey || e.ctrlKey || (!e.shiftKey && FINE.matches)) { e.preventDefault(); form.requestSubmit(); }
  });

  /* example chips fill the composer */
  var chips = $$('[data-fill]');
  function syncChips() { chips.forEach(function (c) { c.setAttribute('aria-pressed', text.value === c.dataset.fill ? 'true' : 'false'); }); }
  chips.forEach(function (c) {
    c.setAttribute('aria-pressed', 'false');
    c.addEventListener('click', function () {
      text.value = c.dataset.fill; grow(); syncSend(); syncChips(); status.textContent = '';
      text.focus({ preventScroll: true });
      text.setSelectionRange(text.value.length, text.value.length);
    });
  });

  /* nav "Describe your task" focuses the composer */
  $$('a[href="#ask"]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      e.preventDefault();
      $('#ask').scrollIntoView({ behavior: RM ? 'auto' : 'smooth', block: 'center' });
      setTimeout(function () { text.focus({ preventScroll: true }); }, RM ? 0 : 380);
      if (a.hasAttribute('data-menu-close')) toggleMenu(false);
    });
  });

  /* ---------- FAQ ---------- */
  $$('.faq-q').forEach(function (q) {
    q.addEventListener('click', function () {
      var open = q.getAttribute('aria-expanded') !== 'true';
      q.setAttribute('aria-expanded', open ? 'true' : 'false');
      document.getElementById(q.getAttribute('aria-controls')).classList.toggle('is-open', open);
    });
  });

  /* ---------- mobile menu ---------- */
  var mb = $('[data-menu-btn]'), panel = $('[data-menu-panel]'), nav = $('[data-nav]');
  function toggleMenu(on) {
    if (on === undefined) on = mb.getAttribute('aria-expanded') !== 'true';
    mb.setAttribute('aria-expanded', on ? 'true' : 'false');
    mb.setAttribute('aria-label', on ? 'Close menu' : 'Open menu');
    panel.hidden = !on; nav.classList.toggle('is-open', on);
  }
  if (mb) mb.addEventListener('click', function () { toggleMenu(); });

  /* ---------- nav: solid once the headline passes under it (the landing's rule) ---------- */
  (function () {
    var h1 = $('#gh-h'), raf = 0;
    function check() { raf = 0; var over = h1.getBoundingClientRect().top - nav.getBoundingClientRect().bottom > 8; nav.classList.toggle('is-solid', !over || mb.getAttribute('aria-expanded') === 'true'); }
    function on() { if (!raf) raf = requestAnimationFrame(check); }
    addEventListener('scroll', on, { passive: true }); addEventListener('resize', on); mb.addEventListener('click', on); check();
  })();

  /* ---------- reveals ---------- */
  var rv = $$('.rv');
  if (RM || !('IntersectionObserver' in window)) rv.forEach(function (el) { el.classList.add('in'); });
  else {
    var io = new IntersectionObserver(function (es) { es.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } }); }, { rootMargin: '0px' });
    rv.forEach(function (el) { io.observe(el); });
  }

  /* ---------- hero variant switch (preview only) ---------- */
  $$('[data-hero]').forEach(function (b) {
    b.addEventListener('click', function () {
      document.documentElement.classList.toggle('hv', b.dataset.hero === 'violet');
      $$('[data-hero]').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
      addEventListener && dispatchEvent(new Event('scroll'));
    });
  });
  if (!document.documentElement.classList.contains('hv')) $$('[data-hero]').forEach(function (x) { x.setAttribute('aria-pressed', x.dataset.hero === 'dark' ? 'true' : 'false'); });

  /* ---------- compare switch (preview only) ---------- */
  $$('[data-cmp]').forEach(function (b) {
    b.addEventListener('click', function () {
      var before = b.dataset.cmp === 'before';
      document.documentElement.classList.toggle('show-before', before);
      $$('[data-cmp]').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
    });
  });
  if (document.documentElement.classList.contains('show-before')) $$('[data-cmp]').forEach(function (x) { x.setAttribute('aria-pressed', x.dataset.cmp === 'before' ? 'true' : 'false'); });

  window.__gh = { openPicker: function (k) { openPicker(CATS.filter(function (c) { return c.k === k; })[0], null); }, chosen: chosen };
})();
