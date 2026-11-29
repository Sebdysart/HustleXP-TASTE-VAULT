/* ---------- live video: muted loops that play only on screen; reduced motion = poster.
   Round H: the pause control is invisible until it has keyboard focus (CSS). Round L (founder): every clip loops and
   never stops on its last frame; each file has its crossfade built into the loop point (encode_l.py). The people
   montage arms its sources as the band nears the view (600 px ahead), and picks the 4:5 file on phones. ---------- */
(() => {
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)');
  const phone = window.matchMedia('(max-width: 599px)');
  const PAUSE = '<svg width="14" height="14" viewBox="0 0 16 16" aria-hidden="true"><rect x="3.5" y="3" width="3" height="10" rx="1" fill="currentColor"/><rect x="9.5" y="3" width="3" height="10" rx="1" fill="currentColor"/></svg>';
  const PLAY = '<svg width="14" height="14" viewBox="0 0 16 16" aria-hidden="true"><path d="M5 3.2v9.6a.6.6 0 0 0 .9.5l7.6-4.8a.6.6 0 0 0 0-1L5.9 2.7a.6.6 0 0 0-.9.5z" fill="currentColor"/></svg>';
  const frames = new Map();   // frame element -> { userPaused, onScreen }
  const vidOf = f => f.querySelector('.vid:not(.is-old)');
  /* L2: lazy posters. A video with data-poster gets its poster (the 4:5 one on phones) once its frame is within 1200 px of
     the view, in every mode (reduced motion shows it as the still), so the first screen fetches no poster for a band far
     below it. */
  const posterNear = new IntersectionObserver(entries => entries.forEach(e => {
    if (!e.isIntersecting) return;
    posterNear.unobserve(e.target);
    const v = e.target.querySelector('video[data-poster]');
    if (v && !v.getAttribute('poster')) v.poster = (phone.matches && v.dataset.posterPhone) || v.dataset.poster;
  }), { rootMargin: '1200px 0px' });
  document.querySelectorAll('video[data-poster]').forEach(v => posterNear.observe(v.parentElement));
  function stopLoading(v) {   // reduced motion: no download, no playback; the poster stays
    v.removeAttribute('autoplay'); v.pause();
    v.querySelectorAll('source').forEach(s => { s.removeAttribute('src'); s.removeAttribute('data-src'); s.removeAttribute('data-src-phone'); });
    v.preload = 'none'; v.load();
  }
  function arm(v) {
    v.querySelectorAll('source[data-src]').forEach(s => { s.src = (phone.matches && s.dataset.srcPhone) || s.dataset.src; s.removeAttribute('data-src'); });
    v.preload = 'auto'; v.load();
  }
  const roundP = () => document.documentElement.classList.contains('round-p');
  function sync(f) {
    const st = frames.get(f), v = vidOf(f);
    if (!v || reduce.matches) return;
    /* round P: every layer in the frame plays while it is on screen (during a crossfade both clips move; round O left a
       clip that was dropped mid-swap frozen on its first frame) */
    const all = roundP() ? [...f.querySelectorAll('.vid')] : [v];
    if (st.onScreen && !st.userPaused) {
      if (v.querySelector('source[data-src]')) arm(v);
      all.forEach(x => { const p = x.play(); if (p) p.catch(() => {}); });
    } else all.forEach(x => x.pause());
  }
  function setCtl(f) {
    const b = f.querySelector('[data-vctl]'), st = frames.get(f);
    if (!b) return;
    b.innerHTML = st.userPaused ? PLAY : PAUSE;
    b.setAttribute('aria-label', st.userPaused ? 'Play the video' : 'Pause the video');
  }
  const io = new IntersectionObserver(entries => entries.forEach(e => {
    const f = e.target; frames.get(f).onScreen = e.isIntersecting && e.intersectionRatio > 0.2; sync(f);
  }), { threshold: [0, 0.2, 0.5] });
  /* lazy sources: fetched once the frame is within 600 px of the view, so the first loop is ready when it arrives */
  const near = new IntersectionObserver(entries => entries.forEach(e => {
    if (!e.isIntersecting) return;
    near.unobserve(e.target);
    const v = vidOf(e.target); if (v && v.querySelector('source[data-src]')) arm(v);
  }), { rootMargin: '600px 0px' });
  document.querySelectorAll('.vid[data-loop]').forEach(v => {
    const f = v.parentElement;
    frames.set(f, { userPaused: false, onScreen: false });
    if (reduce.matches) { stopLoading(v); document.documentElement.classList.add('reduce-video'); return; }
    v.removeAttribute('autoplay');   // playback is ours from here: on screen only
    v.loop = true;
    v.pause();
    io.observe(f);
    if (v.hasAttribute('data-lazy')) near.observe(f);
    const b = f.querySelector('[data-vctl]');
    if (b) b.addEventListener('click', () => { const st = frames.get(f); st.userPaused = !st.userPaused; setCtl(f); sync(f); });
  });
/*before*/
  /* round O (the preview's Before): switch to the clip that matches the job (a new video fades in over the old one once it plays) */
  function heroClipO(key, clip) {
    const f = document.querySelector('[data-hero-media]');
    if (!f || !clip || f.dataset.clip === key) return;
    const old = vidOf(f);
    f.dataset.clip = key;
    if (reduce.matches) { old.poster = clip.src + '.webp'; old.setAttribute('aria-label', clip.label); return; }
    const v = document.createElement('video');
    v.className = 'vid is-next'; v.muted = true; v.loop = true; v.playsInline = true; v.preload = 'auto';
    v.setAttribute('muted', ''); v.setAttribute('playsinline', ''); v.setAttribute('loop', ''); v.dataset.loop = '';
    v.poster = clip.src + '.webp'; v.setAttribute('aria-label', clip.label);
    v.innerHTML = `<source src="${clip.src}.webm" type="video/webm"><source src="${clip.src}.mp4" type="video/mp4">`;
    old.classList.add('is-old'); old.after(v);
    const done = () => { v.classList.add('is-on'); setTimeout(() => { old.pause(); old.remove(); v.classList.remove('is-next', 'is-on'); }, 340); };
    v.addEventListener('loadeddata', done, { once: true });
    sync(f);
  }
/*/before*/
  /* round P: the hero clip follows the job. Each video carries its own framing (data-clip), so the clip on screen never
     moves when the job changes. Reduced motion: the poster changes.
     Round P2 [critic: "the clip lands as a second beat: 180-760 ms after the chip, behind the card"]: the clip lands on
     the card's beat.
     - warm(): a chip's clip starts loading as the pointer, focus or a finger reaches the chip, and its poster is decoded;
     - the pick: the new clip's layer fades in (slow, the one curve) from the card's hand-off (64 ms), set going in the
       click's own task as the card's rows are, on its poster until the video plays (the poster is the clip's first
       frame). A clip nobody warmed shows its poster on that beat and starts its heavy load at +260 ms, after the card has
       moved; if even its poster is not decoded yet, the fade waits for it rather than showing an empty layer;
     - a newer pick drops the queue: a layer not showing yet goes at once, one partly shown stops where it is, and the
       newest fades in over both from its own hand-off. Once a layer is in, everything under it goes. ---------- */
  const CLIP = 'hx-clip', HAND = 64, COLD = 260;
  const media = document.querySelector('[data-hero-media]');
  const warmed = new Map();   /* key -> a video (not in the frame) loading or loaded */
  const posters = new Map();  /* key -> true once decoded, or the promise of it */
  function makeVid(key, clip, sources) {
    const v = document.createElement('video');
    v.className = 'vid'; v.muted = true; v.loop = true; v.playsInline = true; v.preload = 'auto';
    v.setAttribute('muted', ''); v.setAttribute('playsinline', ''); v.setAttribute('loop', ''); v.dataset.loop = ''; v.dataset.clip = key;
    v.poster = clip.src + '.webp'; v.setAttribute('aria-label', clip.label);
    if (sources) arm2(v, clip);
    return v;
  }
  function arm2(v, clip) { v.innerHTML = `<source src="${clip.src}.webm" type="video/webm"><source src="${clip.src}.mp4" type="video/mp4">`; v.load(); }
  function poster(key, clip) {
    if (!posters.has(key)) {
      const im = new Image(); im.src = clip.src + '.webp';
      posters.set(key, (im.decode ? im.decode() : new Promise((ok, no) => { im.onload = ok; im.onerror = no; })).then(() => { posters.set(key, true); }, () => { posters.set(key, true); }));
    }
    return posters.get(key);
  }
  const inFrame = key => media && [...media.querySelectorAll('.vid')].some(v => v.dataset.clip === key);
  function warm(key, clip) {
    if (!media || !clip || reduce.matches) return;
    const p = poster(key, clip);
    /* the poster first (it is what lands on the beat), then the video: a click right after the hover gets its poster
       rather than waiting behind the video's bytes */
    const load = () => { if (!warmed.has(key) && !inFrame(key)) warmed.set(key, makeVid(key, clip, true)); };
    if (p === true) load(); else p.then(load);
  }
  /* a layer leaves the frame: it stops, and is kept (loaded) for the next time its job is picked */
  function shelve(v) {
    clearTimeout(v._load);
    v.getAnimations().forEach(a => a.cancel());
    v.pause(); v.remove(); v.style.opacity = '';
    if (v.querySelector('source') && !warmed.has(v.dataset.clip)) warmed.set(v.dataset.clip, v);
  }
  function heroClipP(key, clip) {
    const f = media;
    if (!f || !clip) return;
    if (f.dataset.clip === key) return;
    f.dataset.clip = key;
    let layers = [...f.querySelectorAll('.vid')];
    if (reduce.matches) { const v = layers[0]; v.poster = clip.src + '.webp'; v.dataset.clip = key; v.setAttribute('aria-label', clip.label); return; }
    /* a layer that already covers the frame (0.98 and up) is the front now: what is under it goes */
    const cover = layers.slice(1).reverse().find(v => +getComputedStyle(v).opacity >= 0.98);
    if (cover) {
      layers.slice(0, layers.indexOf(cover)).forEach(shelve);
      cover.getAnimations().forEach(a => a.cancel()); cover.style.opacity = ''; cover.style.willChange = '';
      layers = [...f.querySelectorAll('.vid')];
    }
    const front = layers[0];
    /* the queue: what is not showing yet goes; what shows stops where it is (under the newest, until it is in) */
    let back = null;
    layers.slice(1).forEach(v => {
      const o = +getComputedStyle(v).opacity;
      if (v.dataset.clip === key && o > 0.02) { back = v; return; }
      if (o <= 0.02) { shelve(v); return; }
      v.getAnimations().forEach(a => { if (a.id === CLIP) a.pause(); });
    });
    if (front.dataset.clip === key) {   /* back to the clip under them all: the layers over it fade out (fast) */
      layers.slice(1).filter(v => v.isConnected).forEach(v => {
        const o = +getComputedStyle(v).opacity;
        v.getAnimations().forEach(a => a.cancel());
        const a = v.animate([{ opacity: o }, { opacity: 0 }], { duration: 120, easing: 'cubic-bezier(0.2, 0, 0, 1)', fill: 'forwards' });
        a.id = CLIP; a.finished.then(() => shelve(v), () => {});
      });
      return;
    }
    let v = back, from = 0;
    if (v) { from = +getComputedStyle(v).opacity; v.getAnimations().forEach(a => a.cancel()); f.appendChild(v); }
    else {
      v = warmed.get(key);
      if (v) warmed.delete(key);
      else { v = makeVid(key, clip, false); v._load = setTimeout(() => { arm2(v, clip); sync(f); }, COLD); }   /* not warmed: its load waits for the card */
      v.style.opacity = '0';
      f.appendChild(v);
    }
    v.style.willChange = 'opacity';
    const t0 = performance.now();
    const go = () => {
      if (!v.isConnected || f.dataset.clip !== key) return;
      const a = v.animate([{ opacity: from }, { opacity: 1 }], { duration: 320, delay: Math.max(0, HAND - (performance.now() - t0)), easing: 'cubic-bezier(0.2, 0, 0, 1)', fill: 'both' });
      a.id = CLIP;
      a.finished.then(() => {
        [...f.querySelectorAll('.vid')].filter(x => x !== v).forEach(shelve);
        v.style.opacity = ''; v.style.willChange = ''; a.cancel();
      }, () => {});
    };
    /* on its poster from the hand-off: now if the poster (or a frame) is ready, else as soon as one is */
    const p = poster(key, clip);
    if (p === true || v.readyState >= 2 || back) go();
    else {
      let gone = false;
      const once = () => { if (!gone) { gone = true; go(); } };
      p.then(once); v.addEventListener('loadeddata', once, { once: true });
    }
    sync(f);
  }
  window.hxVideo = { heroClip: heroClipP, warm };
/*before*/  if (!roundP()) window.hxVideo.heroClip = heroClipO;
/*/before*/})();

/*before*/
/* ---------- round O's demo controller, unchanged: it runs on the preview's Before only (round-p off) ---------- */
(() => {
  if (document.documentElement.classList.contains('round-p')) return;
  /* The demo's scripted jobs, word for word from the product: src/features/demo/scenarios.ts (wt-states @ a0c8dc7).
     Round F: each business has an identity (monogram, role name, true meta line), a one-line scope and a timing,
     and the request fills a fixed set of rows as the chat goes. */
  const META = '<span>Insured</span><span>Quote reviewed by HustleXP</span>';
  const SCENARIOS = {
    /* Round I: the hero's default. The founder's clip shows a man on a ladder clearing a house's gutters (the job
       Dennis recommended HustleXP for on Nextdoor), so the default job is gutter cleaning, written in the style of the
       product's scenarios: the customer's message, one question about the house, the answer, the request. 7.5% fee. */
    gutters: {
      business: 'Redmond gutter business', mono: 'RG', job: 'Gutter cleaning', area: 'Redmond', scope: 'Clear all 140 ft of gutter and haul the leaves away', timing: 'Sat, Dec 5, morning',
      exchanges: [
        { customer: 'I need the gutters on my house cleaned out. They’re full of leaves.', assistant: 'How many stories is the house, and about how long are the gutters?' },
        { customer: 'Two stories, about 140 feet of gutter around the house.' },
      ],
      rows: [['Job', [[1, 'Clean the gutters'], [2, 'Clean the gutters on a 2-\u2060story home']]], ['Issue', [[1, 'Full of leaves']]], ['Home', [[2, 'Two stories']]], ['Gutters', [[2, 'About 140 ft']]]],
      work: { title: 'Clean the gutters on a 2-\u2060story home', line: 'About 140 ft of gutter, full of leaves.' },
      quote: 18000, fee: 1350,
      /* round O: no product photo exists for gutters; a still from the founder's own clip (proof/make.py) */
      proof: { src: 'proof-gutters.webp', alt: 'Proof photo: a bucket full of the leaves cleared from the gutters', pos: '50% 50%' },
    },
    /* Round G: the wall-mounting job. The hero clip shows a man drilling a bracket into a living room wall, so the default
       job is the product's wall-mounting scenario (scenarios.ts id "tv"), word for word. */
    tv: {
      business: 'Sammamish mounting business', mono: 'SM', job: 'TV and fixture mounting', area: 'Sammamish', scope: 'Mount on the studs with your tilting mount', timing: 'Sat, Dec 5, afternoon',
      exchanges: [
        { customer: 'I want my 55 inch TV mounted on the living room wall.', assistant: 'What is the wall made of, and do you already have a wall mount?' },
        { customer: 'It’s drywall, and I bought a tilting mount for it.' },
      ],
      rows: [['Job', [[1, 'Mount a 55-inch TV'], [2, 'Mount a 55-inch TV on drywall']]], ['Room', [[1, 'Living room']]], ['Wall', [[2, 'Drywall']]], ['Materials', [[2, 'Tilting wall mount (you supply)']]]],
      work: { title: 'Mount a 55-inch TV on drywall', line: 'Living room. Find the studs and mount the TV level.' },
      quote: 11000, fee: 825,
      /* round O: the product's own demo proof photos (public/demo/proof-*.webp, scenarios.ts proofAlt), cropped to the card */
      proof: { src: 'proof-tv.webp', alt: 'Proof photo: a TV mounted level on a living room wall', pos: '50% 40%' },
    },
    faucet: {
      business: 'Redmond plumbing business', mono: 'RP', job: 'Faucet repair', area: 'Redmond', scope: 'Replace the faucet cartridge and test for leaks', timing: 'Fri, Dec 4, afternoon',
      exchanges: [
        { customer: 'My kitchen faucet keeps dripping even when it’s turned off.', assistant: 'Is the water dripping from the spout, or leaking around the base of the faucet?' },
        { customer: 'From the spout. It’s a single-handle faucet.', assistant: 'Do you know where the water shut-\u2060off valve under the sink is?' },
        { customer: 'Yes, there’s a shut-\u2060off valve under the sink.' },
      ],
      rows: [['Job', [[1, 'Repair a dripping kitchen faucet']]], ['Fixture', [[2, 'Single-handle kitchen faucet']]], ['Issue', [[2, 'Drips from the spout']]], ['Shut-off', [[3, 'Valve under the sink']]]],
      work: { title: 'Repair a dripping kitchen faucet', line: 'Single-handle faucet, drips from the spout.' },
      quote: 13500, fee: 1013,
      proof: { src: 'proof-faucet.webp', alt: 'Proof photo: a repaired kitchen faucet with no drip', pos: '50% 50%' },
    },
    cleaning: {
      business: 'Kirkland cleaning business', mono: 'KC', job: 'House cleaning', area: 'Kirkland', scope: 'Full clean, extra time on the kitchen and bathroom', timing: 'Fri, Dec 4, morning',
      exchanges: [
        { customer: 'I have guests coming this weekend and need my place cleaned.', assistant: 'How many bedrooms and bathrooms does your home have?' },
        { customer: 'Two bedrooms and one bathroom.', assistant: 'Anything that needs extra attention, like the kitchen or floors?' },
        { customer: 'The kitchen and the bathroom, please. I have the cleaning supplies.' },
      ],
      rows: [['Job', [[1, 'Clean a home before guests'], [2, 'Clean a 2-bedroom, 1-bathroom home']]], ['Rooms', [[2, '2 bedrooms, 1 bathroom']]], ['Focus', [[3, 'Kitchen and bathroom']]], ['Supplies', [[3, 'You supply them']]]],
      work: { title: 'Clean a 2-bedroom, 1-bathroom home', line: 'Extra attention on the kitchen and bathroom.' },
      quote: 16000, fee: 1200,
      proof: { src: 'proof-cleaning.webp', alt: 'Proof photo: a clean, tidy living room', pos: '50% 55%' },
    },
  };

  /* The hero clip for each job, where an approved clip matches it (faucet: a business arriving with its tool bag;
     cleaning: a cleaner walking up with a vacuum and supplies). */
  const CLIPS = {
    gutters: { src: 'video/hero-gutters', label: 'A man on a ladder scoops leaves out of a house’s gutters into a bucket' },
    tv: { src: 'video/hero-tv', label: 'A man drills a shelf bracket into a living room wall' },
    faucet: { src: 'video/hero-faucet', label: 'A man carries a tool bag from his truck to a house' },
    cleaning: { src: 'video/hero-cleaning', label: 'A woman carries a vacuum and cleaning supplies up to a house' },
  };
  const ORB = '<span class="hx-orb" aria-hidden="true"><span class="hx-orb__sheen"></span><span class="hx-orb__eyes"><span class="hx-orb__eye"></span><span class="hx-orb__eye"></span></span></span>';

  /* The product's own pacing (scenarios.ts replyDelay); the first reply comes faster so the chat is never idle on load. */
  const replyDelay = (sc, i) => { if (i === 0) return 650; const r = sc.exchanges[i] && sc.exchanges[i].assistant; return r ? Math.min(1600, Math.max(700, 500 + r.length * 12)) : 1400; };
  const money = c => '$' + (c / 100).toFixed(2);
  const esc = s => String(s).replace(/[&<>"]/g, ch => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[ch]);
  const CHECK = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3.5 8.5l3 3 6-7" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>';

  const $ = (sel, root = document) => root.querySelector(sel);
  const stage = $('#demo');
  const log = $('[data-log]'), scroller = $('[data-scroll]');
  const composer = $('[data-composer]'), sendBtn = $('[data-send]'), form = $('[data-form]');
  const qbody = $('[data-qbody]'), qb = $('[data-qb]');
  const sched = $('[data-sched]'), scIn = $('[data-sc]'), done = $('[data-done]'), dnIn = $('[data-dn]');
  const stepBtns = [...document.querySelectorAll('[data-step]')];
  const roundO = () => document.documentElement.classList.contains('round-o');
  const pinTitle = $('[data-pin-title]'), pinLine = $('[data-pin-line]');
  const playBtn = $('[data-play]'), announce = $('[data-announce]');
  const askForm = $('[data-ask]'), askInput = $('[data-ask-input]');
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)');
  const FREEZE = /[?&](final|poster)\b/.test(location.search);
  function fit() { composer.style.height = 'auto'; composer.style.height = Math.min(composer.scrollHeight, 88) + 'px'; }

  /* ---------- the quote (round J): it slides in under the pinned request; "Quote reviewed" lands on it, then it is chosen ---------- */
  const quoteHtml = (sc, chosen) => `<div class="q-head"><span class="mono" aria-hidden="true">${esc(sc.mono)}</span><div class="q-id"><p class="q-name">${esc(sc.business)}</p><p class="q-tags"><span class="q-tag">Insured</span><span class="q-tag q-rev"><span class="check" aria-hidden="true">${CHECK}</span>Quote reviewed</span></p></div></div>
    <p class="q-scope">${esc(sc.scope)}</p>
    <div class="q-sum"><div><p class="label q-label">Quote before tax</p><p class="q-amount">${money(sc.quote + sc.fee)}</p></div>
    <dl class="rows"><div><dt>Service price</dt><dd>${money(sc.quote)}</dd></div><div><dt>HustleXP platform fee</dt><dd>${money(sc.fee)}</dd></div><div><dt>Timing</dt><dd>${esc(sc.timing)}</dd></div></dl></div>
    <div class="q-act"><span class="q-btn${chosen ? ' is-chosen' : ''}" aria-hidden="true"><span class="q-choose">Choose this quote</span><span class="q-sel"><span class="check">${CHECK}</span>Quote chosen<span class="q-next">Payment comes next</span></span></span></div>`;
  function setQuote(sc, chosen) { qb.innerHTML = quoteHtml(sc, chosen); pinTitle.textContent = sc.work.title; pinLine.textContent = sc.work.line; }

  /* ---------- round O: the job after the quote. Stage 3, the appointment (the date as the card's figure, then the
     checklist How it works followed); stage 4, the proof photo, then "Confirm complete", which lands as "Task completed".
     The timing string splits into the day ("Sat, Dec 5") and the part of the day ("Morning"). ---------- */
  const day = sc => sc.timing.split(', ').slice(0, 2).join(', ');
  const part = sc => { const p = sc.timing.split(', ')[2] || ''; return p.charAt(0).toUpperCase() + p.slice(1); };
  const schedHtml = sc => `<div class="sc-when"><p class="label q-label">Appointment</p><p class="sc-date"><span>${esc(day(sc))}</span><span class="sc-part">${esc(part(sc))}</span></p></div>
    <ul class="sc-ev"><li class="ev-set"><span class="check" aria-hidden="true">${CHECK}</span><span>Appointment set</span></li><li><span class="check is-wait" aria-hidden="true">${CHECK}</span><span>Work started</span></li><li><span class="check is-wait" aria-hidden="true">${CHECK}</span><span>Proof photos sent</span></li></ul>
    <p class="sc-note">The status updates here when the business starts the task.</p>`;
  const doneHtml = (sc, completed) => `<figure class="dn-ph"><img data-proof alt="${esc(sc.proof.alt)}" width="728" height="410" decoding="async" style="--pp: ${sc.proof.pos}"></figure>
    <div class="q-act"><span class="q-btn${completed ? ' is-chosen' : ''}" aria-hidden="true"><span class="q-choose">Confirm complete</span><span class="q-sel"><span class="check">${CHECK}</span>Task completed</span></span></div>`;
  /* O2: the business row is shared by Quote, Scheduled and Done (it stays put while the stage under it changes). A
     re-render keeps a proof photo already in place (the same job's), so a step away from Done never blanks the photo
     while that stage fades out. */
  const biz = $('[data-biz]');
  function setLater(sc, completed) {
    if (!scIn) return;
    const keep = dnIn.querySelector('[data-proof][src]');
    scIn.innerHTML = schedHtml(sc); dnIn.innerHTML = doneHtml(sc, completed);
    if (keep && keep.getAttribute('src') === sc.proof.src) dnIn.querySelector('[data-proof]').replaceWith(keep);
    if (biz) { $('.mono', biz).textContent = sc.mono; $('.q-name', biz).textContent = sc.business; $('.sb-done span:last-child', biz).textContent = day(sc); }
  }
  /* the proof photo is fetched only when the job gets near it (the appointment stage, or a jump to Done) */
  function loadProof() { const im = dnIn && dnIn.querySelector('[data-proof]'); if (im && !im.getAttribute('src')) im.src = SCENARIOS[current].proof.src; }

  /* ---------- transcript ---------- */
  function li(role, html, animate, cls = '') {
    const el = document.createElement('li');
    el.dataset.role = role;
    el.className = [cls, animate ? 'enter' : ''].filter(Boolean).join(' ');
    el.innerHTML = html;
    log.appendChild(el);
    toLatest(animate);
    return el;
  }
  const customerLi = (text, a) => li('customer', `<p class="bubble"><span class="sr-only">You: </span>${esc(text)}</p>`, a);
  const assistantLi = (text, a) => li('assistant', `<p class="say"><span class="sr-only">HustleXP: </span>${esc(text)}</p>`, a);
  /* the product's thinking row (ConversationParts Thinking): the orb beside one line, the only place the orb appears */
  function thinkingLi(text = 'Reading your message') {
    const el = li('assistant', `<span class="thinking" aria-hidden="true">${ORB}<span>${esc(text)}</span></span><span class="sr-only">${esc(text)}</span>`, true);
    el.setAttribute('role', 'status');
    stage.classList.add('is-working');
    return el;
  }
  function doneThinking(el) { el.remove(); stage.classList.remove('is-working'); }
  const readyHtml = sc => `<p class="say"><span class="sr-only">HustleXP: </span>Got it. Here’s your request.</p>
    <div class="ready"><span class="check" aria-hidden="true">${CHECK}</span><p class="ui-title">${esc(sc.work.title)}</p><p>${esc(sc.work.line)}</p></div>`;
  const readyLi = (sc, a) => li('assistant', readyHtml(sc), a, 'ready-li');

  function toLatest(smooth) {
    requestAnimationFrame(() => {
      const max = scroller.scrollHeight - scroller.clientHeight;
      scroller.scrollTo({ top: Math.max(0, max), behavior: smooth && !reduce.matches ? 'smooth' : 'auto' });
    });
  }
  function say(text) { announce.textContent = ''; setTimeout(() => { announce.textContent = text; }, 30); }

  /* ---------- the virtual clock: pausable waits ---------- */
  let vt = 0, lastTs = null, playing = false, userPaused = false, offscreen = false, hovering = false;
  const sleepers = new Set();
  function frame(ts) {
    if (lastTs !== null && playing) vt += Math.min(ts - lastTs, 100);
    lastTs = ts;
    for (const s of [...sleepers]) if (vt >= s.at || s.skip()) { sleepers.delete(s); s.resolve(); }
    requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);
  const CANCELLED = Symbol('cancelled');
  const run = { id: 0, active: false, skipping: false, cursor: 0 };
  function wait(ms, skippable = false) {
    const id = run.id;
    run.cursor = Math.max(run.cursor, vt - 50) + ms;
    const at = run.cursor;
    return new Promise((resolve, reject) => {
      sleepers.add({ at, skip: () => skippable && run.skipping, resolve: () => { if (skippable && run.skipping) run.cursor = vt; return id === run.id ? resolve() : reject(CANCELLED); } });
    });
  }
  function updatePlaying() {
    playing = run.active && !userPaused && !offscreen && !hovering;
    stage.classList.toggle('is-paused', !playing);
  }
  function setControl(mode) {
    playBtn.dataset.mode = mode;
    playBtn.textContent = { pause: 'Pause the demo', play: 'Play the demo', replay: 'Replay the demo' }[mode];   /* L2: "Example" shows once, on the card; the control shares "Try the demo"'s noun */
  }
  function cancel() { stage.classList.remove('is-working'); run.id++; run.active = false; run.skipping = false; sleepers.clear(); updatePlaying(); }

  /* ---------- scenes: 'chat' (the conversation and the composer) and 'quote' (request pinned, quote under it) ---------- */
  let current = 'gutters';
  /* round N: the card's head follows the job. A: "Your request" over the job and its area (none while the visitor writes
     their own); B: the request's status follows the demo (N2): "Draft" through the chat, "Quoted" once the quote is in,
     "Chosen" once "Quote chosen" lands, which is also the resting state */
  const status = $('[data-status]');
  /* round O: the status runs the whole job: Draft, Quoted, Chosen, Scheduled, Done. O2 (critic: in autoplay the stepper
     said Done for 3 s while the status still said Scheduled): each stage has its one status, set in the same call as the
     stepper, so the two always switch on the same frame (only the quote's own Quoted to Chosen happens inside a step) */
  function setStatus() {
    if (!status) return;
    const st = stage.dataset.state;
    status.textContent = st === 'chat' ? 'Draft' : st === 'quote' ? (qb.querySelector('.q-btn.is-chosen') ? 'Chosen' : 'Quoted')
      : st === 'sched' ? 'Scheduled' : 'Done';
  }
  /* the stepper follows the stage: aria-current="step" on the one showing, the steps before it marked as passed */
  const STEPS = ['chat', 'quote', 'sched', 'done'];
  function setSteps() {
    const at = STEPS.indexOf(stage.dataset.state);
    stepBtns.forEach((b, i) => { if (i === at) b.setAttribute('aria-current', 'step'); else b.removeAttribute('aria-current'); b.classList.toggle('is-past', i < at); });
  }
  function setState(s) {
    stage.dataset.state = s;
    qbody.inert = s !== 'quote';
    if (sched) { sched.inert = s !== 'sched'; done.inert = s !== 'done'; }
    if (s === 'chat' || (s !== 'quote' && !roundO())) stage.classList.remove('rev-in');   /* O2: the shared row keeps "Quote reviewed" after the quote */
    setStatus(); setSteps();
  }
  function reset(key) {
    current = key;
    if (window.hxVideo) window.hxVideo.heroClip(key, CLIPS[key]);
    log.innerHTML = '';
    composer.value = ''; composer.style.height = ''; composer.readOnly = true; composer.placeholder = 'Type your answer';
    sendBtn.disabled = true;
    stage.classList.remove('sc-set', 'dn-in-ph');
    setState('chat');
    setQuote(SCENARIOS[key], false);
    setLater(SCENARIOS[key], false);
    stage.dataset.live = '';
    document.querySelectorAll('[data-chips] .btn-sec').forEach(c => c.setAttribute('aria-pressed', String(c.dataset.key === key)));
  }
  function renderFinal(key, step = 'quote') {
    cancel();
    reset(key);
    const sc = SCENARIOS[key];
    sc.exchanges.forEach(e => { customerLi(e.customer, false); if (e.assistant) assistantLi(e.assistant, false); });
    readyLi(sc, false);
    composer.placeholder = 'Add or correct anything';
    setQuote(sc, true);
    setLater(sc, true);
    stage.classList.add('sc-set', 'dn-in-ph');
    if (step === 'done') loadProof();
    if (step !== 'chat') stage.classList.add('rev-in');
    setState(step);
    setControl('replay');
    playBtn.hidden = false;
  }
  /* round O: the stepper. A step shows its stage as it ends (the chat done, the quote chosen, the appointment set, the
     work confirmed), for the job on show; the demo stops playing on the first click or key */
  const SAY = { chat: sc => `Example request: ${sc.work.title}.`, quote: sc => `Example quote from a ${sc.business}: ${money(sc.quote + sc.fee)} before tax. Quote chosen.`,
    sched: sc => `Appointment set: ${sc.timing}.`, done: sc => `Proof photos sent by the ${sc.business}. Task completed.` };
  function show(step) {
    own = false; askInput.value = '';
    $('[data-composer-label]').textContent = 'Message HustleXP (example message, written for you)';
    renderFinal(current, step);
    toLatest(false);
    say(SAY[step](SCENARIOS[current]));
  }
  async function typeIn(text) {
    composer.value = '';
    sendBtn.disabled = false;
    for (let i = 1; i <= text.length; i++) {
      if (run.skipping) { composer.value = text; break; }
      composer.value = text.slice(0, i); fit();
      await wait(22);
    }
    await wait(220, true);
  }
  async function play(key) {
    cancel();
    own = false;
    reset(key);
    const sc = SCENARIOS[key];
    run.active = true; run.cursor = vt;
    const id = run.id;
    setControl('pause'); playBtn.hidden = false; userPaused = false; updatePlaying();
    try {
      const n = sc.exchanges.length;
      for (let i = 0; i < n; i++) {
        const ex = sc.exchanges[i];
        /* The first message is already on screen when the page paints: the chat never starts empty. */
        if (i > 0) {
          await typeIn(ex.customer);
          run.skipping = false;
          sendBtn.classList.add('is-pressed'); await wait(120); sendBtn.classList.remove('is-pressed');
        }
        composer.value = ''; fit(); sendBtn.disabled = true;
        customerLi(ex.customer, i > 0);
        await wait(i === 0 ? 300 : 160);
        const t = thinkingLi();
        await wait(replyDelay(sc, i));
        doneThinking(t);
        const last = i === n - 1;
        if (ex.assistant) assistantLi(ex.assistant, true); else readyLi(sc, true);
        composer.placeholder = last ? 'Add or correct anything' : 'Type your answer';
        await wait(last ? 1500 : 900);
      }
      /* the chat compresses to the request row; the quote slides in under it */
      setState('quote');
      say(`Example quote from a ${sc.business}: ${money(sc.quote + sc.fee)} before tax.`);
      await wait(roundO() ? 460 : 900);   /* O2: the stage is in at once (no 440 ms wait), so the win comes 440 ms sooner */
      stage.classList.add('rev-in');
      say('Quote reviewed by HustleXP.');
      await wait(1500);
      const btn = qb.querySelector('.q-btn');
      btn.classList.add('is-pressed'); await wait(140);
      btn.classList.remove('is-pressed'); btn.classList.add('is-chosen'); setStatus();
      say('Quote chosen. Payment comes next.');
      if (roundO()) {
        /* round O: the appointment is set, the proof photos arrive, the work is confirmed */
        loadProof();
        await wait(1600);
        setState('sched');
        await wait(460);
        stage.classList.add('sc-set');
        say(`Appointment set: ${sc.timing}.`);
        await wait(2200);
        setState('done');
        await wait(260);
        stage.classList.add('dn-in-ph');
        say(`Proof photos sent by the ${sc.business}.`);
        await wait(1100);
        const cb = dnIn.querySelector('.q-btn');
        cb.classList.add('is-ready'); await wait(900);
        cb.classList.add('is-pressed'); await wait(140);
        cb.classList.remove('is-pressed', 'is-ready'); cb.classList.add('is-chosen'); setStatus();
        say('Task completed.');
      }
      await wait(240);
      if (id === run.id) { run.active = false; updatePlaying(); setControl('replay'); }
    } catch (e) { if (e !== CANCELLED) throw e; }
  }

  /* ---------- the visitor's own words: stop the script; no reply is ever faked ---------- */
  let own = false;
  function takeOver() {
    if (own) return;
    own = true;
    cancel();
    log.innerHTML = '';
    setState('chat');
    li('assistant', `<p class="say">What can we help you with? Tell us what needs doing. We’ll work through the details together.</p>`, false);
    playBtn.hidden = true;
    composer.readOnly = false;
    composer.value = '';
    composer.placeholder = 'For example: assemble a dresser and clean the living room';
    $('[data-composer-label]').textContent = 'Describe what you need done';
    sendBtn.disabled = true;
    document.querySelectorAll('[data-chips] .btn-sec').forEach(c => c.setAttribute('aria-pressed', 'false'));
  }
  /* Hands the visitor's words to /get-help, where the real intake asks the real first question. */
  function handOff(text) {
    try { sessionStorage.setItem('hx-intake-draft', text); } catch (_) {}
    customerLi(text, !reduce.matches);
    thinkingLi('Opening HustleXP');
    composer.value = ''; fit(); sendBtn.disabled = true;
    setTimeout(() => window.location.assign('/get-help'), reduce.matches ? 0 : 450);
  }
  composer.addEventListener('pointerdown', () => { if (!own) takeOver(); });
  composer.addEventListener('keydown', e => {
    if (own) {
      if (e.key === 'Enter' && !e.shiftKey && !e.isComposing) { e.preventDefault(); form.requestSubmit(); }
      return;
    }
    if (e.key === 'Tab' || e.key === 'Shift' || e.key === 'Escape' || e.metaKey || e.ctrlKey || e.altKey) return;
    if (e.key === 'Enter') { e.preventDefault(); if (run.active && composer.value) run.skipping = true; return; }
    takeOver();
  });
  composer.addEventListener('input', () => { fit(); if (own) { sendBtn.disabled = !composer.value.trim(); askInput.value = composer.value; } });
  form.addEventListener('submit', e => {
    e.preventDefault();
    if (!own) { if (run.active && composer.value) run.skipping = true; return; }
    const text = composer.value.trim();
    if (text) handOff(text);
  });
  /* The hero input drives the same chat: what you type shows in the chat's composer, Enter hands it off. */
  /* Round G: only where the chat sits beside the input (the two-column hero). Below 1200 the chat is further down the
     page, so typing up here leaves the example alone and Enter goes straight to /get-help with the words kept. */
  const beside = window.matchMedia('(min-width: 1200px)');
  askInput.addEventListener('pointerdown', () => { if (!own && beside.matches) takeOver(); });
  askInput.addEventListener('keydown', e => {
    if (own || !beside.matches || e.key === 'Tab' || e.key === 'Shift' || e.key === 'Escape' || e.key === 'Enter' || e.metaKey || e.ctrlKey || e.altKey) return;
    takeOver();
  });
  askInput.addEventListener('input', () => { if (!beside.matches && !own) return; if (!own) takeOver(); composer.value = askInput.value; fit(); sendBtn.disabled = !askInput.value.trim(); });
  askForm.addEventListener('submit', e => {
    const text = askInput.value.trim();
    if (!text) return; /* an empty pill is the plain "Describe your task" button: /get-help */
    e.preventDefault();
    if (!beside.matches && !own) { try { sessionStorage.setItem('hx-intake-draft', text); } catch (_) {} window.location.assign('/get-help'); return; }
    if (!own) takeOver();
    handOff(text);
  });

  /* ---------- controls ---------- */
  playBtn.addEventListener('click', () => {
    const mode = playBtn.dataset.mode;
    if (mode === 'replay') { if (reduce.matches) renderFinal(current); else play(current); return; }
    userPaused = mode === 'pause';
    setControl(userPaused ? 'play' : 'pause');
    updatePlaying();
  });
  document.querySelectorAll('[data-chips]').forEach(group => {
    group.addEventListener('click', e => {
      const b = e.target.closest('.btn-sec');
      if (!b) return;
      own = false;
      askInput.value = '';
      $('[data-composer-label]').textContent = 'Message HustleXP (example message, written for you)';
      if (reduce.matches) renderFinal(b.dataset.key); else play(b.dataset.key);
    });
  });
  /* round O: the stepper. Click, Enter or Space shows a step; Left and Right (Home, End) move along it and show the step */
  stepBtns.forEach((b, i) => {
    b.addEventListener('click', () => show(b.dataset.step));
    b.addEventListener('keydown', e => {
      const k = { ArrowLeft: i - 1, ArrowRight: i + 1, Home: 0, End: stepBtns.length - 1 }[e.key];
      if (k === undefined) return;
      e.preventDefault();
      const t = stepBtns[Math.max(0, Math.min(stepBtns.length - 1, k))];
      t.focus(); show(t.dataset.step);
    });
  });
  /* Hovering inside the chat pauses it (WCAG 2.2.2); leaving the view pauses it too. */
  const panel = $('.panel', stage);
  panel.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') { hovering = true; updatePlaying(); } });
  panel.addEventListener('pointerleave', () => { hovering = false; updatePlaying(); });
  const io = new IntersectionObserver(([entry]) => { offscreen = entry.intersectionRatio < 0.35; updatePlaying(); }, { threshold: [0, 0.35, 1] });
  io.observe(stage);
  let rz; window.addEventListener('resize', () => { clearTimeout(rz); rz = setTimeout(() => toLatest(false), 120); });


  /* "Try the demo" (deck): starts the example from the top, here on the page (it never navigates). If the stage is not
     on screen it scrolls to it first; focus moves to the chat so keyboard users land where it plays. */
  document.querySelectorAll('[data-demo]').forEach(b => b.addEventListener('click', () => {
    const r = stage.getBoundingClientRect();
    if (r.top < 60 || r.top > innerHeight * 0.5) stage.scrollIntoView({ behavior: reduce.matches ? 'auto' : 'smooth', block: r.height > innerHeight ? 'start' : 'center' });
    own = false; askInput.value = '';
    $('[data-composer-label]').textContent = 'Message HustleXP (example message, written for you)';
    if (reduce.matches) renderFinal(current); else play(current);
  }));

  window.hxDemo = { play, renderFinal, show, current: () => current, pause: () => { userPaused = true; updatePlaying(); }, resume: () => { userPaused = false; updatePlaying(); }, time: () => vt, state: () => stage.dataset.state, status: () => status.textContent, mode: () => playBtn.dataset.mode };

  /* The script plays on load only where the visitor can watch it (the stage mostly on screen, as in the two-column
     hero). Elsewhere the chat rests on its finished state and Replay plays it: never an empty first state on arrival. */
  const rect = stage.getBoundingClientRect();
  const seen = Math.max(0, Math.min(rect.bottom, innerHeight) - Math.max(rect.top, 0)) / Math.max(1, rect.height);
  if (reduce.matches || FREEZE || seen < 0.6) renderFinal('gutters');
  else play('gutters');
})();
/*/before*/
/* ---------- round P: the hero demo [founder: "a little buggy ... polish enhancement upgrades to make it like
   enterprise grade UI"]. One controller for the card (diagnosis.md):
   - one clock for the script (requestAnimationFrame, paused while the card is hovered, off screen or paused) and one
     run number: a chip, a step, Replay, the visitor's own words or a new run bump it, which drops every wait still
     pending, so two runs never animate at once;
   - one transition, toStage(): the stepper's indicator slides to the step (Motion's spring at bounce 0), what leaves
     fades and lifts 6 px (fast), and the rows arriving fade and rise 8 px (base), 35 ms apart, from the moment what
     leaves is at a tenth (64 ms). What the two stages share stays put. The chat log moves by FLIP (a transform), never
     by a smooth scroll;
   - one timing system (02-Tokens/Motion.md): fast 120, base 200, slow 320, one curve. Only opacity and transform move,
     with will-change only while they run;
   - reduced motion, ?poster and ?final: every change is instant, everything still works.
   Round P2 (critique-p/review.md: "the demo moves as one beat"):
   - every move of a step is set going in the input's own task, timed by the animations themselves (a delay on the
     arriving rows, never a timer a busy page can stretch). The chat a step brings is written into a second, hidden log
     at the click (swapLog), so nothing waits for what leaves before it can be rewritten;
   - a step under 300 ms after the last one swaps in one frame: no fade, the lower card never empty;
   - the indicator's spring is 0.2 s (bounce 0): 95% at about 180 ms, on the content's beat;
   - the scripted answer types at 34 ms a character, 100 ms more after a comma or a period, into a fixed two-line
     composer (66 px), so it wraps and never scrolls sideways;
   - the composer's placeholder and text change by a fade, never in one frame. ---------- */
(() => {
  const root = document.documentElement;
  if (!root.classList.contains('round-p')) return;
  const T = { fast: 120, base: 200, slow: 320, ease: 'cubic-bezier(0.2, 0, 0, 1)', stagger: 35, lift: 6, rise: 8, msg: 4 };
  T.hand = 64;    /* the hand-off: the incoming rows start as the outgoing ones are at a tenth (64 ms into fast, on the one curve), so the body never sits empty and two stages are never both readable */
  T.quick = 300;  /* P2 [critic]: a step this soon after the last one swaps in one frame */
  /* the indicator's spring: Motion's (bounce 0, visual duration 0.2 s; P2, critic: 95% at ~190 ms, settled by 350) as
     the native animation's linear() easing */
  const SPRING = (() => {
    try {
      const m = /^(\d+)ms (linear\(.*\))$/.exec(String(window.Motion.spring({ keyframes: [0, 1], bounce: 0, visualDuration: 0.2 })));
      if (m && CSS.supports('animation-timing-function', m[2])) return { duration: +m[1], easing: m[2] };
    } catch (_) {}
    return { duration: T.base, easing: T.ease };
  })();
  /* the chat's one rhythm: every reply takes the same beats (round O's ran 160 to 1600 ms, set by the reply's length).
     P2 [critic]: the answer types at 34 ms a character and rests 100 ms after a comma or a period, as typing reads */
  const BEAT = { think: 450, reply: 1100, read: 1000, readLast: 1400, char: 34, rest: 100, send: 260 };
  /* The demo's scripted jobs, word for word from the product: src/features/demo/scenarios.ts (wt-states @ a0c8dc7).
     Round F: each business has an identity (monogram, role name, true meta line), a one-line scope and a timing,
     and the request fills a fixed set of rows as the chat goes. */
  const SCENARIOS = {
    /* Round I: the hero's default. The founder's clip shows a man on a ladder clearing a house's gutters (the job
       Dennis recommended HustleXP for on Nextdoor), so the default job is gutter cleaning, written in the style of the
       product's scenarios: the customer's message, one question about the house, the answer, the request. 7.5% fee. */
    gutters: {
      business: 'Redmond gutter business', mono: 'RG', job: 'Gutter cleaning', area: 'Redmond', scope: 'Clear all 140 ft of gutter and haul the leaves away', timing: 'Sat, Dec 5, morning',
      exchanges: [
        { customer: 'I need the gutters on my house cleaned out. They’re full of leaves.', assistant: 'How many stories is the house, and about how long are the gutters?' },
        { customer: 'Two stories, about 140 feet of gutter around the house.' },
      ],
      rows: [['Job', [[1, 'Clean the gutters'], [2, 'Clean the gutters on a 2-\u2060story home']]], ['Issue', [[1, 'Full of leaves']]], ['Home', [[2, 'Two stories']]], ['Gutters', [[2, 'About 140 ft']]]],
      work: { title: 'Clean the gutters on a 2-\u2060story home', line: 'About 140 ft of gutter, full of leaves.' },
      quote: 18000, fee: 1350,
      /* round O: no product photo exists for gutters; a still from the founder's own clip (proof/make.py) */
      proof: { src: 'proof-gutters.webp', alt: 'Proof photo: a bucket full of the leaves cleared from the gutters', pos: '50% 50%' },
    },
    /* Round G: the wall-mounting job. The hero clip shows a man drilling a bracket into a living room wall, so the default
       job is the product's wall-mounting scenario (scenarios.ts id "tv"), word for word. */
    tv: {
      business: 'Sammamish mounting business', mono: 'SM', job: 'TV and fixture mounting', area: 'Sammamish', scope: 'Mount on the studs with your tilting mount', timing: 'Sat, Dec 5, afternoon',
      exchanges: [
        { customer: 'I want my 55 inch TV mounted on the living room wall.', assistant: 'What is the wall made of, and do you already have a wall mount?' },
        { customer: 'It’s drywall, and I bought a tilting mount for it.' },
      ],
      rows: [['Job', [[1, 'Mount a 55-inch TV'], [2, 'Mount a 55-inch TV on drywall']]], ['Room', [[1, 'Living room']]], ['Wall', [[2, 'Drywall']]], ['Materials', [[2, 'Tilting wall mount (you supply)']]]],
      work: { title: 'Mount a 55-inch TV on drywall', line: 'Living room. Find the studs and mount the TV level.' },
      quote: 11000, fee: 825,
      /* round O: the product's own demo proof photos (public/demo/proof-*.webp, scenarios.ts proofAlt), cropped to the card */
      proof: { src: 'proof-tv.webp', alt: 'Proof photo: a TV mounted level on a living room wall', pos: '50% 40%' },
    },
    faucet: {
      business: 'Redmond plumbing business', mono: 'RP', job: 'Faucet repair', area: 'Redmond', scope: 'Replace the faucet cartridge and test for leaks', timing: 'Fri, Dec 4, afternoon',
      exchanges: [
        { customer: 'My kitchen faucet keeps dripping even when it’s turned off.', assistant: 'Is the water dripping from the spout, or leaking around the base of the faucet?' },
        { customer: 'From the spout. It’s a single-handle faucet.', assistant: 'Do you know where the water shut-\u2060off valve under the sink is?' },
        { customer: 'Yes, there’s a shut-\u2060off valve under the sink.' },
      ],
      rows: [['Job', [[1, 'Repair a dripping kitchen faucet']]], ['Fixture', [[2, 'Single-handle kitchen faucet']]], ['Issue', [[2, 'Drips from the spout']]], ['Shut-off', [[3, 'Valve under the sink']]]],
      work: { title: 'Repair a dripping kitchen faucet', line: 'Single-handle faucet, drips from the spout.' },
      quote: 13500, fee: 1013,
      proof: { src: 'proof-faucet.webp', alt: 'Proof photo: a repaired kitchen faucet with no drip', pos: '50% 50%' },
    },
    cleaning: {
      business: 'Kirkland cleaning business', mono: 'KC', job: 'House cleaning', area: 'Kirkland', scope: 'Full clean, extra time on the kitchen and bathroom', timing: 'Fri, Dec 4, morning',
      exchanges: [
        { customer: 'I have guests coming this weekend and need my place cleaned.', assistant: 'How many bedrooms and bathrooms does your home have?' },
        { customer: 'Two bedrooms and one bathroom.', assistant: 'Anything that needs extra attention, like the kitchen or floors?' },
        { customer: 'The kitchen and the bathroom, please. I have the cleaning supplies.' },
      ],
      rows: [['Job', [[1, 'Clean a home before guests'], [2, 'Clean a 2-bedroom, 1-bathroom home']]], ['Rooms', [[2, '2 bedrooms, 1 bathroom']]], ['Focus', [[3, 'Kitchen and bathroom']]], ['Supplies', [[3, 'You supply them']]]],
      work: { title: 'Clean a 2-bedroom, 1-bathroom home', line: 'Extra attention on the kitchen and bathroom.' },
      quote: 16000, fee: 1200,
      proof: { src: 'proof-cleaning.webp', alt: 'Proof photo: a clean, tidy living room', pos: '50% 55%' },
    },
  };

  /* The hero clip for each job, where an approved clip matches it (faucet: a business arriving with its tool bag;
     cleaning: a cleaner walking up with a vacuum and supplies). */
  const CLIPS = {
    gutters: { src: 'video/hero-gutters', label: 'A man on a ladder scoops leaves out of a house’s gutters into a bucket' },
    tv: { src: 'video/hero-tv', label: 'A man drills a shelf bracket into a living room wall' },
    faucet: { src: 'video/hero-faucet', label: 'A man carries a tool bag from his truck to a house' },
    cleaning: { src: 'video/hero-cleaning', label: 'A woman carries a vacuum and cleaning supplies up to a house' },
  };
  const ORB = '<span class="hx-orb" aria-hidden="true"><span class="hx-orb__sheen"></span><span class="hx-orb__eyes"><span class="hx-orb__eye"></span><span class="hx-orb__eye"></span></span></span>';
  const money = c => '$' + (c / 100).toFixed(2);
  const esc = s => String(s).replace(/[&<>"]/g, ch => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[ch]);
  const CHECK = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3.5 8.5l3 3 6-7" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>';

  const $ = (sel, r = document) => r.querySelector(sel);
  const stage = $('#demo'), panel = $('.panel', stage), head = $('.panel-head', stage), ind = $('[data-ind]');
  let log = $('[data-log]'), scroller = $('[data-scroll]');   /* P2: the chat on show (there are two logs; see swapLog) */
  const compose = $('.compose', stage);
  const composer = $('[data-composer]'), sendBtn = $('[data-send]'), form = $('[data-form]');
  const pin = $('[data-pin]'), biz = $('[data-biz]'), tags = $('.sb-sub .q-tags', biz), proofl = $('.sb-done', biz);
  const qbody = $('[data-qbody]'), qb = $('[data-qb]'), sched = $('[data-sched]'), scIn = $('[data-sc]'), done = $('[data-done]'), dnIn = $('[data-dn]');
  const stepBtns = [...document.querySelectorAll('[data-step]')];
  const pinTitle = $('[data-pin-title]'), pinLine = $('[data-pin-line]');
  const playBtn = $('[data-play]'), announce = $('[data-announce]');
  const askForm = $('[data-ask]'), askInput = $('[data-ask-input]');
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)');
  const FREEZE = /[?&](final|poster)\b/.test(location.search);
  const still = () => reduce.matches || FREEZE;
  const label = t => { $('[data-composer-label]').textContent = t; };

  /* ---------- the stage contents for a job (the quote, the appointment, the proof; the shared rows) ---------- */
  const quoteHtml = (sc, chosen) => `<div class="q-head"><span class="mono" aria-hidden="true">${esc(sc.mono)}</span><div class="q-id"><p class="q-name">${esc(sc.business)}</p><p class="q-tags"><span class="q-tag">Insured</span><span class="q-tag q-rev"><span class="check" aria-hidden="true">${CHECK}</span>Quote reviewed</span></p></div></div>
    <p class="q-scope">${esc(sc.scope)}</p>
    <div class="q-sum"><div><p class="label q-label">Quote before tax</p><p class="q-amount">${money(sc.quote + sc.fee)}</p></div>
    <dl class="rows"><div><dt>Service price</dt><dd>${money(sc.quote)}</dd></div><div><dt>HustleXP platform fee</dt><dd>${money(sc.fee)}</dd></div><div><dt>Timing</dt><dd>${esc(sc.timing)}</dd></div></dl></div>
    <div class="q-act"><span class="q-btn${chosen ? ' is-chosen' : ''}" aria-hidden="true"><span class="q-lit"></span><span class="q-choose">Choose this quote</span><span class="q-sel"><span class="check">${CHECK}</span>Quote chosen<span class="q-next">Payment comes next</span></span></span></div>`;
  const day = sc => sc.timing.split(', ').slice(0, 2).join(', ');
  const part = sc => { const p = sc.timing.split(', ')[2] || ''; return p.charAt(0).toUpperCase() + p.slice(1); };
  const schedHtml = sc => `<div class="sc-when"><p class="label q-label">Appointment</p><p class="sc-date"><span>${esc(day(sc))}</span><span class="sc-part">${esc(part(sc))}</span></p></div>
    <ul class="sc-ev"><li class="ev-set"><span class="check" aria-hidden="true">${CHECK}</span><span>Appointment set</span></li><li><span class="check is-wait" aria-hidden="true">${CHECK}</span><span>Work started</span></li><li><span class="check is-wait" aria-hidden="true">${CHECK}</span><span>Proof photos sent</span></li></ul>
    <p class="sc-note">The status updates here when the business starts the task.</p>`;
  const doneHtml = (sc, completed) => `<figure class="dn-ph"><img data-proof alt="${esc(sc.proof.alt)}" width="728" height="410" decoding="async" style="--pp: ${sc.proof.pos}"></figure>
    <div class="q-act"><span class="q-btn${completed ? ' is-chosen' : ''}" aria-hidden="true"><span class="q-rdy"></span><span class="q-lit"></span><span class="q-choose">Confirm complete</span><span class="q-sel"><span class="check">${CHECK}</span>Task completed</span></span></div>`;
  let rendered = null;   /* the job the stage contents show */
  function renderJob(key) {
    const sc = SCENARIOS[key];
    if (rendered !== key) {
      const keep = dnIn.querySelector('[data-proof].is-loaded');
      qb.innerHTML = quoteHtml(sc, true); scIn.innerHTML = schedHtml(sc); dnIn.innerHTML = doneHtml(sc, true);
      if (keep && keep.getAttribute('src') === sc.proof.src) dnIn.querySelector('[data-proof]').replaceWith(keep);
      $('.mono', biz).textContent = sc.mono; $('.q-name', biz).textContent = sc.business; $('.sb-done span:last-child', biz).textContent = day(sc);
      pinTitle.textContent = sc.work.title; pinLine.textContent = sc.work.line;
      rendered = key;
    }
  }
  const quoteBtn = () => $('.q-btn', qb), doneBtn = () => $('.q-btn', dnIn);
  /* the proof photo is fetched once the job gets near it (the quote chosen, or a jump to Scheduled or Done); it is drawn
     only once decoded, then fades in (CSS), so a late file never pops */
  function loadProof() {
    const im = dnIn.querySelector('[data-proof]');
    if (!im || im.getAttribute('src')) return;
    im.addEventListener('load', () => { (im.decode ? im.decode() : Promise.resolve()).catch(() => {}).then(() => im.classList.add('is-loaded')); }, { once: true });
    im.src = SCENARIOS[current].proof.src;
  }
  /* ---------- motion: every animation the card runs goes through run(), tagged, so one call finds or stops them. Each
     element of a stage carries its phase while it moves ('out', 'in'), so a step meets each element where it is ---------- */
  const ID = 'hx-p', CHAT = 'hx-p-chat', TA = 'hx-p-ta';   /* stage moves; the chat's own (messages, the log's FLIP); the composer's text */
  const ty = el => { const t = getComputedStyle(el).transform; if (!t || t === 'none') return 0; const m = t.match(/matrix(3d)?\(([^)]+)\)/); if (!m) return 0; const v = m[2].split(',').map(Number); return m[1] ? v[13] : v[5]; };
  const ours = (el, sub, id = ID) => el.getAnimations(sub ? { subtree: true } : undefined).filter(a => a.id === id);
  const phase = new Map();   /* element -> [phase, its animation] */
  function run(el, keyframes, opt, id = ID, ph = null) {
    el.style.willChange = 'opacity, transform';
    const a = el.animate(keyframes, { easing: T.ease, ...opt });
    a.id = id;
    if (ph) phase.set(el, [ph, a]);
    const end = () => {
      const p = phase.get(el); if (p && p[1] === a) phase.delete(el);
      if (!el.getAnimations().some(x => x !== a && x.id.startsWith(ID) && x.playState === 'running')) el.style.willChange = '';
    };
    a.addEventListener('finish', end); a.addEventListener('cancel', end);
    return a;
  }
  const phaseOf = el => (phase.get(el) || [null])[0];
  /* the hand-off for what leaves from opacity `seen`: the moment the one curve has it at a tenth (64 ms from full) */
  const bez = (a, b, t) => 3 * (1 - t) * (1 - t) * t * a + 3 * (1 - t) * t * t * b + t * t * t;
  function handFor(seen) {
    if (seen <= 0.1) return 0;
    const p = 1 - 0.1 / seen;   /* the progress at which seen x (1 - p) is 0.1 */
    let lo = 0, hi = 1;
    for (let k = 0; k < 24; k++) { const t = (lo + hi) / 2; if (bez(0, 1, t) < p) lo = t; else hi = t; }   /* y(t) = p on cubic-bezier(0.2, 0, 0, 1) */
    return Math.round(bez(0.2, 0, (lo + hi) / 2) * T.fast);
  }
  /* stop an element where it is: its live opacity and lift, then no animation of ours on it */
  function settle(el) {
    const o = +getComputedStyle(el).opacity, y = ty(el);
    ours(el).forEach(a => a.cancel());
    phase.delete(el);
    el.style.willChange = '';
    return { o, y };
  }
  let wanted = new Set();   /* what the stage on its way in shows */
  let lastStep = -1e9;      /* when the last step started */
  /* how much of a layer shows: its own opacity times its most visible row (rows come in one by one) */
  const ROWS = new Map();
  const rowList = el => (ROWS.get(el) ? ROWS.get(el)().flat() : []);
  function shows(el) {
    if (getComputedStyle(el).visibility === 'hidden') return 0;
    let o = +getComputedStyle(el).opacity;
    const rs = rowList(el).filter(r => r.getClientRects().length);
    if (rs.length && o > 0.02) o *= Math.max(...rs.map(r => +getComputedStyle(r).opacity));
    return o;
  }
  const arriving = el => phaseOf(el) === 'in' || rowList(el).some(r => phaseOf(r) === 'in');
  /* what leaves fades and lifts from where it is (fast). Returns how much of it showed */
  function leave(el) {
    const seen = shows(el);
    if (phaseOf(el) === 'out') return seen;   /* already on its way: it carries on */
    const { o, y } = settle(el);
    rowList(el).forEach(r => { if (phaseOf(r) === 'in' && shows(r) < 0.02) settle(r); });   /* rows that had not started never will */
    if (seen < 0.02) return 0;   /* nothing of it shows: it simply goes */
    el.classList.add('is-leaving');
    const a = run(el, [{ opacity: o, transform: `translateY(${y}px)` }, { opacity: 0, transform: `translateY(${-T.lift}px)` }], { duration: T.fast, fill: 'forwards' }, ID, 'out');
    a.finished.then(() => { el.classList.remove('is-leaving'); if (!wanted.has(el)) a.cancel(); }, () => el.classList.remove('is-leaving'));
    return seen;
  }
  /* the rows arriving, group by group, from the hand-off: each group's delay is set now, on the animation itself */
  function enter(groups, delay) {
    groups.forEach((g, i) => g.filter(Boolean).forEach(el => {
      settle(el);
      run(el, [{ opacity: 0, transform: `translateY(${T.rise}px)` }, { opacity: 1, transform: 'none' }], { duration: T.base, delay: delay + i * T.stagger, fill: 'backwards' }, ID, 'in');
    }));
  }

  /* ---------- the stepper is the status [founder, P1]: aria-current on the stage showing, a quiet bar on the steps
     passed, and one indicator that travels between steps on a transform (scaleX keeps its width on a transform too) ---------- */
  const STEPS = ['chat', 'quote', 'sched', 'done'];
  let state = stage.dataset.state;
  function placeInd(animate) {
    const b = stepBtns[STEPS.indexOf(state)];
    if (!b || !ind) return;
    const hr = head.getBoundingClientRect(), br = b.getBoundingClientRect();
    if (!br.width) return;
    const x = (br.left - hr.left).toFixed(2) + 'px', sx = (br.width / 100).toFixed(4);
    const to = `translateX(${x}) scaleX(${sx})`;
    const from = getComputedStyle(ind).transform;
    ours(ind).forEach(a => a.cancel());
    ind.style.setProperty('--ix', x); ind.style.setProperty('--is', sx);   /* its place (CSS): the animation only travels there */
    if (animate && from && from !== 'none' && from !== to && !still()) {
      ind.style.willChange = 'transform';
      const a = ind.animate([{ transform: from }, { transform: to }], { duration: SPRING.duration, easing: SPRING.easing });
      a.id = ID; a.onfinish = a.oncancel = () => { ind.style.willChange = ''; };
    }
  }
  function setSteps(animate) {
    const at = STEPS.indexOf(state);
    stepBtns.forEach((b, i) => { if (i === at) b.setAttribute('aria-current', 'step'); else b.removeAttribute('aria-current'); b.classList.toggle('is-past', i < at); });
    placeInd(animate);
  }

  /* ---------- the chat: two logs in the same place. The one on show is `scroller` / `log` (data-scroll, data-log);
     the other waits, hidden (CSS), for the next chat a step brings, which is written into it at the click while the
     one on show is still leaving (P2 [critic]: "write the new job into a hidden second chat log") ---------- */
  const spareScroller = scroller.cloneNode(false), spareLog = log.cloneNode(false);
  spareScroller.removeAttribute('data-scroll'); spareLog.removeAttribute('data-log');
  spareScroller.appendChild(spareLog); scroller.after(spareScroller);
  const scrollers = [scroller, spareScroller];
  function swapLog(write) {
    const s = scrollers.find(x => x !== scroller), l = s.firstElementChild;
    settle(s); ours(l, false, CHAT).forEach(a => a.cancel());
    l.innerHTML = '';
    const was = [scroller, log];
    s.setAttribute('data-scroll', ''); l.setAttribute('data-log', '');
    was[0].removeAttribute('data-scroll'); was[1].removeAttribute('data-log');
    scroller = s; log = l;
    write(l);
    s.scrollTop = s.scrollHeight;
    return was[0];
  }

  /* ---------- the one transition ---------- */
  const lay = s => s === 'chat' ? [scroller, compose] : s === 'done' ? [pin, biz, proofl, done] : [pin, biz, tags, s === 'quote' ? qbody : sched];
  const every = () => [...scrollers, compose, pin, biz, tags, proofl, qbody, sched, done];
  const isBody = el => el === qbody || el === sched || el === done;
  /* the business row's second line: the quote's tags or the proof line, by stage (CSS). When the row leaves, the line
     it shows is held as it is, so it never swaps while the row fades */
  function holdSub() {
    [tags, proofl].forEach(el => {
      const o = +getComputedStyle(el).opacity * (getComputedStyle(el).visibility === 'hidden' ? 0 : 1);
      ours(el).forEach(a => a.cancel());
      if (o > 0.02) el.classList.add('is-leaving');
      const a = run(el, [{ opacity: o }, { opacity: o }], { duration: T.fast, fill: 'forwards' });
      a.finished.then(() => { el.classList.remove('is-leaving'); a.cancel(); }, () => el.classList.remove('is-leaving'));
    });
  }
  const rowsOf = {
    chat: () => [],
    quote: () => { const k = [...qb.children].filter(e => !e.classList.contains('q-head')); return [k.filter(e => !e.classList.contains('q-act')), k.filter(e => e.classList.contains('q-act'))]; },
    sched: () => [...scIn.children].map(e => [e]),
    done: () => [...dnIn.children].map(e => [e]),
  };
  ROWS.set(qbody, () => rowsOf.quote()); ROWS.set(sched, () => rowsOf.sched()); ROWS.set(done, () => rowsOf.done());
  let tgen = 0, pending = [];
  const timers = new Set();
  function later(ms, fn) { const g = tgen; const t = setTimeout(() => { timers.delete(t); if (g === tgen) fn(); }, ms); timers.add(t); }
  /* rewrites of what is leaving: once it has gone, or at once when the next step comes first */
  function flush() { const p = pending; pending = []; p.forEach(f => f()); }
  /* a state change made with the transitions of the given elements off, so it lands at once (what arrives is not on
     screen yet, or the step swaps in one frame) */
  function snap(els, fn) {
    els.forEach(el => el.classList.add('is-snap'));
    fn();
    void panel.offsetWidth;
    els.forEach(el => el.classList.remove('is-snap'));
  }
  /* to: the step. mutate: the state the step shows (classes; run at once, nothing it touches is on screen or it is the
     step's own change). chat: writes the chat the step brings into the hidden log. after: rewrites what leaves, once it
     has gone. instant: reduced motion, ?final, ?poster */
  function toStage(to, { mutate = null, chat = null, after = null, instant = still() } = {}) {
    flush();
    tgen++; timers.forEach(clearTimeout); timers.clear();
    const from = state, now = performance.now();
    const quick = !instant && now - lastStep < T.quick;
    lastStep = instant ? -1e9 : now;
    const was = lay(from);
    if (chat) swapLog(chat);
    const next = new Set(lay(to));
    state = to; wanted = next;
    let live = false;   /* the composer stays on screen through this step (its text then changes by a fade) */
    const apply = () => {
      stage.dataset.state = to;
      qbody.inert = to !== 'quote'; sched.inert = to !== 'sched'; done.inert = to !== 'done';
      stepText = live;
      try { if (mutate) mutate(); } finally { stepText = null; }
    };
    /* instant, or the visitor stepping fast (P2 [critic]: under 300 ms, swap in one frame): whatever moves stops, and the
       step shows whole on the next frame; only the indicator travels */
    if (instant || quick) {
      panel.getAnimations({ subtree: true }).forEach(a => { if (a.id === ID || a.id === CHAT || a.id === TA) a.cancel(); });
      finishText(); phase.clear();
      every().forEach(el => { el.classList.remove('is-leaving'); el.style.willChange = ''; });
      snap(every(), apply);
      if (to === 'chat') scroller.scrollTop = scroller.scrollHeight;
      setSteps(!instant);
      if (after) after();
      return;
    }
    /* kept: in this stage and the next, and at rest or on its way in (it carries on) */
    const kept = new Set(every().filter(el => was.includes(el) && next.has(el) && phaseOf(el) !== 'out' && (arriving(el) || shows(el) > 0.98)));
    if (kept.has(biz) && !kept.has(pin)) kept.delete(biz);
    let seen = 0;
    for (const el of every()) {
      if (kept.has(el)) continue;
      if (!was.includes(el) && !ours(el).length && !el.classList.contains('is-leaving')) continue;
      if ((el === tags || el === proofl) && !kept.has(biz)) continue;   /* it goes with its row */
      const s = leave(el);
      if (s && el === biz) holdSub();
      seen = Math.max(seen, s);
    }
    const incoming = [...next].filter(el => !kept.has(el) && !((el === tags || el === proofl) && !kept.has(biz)));
    live = kept.has(compose);
    snap(incoming, apply);
    setSteps(true);
    if (to === 'chat') scroller.scrollTop = scroller.scrollHeight;   /* the chat opens on its latest message */
    if (incoming.includes(biz)) [tags, proofl].forEach(settle);       /* the row comes back with its own line */
    /* the stage bodies are released (their rows carry the entrance); everything is set going now, from the hand-off */
    incoming.forEach(el => { if (isBody(el)) settle(el); });
    const top = incoming.filter(el => el === pin || el === biz);
    const groups = [];
    if (top.length) groups.push(top);
    if (incoming.includes(scroller)) groups.push([scroller]);
    if (incoming.includes(compose)) groups.push([compose]);
    if (incoming.some(isBody)) groups.push(...rowsOf[to]());
    while (groups.length > 3) { const l = groups.pop(); groups[groups.length - 1] = groups[groups.length - 1].concat(l); }
    enter(groups, handFor(seen));
    if (after) { pending.push(after); later(T.fast + 40, flush); }
  }

  /* ---------- the composer's text and placeholder change by a fade (P2 [critic]: never in one frame). 'swap': the old
     fades out (fast), the new fades in (base); 'in': the change lands now and fades in (a send: the text goes with its
     bubble, the placeholder fades in); 'now': at once (the visitor's own input) ---------- */
  let textTask = null, stepText = null;   /* stepText: inside a step, whether the composer stays on screen through it */
  function finishText() {
    if (!textTask) return;
    const t = textTask; textTask = null; clearTimeout(t.timer); ours(composer, false, TA).forEach(a => a.cancel()); t.fn();
  }
  function setText(fn, mode = 'swap') {
    const o = +getComputedStyle(composer).opacity;   /* where the text is now (a fade may be under way) */
    finishText();
    ours(composer, false, TA).forEach(a => a.cancel());
    const v0 = composer.value, p0 = composer.placeholder;
    fn();
    const v1 = composer.value, p1 = composer.placeholder;
    const on = stepText !== null ? stepText : state === 'chat' && shows(compose) >= 0.5;
    /* nothing the visitor sees changes (the same placeholder over an empty box), or no fade: it simply lands */
    if ((v0 || p0) === (v1 || p1) || mode === 'now' || still() || !on) return;
    if (mode === 'in') { run(composer, [{ opacity: 0 }, { opacity: 1 }], { duration: T.base }, TA); return; }
    composer.value = v0; composer.placeholder = p0;   /* the old text leaves first */
    run(composer, [{ opacity: o }, { opacity: 0 }], { duration: T.fast, fill: 'forwards' }, TA);
    const land = () => { composer.value = v1; composer.placeholder = p1; };
    const t = textTask = { fn: land, timer: setTimeout(() => {
      if (textTask !== t) return;
      textTask = null; ours(composer, false, TA).forEach(a => a.cancel()); land();
      run(composer, [{ opacity: 0 }, { opacity: 1 }], { duration: T.base }, TA);
    }, T.fast) };
  }

  /* ---------- the chat ---------- */
  /* FLIP: where the first message is, the change, pinned to the latest message, then the log moves from where it was */
  function flip(change, animate = true) {
    const first = log.firstElementChild, y0 = first ? first.getBoundingClientRect().top : null;
    ours(log, false, CHAT).forEach(a => a.cancel());
    change();
    scroller.scrollTop = scroller.scrollHeight;
    if (!animate || still() || y0 === null || !first.isConnected || state !== 'chat') return;
    const dy = y0 - first.getBoundingClientRect().top;
    if (Math.abs(dy) > 0.5) run(log, [{ transform: `translateY(${dy.toFixed(2)}px)` }, { transform: 'none' }], { duration: T.base }, CHAT);
  }
  /* a message: the log makes room by FLIP, the message fades in and rises 4 px (base). `into`: a log not on show (the
     hidden one being written for the next step): no motion */
  function li(role, html, { anim = true, cls = '', into = null } = {}) {
    const el = document.createElement('li');
    el.dataset.role = role; if (cls) el.className = cls;
    el.innerHTML = html;
    if (into) { into.appendChild(el); return el; }
    if (anim) flip(() => log.appendChild(el)); else log.appendChild(el);
    if (anim && !still()) run(el, [{ opacity: 0, transform: `translateY(${T.msg}px)` }, { opacity: 1, transform: 'none' }], { duration: T.base }, CHAT);
    return el;
  }
  const bubble = t => `<p class="bubble"><span class="sr-only">You: </span>${esc(t)}</p>`;
  const sayHtml = t => `<p class="say"><span class="sr-only">HustleXP: </span>${esc(t)}</p>`;
  const readyHtml = sc => `<p class="say"><span class="sr-only">HustleXP: </span>Got it. Here’s your request.</p>
    <div class="ready"><span class="check" aria-hidden="true">${CHECK}</span><p class="ui-title">${esc(sc.work.title)}</p><p>${esc(sc.work.line)}</p></div>`;
  /* the product's thinking row (ConversationParts Thinking): the orb beside one line, the only place the orb appears */
  function thinking(text = 'Reading your message') {
    const el = li('assistant', `<span class="thinking" aria-hidden="true">${ORB}<span>${esc(text)}</span></span><span class="sr-only">${esc(text)}</span>`);
    el.setAttribute('role', 'status');
    stage.classList.add('is-working');
    return el;
  }
  /* it fades out where it is (fast), then goes; the reply takes its place */
  async function unthink(el) {
    if (!still()) { const o = +getComputedStyle(el).opacity; ours(el, false, CHAT).forEach(a => a.cancel()); run(el, [{ opacity: o }, { opacity: 0 }], { duration: T.fast, fill: 'forwards' }, CHAT); await wait(T.fast); }
    flip(() => el.remove());
    stage.classList.remove('is-working');
  }
  let logDone = false;   /* the log on show holds the job's whole conversation */
  const fullLog = sc => l => {
    sc.exchanges.forEach(e => { li('customer', bubble(e.customer), { into: l }); if (e.assistant) li('assistant', sayHtml(e.assistant), { into: l }); });
    li('assistant', readyHtml(sc), { into: l, cls: 'ready-li' });
    logDone = true;
    stage.classList.remove('is-working');
  };
  function say(text) { announce.textContent = ''; setTimeout(() => { announce.textContent = text; }, 30); }

  /* ---------- the clock: pausable waits (round O's), dropped all at once by cancelRun() ---------- */
  let vt = 0, lastTs = null, playing = false, userPaused = false, offscreen = false, hovering = false;
  const sleepers = new Set();
  function tick(ts) {
    if (lastTs !== null && playing) vt += Math.min(ts - lastTs, 100);
    lastTs = ts;
    for (const s of [...sleepers]) if (vt >= s.at || s.skip()) { sleepers.delete(s); s.resolve(); }
    requestAnimationFrame(tick);
  }
  requestAnimationFrame(tick);
  const CANCELLED = Symbol('cancelled');
  const run_ = { id: 0, active: false, skipping: false, cursor: 0 };
  function wait(ms, skippable = false) {
    const id = run_.id;
    run_.cursor = Math.max(run_.cursor, vt - 50) + ms;
    const at = run_.cursor;
    return new Promise((resolve, reject) => {
      sleepers.add({ at, skip: () => skippable && run_.skipping, resolve: () => { if (skippable && run_.skipping) run_.cursor = vt; return id === run_.id ? resolve() : reject(CANCELLED); } });
    });
  }
  function updatePlaying() {
    playing = run_.active && !userPaused && !offscreen && !hovering;
    stage.classList.toggle('is-paused', !playing);
  }
  function setControl(mode) {
    playBtn.dataset.mode = mode;
    playBtn.textContent = { pause: 'Pause the demo', play: 'Play the demo', replay: 'Replay the demo' }[mode];
  }
  function cancelRun() { run_.id++; run_.active = false; run_.skipping = false; sleepers.clear(); updatePlaying(); }

  /* ---------- the script ---------- */
  let current = 'gutters', own = false;
  function chips(key) { document.querySelectorAll('[data-chips] .btn-sec').forEach(c => c.setAttribute('aria-pressed', String(c.dataset.key === key))); }
  /* P2 [critic]: typed as a person types: 34 ms a character, 100 ms more after a comma or a period; the answer wraps in
     the two-line composer (it never scrolls sideways) */
  async function typeIn(text) {
    const at = [];   /* when each character lands, from the first */
    let t = 0;
    for (let i = 0; i < text.length; i++) { at.push(t); t += BEAT.char + (/[,.]/.test(text[i]) && i < text.length - 1 ? BEAT.rest : 0); }
    composer.value = ''; sendBtn.disabled = false;
    const t0 = vt;
    for (;;) {
      let n = text.length;
      if (!run_.skipping) { n = 0; while (n < text.length && at[n] <= vt - t0) n++; n = Math.max(1, n); }
      if (composer.value.length !== n) { composer.value = text.slice(0, n); composer.scrollTop = composer.scrollHeight; }
      if (n >= text.length) break;
      await wait(1);
    }
    await wait(BEAT.send, true);
  }
  const resetJob = key => () => {
    renderJob(key);
    quoteBtn().classList.remove('is-chosen'); doneBtn().classList.remove('is-chosen', 'is-ready');
    stage.classList.remove('rev-in', 'sc-set');
  };
  async function play(key, { first = false } = {}) {
    cancelRun();
    own = false;
    const sc = SCENARIOS[key];
    current = key;
    if (window.hxVideo) window.hxVideo.heroClip(key, CLIPS[key]);
    chips(key);
    run_.active = true; run_.cursor = vt;
    const id = run_.id;
    setControl('pause'); playBtn.hidden = false; userPaused = false; updatePlaying();
    composer.readOnly = true;
    const fresh = () => { composer.value = ''; composer.style.height = ''; composer.placeholder = 'Type your answer'; sendBtn.disabled = true; };
    /* the job's first message goes into the hidden log now; what the other stages show is rewritten once they have gone */
    toStage('chat', { instant: first || still(), chat: l => { logDone = false; li('customer', bubble(sc.exchanges[0].customer), { into: l }); },
      mutate: () => { stage.classList.remove('is-working'); setText(fresh); }, after: resetJob(key) });
    try {
      if (first && document.fonts && document.fonts.status !== 'loaded') {   /* the script starts once the type has settled */
        await Promise.race([document.fonts.ready, new Promise(r => setTimeout(r, 1200))]);
        if (id !== run_.id) return;
        run_.cursor = vt;
      }
      await wait(first ? 300 : T.hand + T.base + 3 * T.stagger);
      const n = sc.exchanges.length;
      for (let i = 0; i < n; i++) {
        const ex = sc.exchanges[i];
        if (i > 0) {
          await typeIn(ex.customer);
          run_.skipping = false;
          sendBtn.classList.add('is-pressed'); await wait(T.fast); sendBtn.classList.remove('is-pressed');
          setText(() => { composer.value = ''; composer.scrollTop = 0; sendBtn.disabled = true; }, 'in');
          li('customer', bubble(ex.customer));
        }
        await wait(BEAT.think);
        const t = thinking();
        await wait(BEAT.reply);
        await unthink(t);
        const last = i === n - 1;
        if (ex.assistant) li('assistant', sayHtml(ex.assistant)); else { li('assistant', readyHtml(sc), { cls: 'ready-li' }); logDone = true; }
        const ph = last ? 'Add or correct anything' : 'Type your answer';
        if (composer.placeholder !== ph) setText(() => { composer.placeholder = ph; });
        await wait(last ? BEAT.readLast : BEAT.read);
      }
      /* Quote: the request row, the business and the quote come in; "Quote reviewed" lands, then the quote is chosen */
      toStage('quote');
      say(`Example quote from a ${sc.business}: ${money(sc.quote + sc.fee)} before tax.`);
      await wait(T.hand + 2 * T.stagger + T.base + 400);
      stage.classList.add('rev-in');
      say('Quote reviewed by HustleXP.');
      await wait(1500);
      const qbtn = quoteBtn();
      qbtn.classList.add('is-pressed'); await wait(T.fast);
      qbtn.classList.remove('is-pressed'); qbtn.classList.add('is-chosen');
      say('Quote chosen. Payment comes next.');
      loadProof();
      await wait(1600);
      /* Scheduled: the appointment, then "Appointment set" */
      toStage('sched');
      await wait(T.hand + 2 * T.stagger + T.base + 300);
      stage.classList.add('sc-set');
      say(`Appointment set: ${sc.timing}.`);
      await wait(2200);
      /* Done: the proof photo and the business's proof line, then "Confirm complete" lands as "Task completed" */
      toStage('done');
      say(`Proof photos sent by the ${sc.business}.`);
      await wait(T.hand + T.stagger + T.base + 1100);
      const cb = doneBtn();
      cb.classList.add('is-ready'); await wait(900);
      cb.classList.add('is-pressed'); await wait(T.fast);
      cb.classList.remove('is-pressed', 'is-ready'); cb.classList.add('is-chosen');
      say('Task completed.');
      await wait(240);
      if (id === run_.id) { run_.active = false; updatePlaying(); setControl('replay'); }
    } catch (e) { if (e !== CANCELLED) throw e; }
  }
  /* a stage as it ends, for the job on show (the stepper, reduced motion, ?poster): the quote reviewed and chosen, the
     appointment set, the work confirmed (the whole conversation is written by the step's chat) */
  function finalize(step) {
    renderJob(current);
    quoteBtn().classList.add('is-chosen'); stage.classList.add('rev-in');
    if (step === 'sched' || step === 'done') { stage.classList.add('sc-set'); loadProof(); }
    if (step === 'done') { const b = doneBtn(); b.classList.remove('is-ready'); b.classList.add('is-chosen'); }
  }
  const settled = () => { composer.value = ''; composer.style.height = ''; composer.scrollTop = 0; composer.placeholder = 'Add or correct anything'; sendBtn.disabled = true; };
  function renderFinal(key, step = 'quote') {
    cancelRun(); own = false;
    const job = rendered !== key || !logDone;
    current = key;
    if (window.hxVideo) window.hxVideo.heroClip(key, CLIPS[key]);
    chips(key);
    toStage(step, { instant: true, chat: job ? fullLog(SCENARIOS[key]) : null, mutate: () => { stage.classList.remove('is-working'); settled(); finalize(step); } });
    scroller.scrollTop = scroller.scrollHeight;
    setControl('replay'); playBtn.hidden = false;
  }
  const SAY = { chat: sc => `Example request: ${sc.work.title}.`, quote: sc => `Example quote from a ${sc.business}: ${money(sc.quote + sc.fee)} before tax. Quote chosen.`,
    sched: sc => `Appointment set: ${sc.timing}.`, done: sc => `Proof photos sent by the ${sc.business}. Task completed.` };
  function show(step) {
    own = false; askInput.value = '';
    label('Message HustleXP (example message, written for you)');
    composer.readOnly = true;
    cancelRun(); setControl('replay'); playBtn.hidden = false;
    if (still()) { renderFinal(current, step); say(SAY[step](SCENARIOS[current])); return; }
    /* the whole conversation is written into the hidden log if the one on show is not whole yet (mid-script) */
    toStage(step, { chat: logDone ? null : fullLog(SCENARIOS[current]), mutate: () => { stage.classList.remove('is-working'); setText(settled); finalize(step); } });
    say(SAY[step](SCENARIOS[current]));
  }

  /* ---------- the visitor's own words: stop the script; no reply is ever faked ---------- */
  function takeOver(how = 'now') {
    if (own) return;
    own = true;
    cancelRun();
    toStage('chat', { chat: l => { logDone = false; stage.classList.remove('is-working');
      li('assistant', `<p class="say">What can we help you with? Tell us what needs doing. We’ll work through the details together.</p>`, { into: l }); } });
    playBtn.hidden = true;
    composer.readOnly = false;
    setText(() => { composer.value = ''; composer.scrollTop = 0; composer.placeholder = 'For example: assemble a dresser and clean the living room'; sendBtn.disabled = true; }, how);
    label('Describe what you need done');
    document.querySelectorAll('[data-chips] .btn-sec').forEach(c => c.setAttribute('aria-pressed', 'false'));
  }
  function fit() { composer.style.height = 'auto'; composer.style.height = Math.min(composer.scrollHeight, 66) + 'px'; }   /* P2: three lines at most (the box's padding is outside the text) */
  /* hands the visitor's words to /get-help, where the real intake asks the real first question */
  function handOff(text) {
    try { sessionStorage.setItem('hx-intake-draft', text); } catch (_) {}
    li('customer', bubble(text), { anim: !still() });
    thinking('Opening HustleXP');
    composer.value = ''; fit(); sendBtn.disabled = true;
    setTimeout(() => window.location.assign('/get-help'), still() ? 0 : 450);
  }
  /* a press into the composer: the visitor's placeholder fades in; a key: it changes at once, under the key */
  composer.addEventListener('pointerdown', () => { if (!own) takeOver('in'); });
  composer.addEventListener('keydown', e => {
    if (own) {
      if (e.key === 'Enter' && !e.shiftKey && !e.isComposing) { e.preventDefault(); form.requestSubmit(); }
      return;
    }
    if (e.key === 'Tab' || e.key === 'Shift' || e.key === 'Escape' || e.metaKey || e.ctrlKey || e.altKey) return;
    if (e.key === 'Enter') { e.preventDefault(); if (run_.active && composer.value) run_.skipping = true; return; }
    takeOver();
  });
  composer.addEventListener('input', () => { if (own) { fit(); sendBtn.disabled = !composer.value.trim(); askInput.value = composer.value; } });
  form.addEventListener('submit', e => {
    e.preventDefault();
    if (!own) { if (run_.active && composer.value) run_.skipping = true; return; }
    const text = composer.value.trim();
    if (text) handOff(text);
  });
  /* the hero input drives the same chat where the chat sits beside it (the two-column hero, 1200 and up); below that,
     typing up there leaves the example alone and Enter goes straight to /get-help with the words kept */
  const beside = window.matchMedia('(min-width: 1200px)');
  askInput.addEventListener('pointerdown', () => { if (!own && beside.matches) takeOver('in'); });
  askInput.addEventListener('keydown', e => {
    if (own || !beside.matches || e.key === 'Tab' || e.key === 'Shift' || e.key === 'Escape' || e.key === 'Enter' || e.metaKey || e.ctrlKey || e.altKey) return;
    takeOver();
  });
  askInput.addEventListener('input', () => { if (!beside.matches && !own) return; if (!own) takeOver(); finishText(); composer.value = askInput.value; fit(); sendBtn.disabled = !askInput.value.trim(); });
  askForm.addEventListener('submit', e => {
    const text = askInput.value.trim();
    if (!text) return; /* an empty pill is the plain "Describe your task" button: /get-help */
    e.preventDefault();
    if (!beside.matches && !own) { try { sessionStorage.setItem('hx-intake-draft', text); } catch (_) {} window.location.assign('/get-help'); return; }
    if (!own) takeOver();
    finishText();
    handOff(text);
  });

  /* ---------- controls ---------- */
  playBtn.addEventListener('click', () => {
    const mode = playBtn.dataset.mode;
    if (mode === 'replay') { if (reduce.matches) renderFinal(current); else play(current); return; }
    userPaused = mode === 'pause';
    setControl(userPaused ? 'play' : 'pause');
    updatePlaying();
  });
  document.querySelectorAll('[data-chips]').forEach(group => {
    group.addEventListener('click', e => {
      const b = e.target.closest('.btn-sec');
      if (!b) return;
      own = false; askInput.value = '';
      label('Message HustleXP (example message, written for you)');
      if (reduce.matches) renderFinal(b.dataset.key); else play(b.dataset.key);
    });
    /* P2 [critic]: the clip a chip will show starts loading as the pointer, focus or a finger reaches the chip */
    const warm = e => { const b = e.target.closest && e.target.closest('.btn-sec'); if (b && window.hxVideo && window.hxVideo.warm) window.hxVideo.warm(b.dataset.key, CLIPS[b.dataset.key]); };
    group.addEventListener('pointerover', warm);
    group.addEventListener('focusin', warm);
    group.addEventListener('touchstart', warm, { passive: true });
  });
  /* the stepper: click, Enter or Space shows a step; Left and Right (Home, End) move along it and show the step */
  stepBtns.forEach((b, i) => {
    b.addEventListener('click', () => show(b.dataset.step));
    b.addEventListener('keydown', e => {
      const k = { ArrowLeft: i - 1, ArrowRight: i + 1, Home: 0, End: stepBtns.length - 1 }[e.key];
      if (k === undefined) return;
      e.preventDefault();
      const t = stepBtns[Math.max(0, Math.min(stepBtns.length - 1, k))];
      t.focus(); show(t.dataset.step);
    });
  });
  /* hovering the card pauses the script (WCAG 2.2.2); so does leaving the view: the clock stops, and it picks up where
     it was on return (a transition already under way finishes, it is under 400 ms) */
  panel.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') { hovering = true; updatePlaying(); } });
  panel.addEventListener('pointerleave', () => { hovering = false; updatePlaying(); });
  new IntersectionObserver(([entry]) => { offscreen = entry.intersectionRatio < 0.35; updatePlaying(); }, { threshold: [0, 0.35, 1] }).observe(stage);
  let rz;
  const reflow = () => { clearTimeout(rz); rz = setTimeout(() => { placeInd(false); scroller.scrollTop = scroller.scrollHeight; }, 120); };
  window.addEventListener('resize', reflow);
  if (document.fonts) document.fonts.ready.then(() => placeInd(false));
  /* "Try the demo": starts the example from Describe, here on the page; scrolls to the stage first if it is off screen */
  document.querySelectorAll('[data-demo]').forEach(b => b.addEventListener('click', () => {
    const r = stage.getBoundingClientRect();
    if (r.top < 60 || r.top > innerHeight * 0.5) stage.scrollIntoView({ behavior: reduce.matches ? 'auto' : 'smooth', block: r.height > innerHeight ? 'start' : 'center' });
    own = false; askInput.value = '';
    label('Message HustleXP (example message, written for you)');
    if (reduce.matches) renderFinal(current); else play(current);
  }));

  window.hxDemo = { play, renderFinal, show, current: () => current, pause: () => { userPaused = true; updatePlaying(); }, resume: () => { userPaused = false; updatePlaying(); },
    time: () => vt, state: () => stage.dataset.state, status: () => null, mode: () => playBtn.dataset.mode };

  /* the script plays on load only where the visitor can watch it (the stage mostly on screen, as in the two-column hero);
     elsewhere the card rests on the chosen quote and Replay plays it: never an empty first state on arrival */
  logDone = true;   /* the markup's log is the default job's whole conversation */
  const rect = stage.getBoundingClientRect();
  const seen = Math.max(0, Math.min(rect.bottom, innerHeight) - Math.max(rect.top, 0)) / Math.max(1, rect.height);
  if (still() || seen < 0.6) renderFinal('gutters');
  else play('gutters', { first: true });
})();


/* ---------- nav (round L, the live Navbar.tsx:300-345): the bar stays clear while the hero headline's top is more than
   8 px below the bar's foot; once the headline passes under it, the bar turns near-black (280 ms, CSS) and the button
   violet. Checked on scroll in one rAF. With the phone menu open the bar is always solid. ---------- */
(() => {
  const nav = document.querySelector('[data-nav]');
  const h1 = document.getElementById('hero-h');
  let raf = 0;
  const check = () => {
    raf = 0;
    const over = h1.getBoundingClientRect().top - nav.getBoundingClientRect().bottom > 8;
    const open = nav.querySelector('[data-menu-btn]').getAttribute('aria-expanded') === 'true';
    const was = nav.classList.contains('is-solid');
    nav.classList.toggle('is-solid', !over || open);
    if (was !== nav.classList.contains('is-solid')) nav.dispatchEvent(new CustomEvent('hx-solid'));
  };
  const onScroll = () => { if (!raf) raf = requestAnimationFrame(check); };
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll);
  nav.addEventListener('hx-menu', onScroll);
  check();
})();

/* ---------- FAQ (round I): independent disclosures that open in place (height and opacity, 240 ms, CSS). The markup
   ships every answer open, so no script still shows them; the script closes all but the first. ---------- */
(() => {
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)');
  document.querySelectorAll('.faq-q').forEach((b, i) => {
    const p = document.getElementById(b.getAttribute('aria-controls'));
    if (i > 0) { b.setAttribute('aria-expanded', 'false'); p.classList.remove('is-open'); p.hidden = true; }
    b.addEventListener('click', () => {
      const open = b.getAttribute('aria-expanded') !== 'true';
      b.setAttribute('aria-expanded', String(open));
      clearTimeout(p._t);
      if (open) { p.hidden = false; void p.offsetHeight; p.classList.add('is-open'); }
      else { p.classList.remove('is-open'); p._t = setTimeout(() => { if (b.getAttribute('aria-expanded') !== 'true') p.hidden = true; }, reduce.matches ? 0 : 260); }
    });
  });
})();

/* ---------- the phone menu (round L: the live open panel). Click, Enter or Space opens; Escape closes and returns focus
   to the toggle; focus leaving the header or a click outside closes. Opacity and a 4 px drop at 200 ms. ---------- */
(() => {
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)');
  const menus = [...document.querySelectorAll('[data-menu]')];
  menus.forEach(m => {
    const btn = m.querySelector('[data-menu-btn]'), panel = m.querySelector('[data-menu-panel]');
    let t;
    const isOpen = () => btn.getAttribute('aria-expanded') === 'true';
    const tell = () => m.dispatchEvent(new CustomEvent('hx-menu'));
    function open() {
      clearTimeout(t);
      if (isOpen()) return;
      panel.hidden = false; btn.setAttribute('aria-expanded', 'true'); btn.setAttribute('aria-label', 'Close menu');
      void panel.offsetHeight; panel.classList.add('is-open'); tell();
    }
    function close(focusBtn) {
      if (!isOpen()) return;
      btn.setAttribute('aria-expanded', 'false'); btn.setAttribute('aria-label', 'Open menu'); panel.classList.remove('is-open');
      clearTimeout(t); t = setTimeout(() => { if (!isOpen()) panel.hidden = true; }, reduce.matches ? 0 : 200);
      if (focusBtn) btn.focus();
      tell();
    }
    m._close = close;
    btn.addEventListener('click', e => { e.preventDefault(); isOpen() ? close() : open(); });
    btn.addEventListener('keydown', e => { if (e.key === 'ArrowDown') { e.preventDefault(); open(); const a = panel.querySelector('a'); if (a) a.focus(); } });
    m.addEventListener('keydown', e => { if (e.key === 'Escape' && isOpen()) { e.preventDefault(); close(true); } });
    m.addEventListener('focusout', e => { if (e.relatedTarget && !m.contains(e.relatedTarget)) close(); });
    panel.addEventListener('click', e => { if (e.target.closest('a')) close(); });
    window.matchMedia('(min-width: 960px)').addEventListener('change', e => { if (e.matches) close(); });
  });
  document.addEventListener('pointerdown', e => menus.forEach(m => { if (!m.contains(e.target)) m._close(); }));
})();

/* ---------- the hero input's focus list (round I): the deck's three example requests drop in under the input
   (a combobox list: arrows move, Enter picks, Escape closes). Picking one fills the input (and, beside the chat, the
   chat's composer); it never submits. ---------- */
(() => {
  const input = document.querySelector('[data-ask-input]'), list = document.querySelector('[data-ask-ex]');
  if (!input || !list) return;
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)');
  const opts = [...list.children];
  let active = -1, t;
  const isOpen = () => input.getAttribute('aria-expanded') === 'true';
  function setActive(i) {
    active = i;
    opts.forEach((o, j) => o.setAttribute('aria-selected', String(j === i)));
    if (i >= 0) input.setAttribute('aria-activedescendant', opts[i].id); else input.removeAttribute('aria-activedescendant');
  }
  function open() { clearTimeout(t); if (isOpen()) return; list.hidden = false; input.setAttribute('aria-expanded', 'true'); void list.offsetHeight; list.classList.add('is-open'); }
  function close() {
    setActive(-1);
    if (!isOpen()) return;
    input.setAttribute('aria-expanded', 'false'); list.classList.remove('is-open');
    clearTimeout(t); t = setTimeout(() => { if (!isOpen()) list.hidden = true; }, reduce.matches ? 0 : 200);
  }
  function choose(i) { input.value = opts[i].textContent; close(); input.dispatchEvent(new Event('input', { bubbles: true })); input.focus(); }
  input.addEventListener('focus', () => { if (!input.value) open(); });
  input.addEventListener('input', () => { if (input.value) close(); else open(); });
  input.addEventListener('blur', () => close());
  input.addEventListener('keydown', e => {
    if (!isOpen()) { if (e.key === 'ArrowDown' && !input.value) { e.preventDefault(); open(); setActive(0); } return; }
    if (e.key === 'ArrowDown') { e.preventDefault(); setActive((active + 1) % opts.length); }
    else if (e.key === 'ArrowUp') { e.preventDefault(); setActive(active <= 0 ? opts.length - 1 : active - 1); }
    else if (e.key === 'Enter' && active >= 0) { e.preventDefault(); choose(active); }
    else if (e.key === 'Escape') { e.preventDefault(); close(); }
  });
  list.addEventListener('pointerdown', e => e.preventDefault());   /* keep focus in the input */
  list.addEventListener('click', e => { const o = e.target.closest('[role="option"]'); if (o) choose(opts.indexOf(o)); });
})();

/* ---------- Nextdoor: "Recommended on Nextdoor" and "29 recommendations on Nextdoor" are plain text until the business
   page URL is known; set here, each becomes a link (never a dead link). Round O (O2, the founder sent the URL): it opens
   the business page in a new tab, and its name says so to screen readers. Round N's own lines (the preview's Before)
   carry no data-nd-link, so Before stays round N exactly. ---------- */
(() => {
  const NEXTDOOR_URL = 'https://nextdoor.com/page/hustlexp-redmond-wa/';
  if (!NEXTDOOR_URL) return;
  document.querySelectorAll('[data-nd-link]').forEach(s => {
    const a = document.createElement('a');
    a.href = NEXTDOOR_URL; a.target = '_blank'; a.rel = 'noopener';
    a.className = (s.className + ' nd-link').trim();
    while (s.firstChild) a.appendChild(s.firstChild);   /* O2: keeps the Merged row's figure and line */
    const sr = document.createElement('span'); sr.className = 'sr-only'; sr.textContent = ' (opens Nextdoor in a new tab)';
    a.appendChild(sr);
    s.replaceWith(a);
  });
})();

/* ---------- the closing input: the same hand-off as the hero, to /get-help with the words kept ---------- */
(() => {
  document.querySelectorAll('[data-ask-simple]').forEach(f => f.addEventListener('submit', e => {
    const input = f.querySelector('input');
    const text = input.value.trim();
    if (!text) return;
    e.preventDefault();
    try { sessionStorage.setItem('hx-intake-draft', text); } catch (_) {}
    window.location.assign('/get-help');
  }));
})();

/* ---------- round J: the phone carousels take keyboard focus only while they scroll sideways (N2: the montage's swipe
   row too, named by its section's heading while it is a scroller) ---------- */
(() => {
  const els = [...document.querySelectorAll('.nd-feed, [data-beat]')];
  const set = () => els.forEach(el => {
    if (el.scrollWidth > el.clientWidth + 1) { el.tabIndex = 0; if (el.matches('[data-beat]')) el.setAttribute('aria-labelledby', 'ppl-h'); }
    else { el.removeAttribute('tabindex'); if (el.matches('[data-beat]')) el.removeAttribute('aria-labelledby'); }
  });
  set(); let t; window.addEventListener('resize', () => { clearTimeout(t); t = setTimeout(set, 120); });
})();

/* ---------- Motion (round L, founder: "medium, Uber/DoorDash"). The vendored motion.dev library (14.14.0, inlined above,
   05-References/Motion-Library.md). Springs: large and layout moves at bounce 0; small UI (chips, buttons, the nav
   button) may overshoot up to 0.15, which the founder asked for ("springy") and which overrides the Motion note's
   no-overshoot line for small UI only. Reduced motion, ?poster and ?final skip all of it: everything shows its final
   state. Only opacity and transform move. FAQ and footer stay still (locked). ---------- */
(() => {
  const M = window.Motion;
  if (!M || window.matchMedia('(prefers-reduced-motion: reduce)').matches || /[?&](final|poster)\b/.test(location.search)) return;
  const { animate, inView, stagger, scroll } = M;
  const UI = { type: 'spring', bounce: 0.15, visualDuration: 0.24 };     // small UI
  const LAYOUT = { type: 'spring', bounce: 0, visualDuration: 0.46 };    // sections, cards, the montage
  const fine = window.matchMedia('(hover: hover) and (pointer: fine)');

  /* 1. press and hover: buttons, chips and the service tiles answer the pointer with a spring */
  const PRESS = ':is(main, .nav) .btn-primary, main > :not(.faq) .btn-sec, .nav-cta > span, .m-nav-cta, .send, .m-menu-btn';
  /* round M (brief M item 4): the FAQ's "Contact support" and the footer's "Describe your task" take the page's button
     styles, so they answer the pointer the same way (only while round M is on: the switch's Before is round L) */
  const PRESS_M = '.round-m :is(.faq .btn-sec, .site-foot .btn-primary)';
  const target = e => { const t = e.target.closest('a, button'); if (!t) return null;
    if (t.matches('.nav-cta')) return t.firstElementChild;
    return t.matches(PRESS) || t.matches(PRESS_M) ? t : (t.matches('.svc') ? t : null); };
  document.addEventListener('pointerdown', e => {
    const el = target(e); if (!el) return;
    animate(el, { scale: el.matches('.svc') ? 0.985 : 0.96 }, UI);
    const up = () => { animate(el, { scale: 1 }, UI); window.removeEventListener('pointerup', up); window.removeEventListener('pointercancel', up); };
    window.addEventListener('pointerup', up); window.addEventListener('pointercancel', up);
  });
  document.addEventListener('pointerover', e => {
    if (!fine.matches || e.pointerType !== 'mouse') return;
    const el = target(e); if (!el || el.contains(e.relatedTarget)) return;
    const lift = el.matches('.svc') ? -3 : -1;
    animate(el, { y: lift }, UI);
    if (el.matches('.svc')) { const img = el.querySelector('img'); if (img) animate(img, { scale: 1.03 }, LAYOUT); }
    const out = ev => { if (el.contains(ev.relatedTarget)) return; el.removeEventListener('pointerout', out);
      animate(el, { y: 0 }, UI); if (el.matches('.svc')) { const img = el.querySelector('img'); if (img) animate(img, { scale: 1 }, LAYOUT); } };
    el.addEventListener('pointerout', out);
  });

  /* 2. the nav button: a small spring as it turns violet */
  const nav = document.querySelector('[data-nav]'), cta = document.querySelector('[data-nav-cta] > span');
  if (nav && cta) nav.addEventListener('hx-solid', () => { if (nav.classList.contains('is-solid')) animate(cta, { scale: [0.94, 1] }, UI); });

/*before*/
  /* round O's demo-card motion (the preview's Before only; round P's card runs its own, in its controller above) */
  if (!document.documentElement.classList.contains('round-p')) {
  /* 3. the demo card: when the quote arrives its rows land one after another (bounce 0, they are layout); the chosen
     check pops (small UI) */
  const stage = document.getElementById('demo');
  const roundO = () => document.documentElement.classList.contains('round-o');
  if (stage) new MutationObserver(ms => ms.forEach(m => {
    if (m.attributeName === 'data-state' && stage.dataset.state === 'quote' && !stage.classList.contains('rev-in') && !roundO()) {   /* O2: round N only; round O's quote comes in with the stage swap below */
      const rows = [...stage.querySelectorAll('.qb-in > *')];
      animate(rows, { opacity: [0, 1], y: [12, 0] }, { ...LAYOUT, delay: stagger(0.06, { startDelay: 0.44 }) });
    }
  })).observe(stage, { attributes: true, attributeFilter: ['data-state'] });
  const qb = document.querySelector('[data-qb]'), dn = document.querySelector('[data-dn]');
  [qb, dn].forEach(root => root && new MutationObserver(ms => ms.forEach(m => {
    const b = m.target; if (m.attributeName === 'class' && b.classList && b.classList.contains('is-chosen') && !b._popped) {
      b._popped = true; const c = b.querySelector('.q-sel .check'); if (c) animate(c, { scale: [0.5, 1] }, UI);
    }
  })).observe(root, { attributes: true, subtree: true, attributeFilter: ['class'] }));
  /* O2 (critic: "every step leaves the card blank for about 300 ms ... the business row fades out and back in"): round O's
     stages swap as one overlap. The stage leaving fades out (settling 6 px up) while the one arriving rises 10 px and
     fades in, both from the same frame, springs at bounce 0 (out 0.2, in 0.3: gone by ~190 ms, in by ~270 ms, no wait). The
     request row and the business row belong to no stage, so they stay put between Quote, Scheduled and Done (coming from
     Describe they arrive with the stage); only the business row's second line changes for Done. Every stage overlaps in
     the card's body (CSS), and CSS holds each one's resting state: under reduced motion (no Motion) the swap is instant.
     These only animate between resting states, then hand back to the CSS. */
  if (stage) {
    const P = stage.querySelector('.panel'), q = sel => P.querySelector(sel);
    const LAYER = { chat: [q('.scroll'), q('.compose')], quote: [q('.qbody')], sched: [q('.st-sched')], done: [q('.st-done')] };
    const SHARED = [q('.pin'), q('.st-biz')].filter(Boolean), TAGS = q('.st-biz .q-tags'), PROOF = q('.st-biz .sb-done');
    /* Motion's spring (bounce 0) as the native animation's timing, so nothing is left inline: when a swap ends, every
       element is back on its CSS resting state (the preview's Before, round N, never sees a trace of it) */
    const timing = vd => { const m = /^(\d+)ms (linear\(.*\))$/.exec(String(M.spring({ keyframes: [0, 1], bounce: 0, visualDuration: vd })));
      return m && CSS.supports('animation-timing-function', m[2]) ? { duration: +m[1], easing: m[2] } : { duration: vd * 1500, easing: 'cubic-bezier(0.2, 0, 0, 1)' }; };
    const IN = timing(0.3), OUT = timing(0.2), ID = 'o2-swap';
    /* one element from where it is (mid-swap, its live value) to its resting value; dy: arriving from it, leaving to it */
    const go = (el, show, dy) => {
      if (!el) return;
      const run = el.getAnimations().filter(a => a.id === ID);
      let from = show ? 0 : 1, fromT = show && dy ? `translateY(${dy}px)` : 'none';
      if (run.length) { const cs = getComputedStyle(el); from = +cs.opacity; fromT = cs.transform; run.forEach(a => a.cancel()); }
      const a = el.animate([{ opacity: from, transform: fromT }, { opacity: show ? 1 : 0, transform: !show && dy ? `translateY(${dy}px)` : 'none' }], { ...(show ? IN : OUT), fill: 'none' });
      a.id = ID;
    };
    let was = stage.dataset.state;
    new MutationObserver(() => {
      const now = stage.dataset.state; if (now === was) return;
      const from = was; was = now;
      if (!roundO() || !LAYER[from] || !LAYER[now]) return;
      LAYER[from].forEach(el => go(el, false, -6));
      LAYER[now].forEach(el => go(el, true, 10));
      if (from === 'chat' || now === 'chat') SHARED.forEach(el => go(el, now !== 'chat', 0));
      else if ((from === 'done') !== (now === 'done')) { go(PROOF, now === 'done', 0); go(TAGS, now !== 'done', 0); }
    }).observe(stage, { attributes: true, attributeFilter: ['data-state'] });
    /* the preview's switch: Before drops any swap still running */
    new MutationObserver(() => { if (!roundO()) P.querySelectorAll('*').forEach(el => el.getAnimations().forEach(a => { if (a.id === ID) a.cancel(); })); })
      .observe(document.documentElement, { attributes: true, attributeFilter: ['class'] });
  }

  /* round O: "Appointment set" pops as it lands (small UI), the proof photo settles in (layout) */
  if (stage) new MutationObserver(ms => ms.forEach(m => {
    if (m.attributeName !== 'class') return;
    const was = m.oldValue || '';
    if (stage.classList.contains('sc-set') && !/\bsc-set\b/.test(was) && stage.dataset.live !== undefined && stage.dataset.state === 'sched') {
      const c = stage.querySelector('.ev-set .check'); if (c) animate(c, { scale: [0.5, 1] }, UI);
    }
  })).observe(stage, { attributes: true, attributeOldValue: true, attributeFilter: ['class'] });
  }
/*/before*/
  /* 4. in-view reveals: each section's content rises 16 px into place, staggered 60 ms, once. Only what starts below
     the fold is held back, so nothing on the first screen ever blinks. */
  const GROUPS = [
    ['.trust', '.trust-in'],
    ['.trust', '.promises li'],
    ['.trust', '.tr-nd > *'],
    ['.services', '.services .sec-h, .svc-grid > li'],
    ['.people', '.people .sec-h, .ppl-frame, .ppl-beat li'],
    ['.biz', '.biz-copy > *, .biz-steps li, .req'],
  ];
  GROUPS.forEach(([root, sel]) => {
    const r = document.querySelector(root); if (!r) return;
    const els = [...document.querySelectorAll(sel)].filter(el => el.getBoundingClientRect().top > innerHeight * 0.92);
    if (!els.length) return;
    animate(els, { opacity: 0, y: 16 }, { duration: 0 });
    inView(r, () => { animate(els, { opacity: 1, y: 0 }, { ...LAYOUT, delay: stagger(0.06) }); }, { amount: 0.12 });
  });

  /* 5. the montage drifts a few percent against its frame as the band scrolls through the view (linked to scroll) */
  const well = document.querySelector('[data-ppl]'), vid = well && well.querySelector('.vid');
  if (well && vid) scroll(animate(vid, { y: ['-3.2%', '3.2%'] }, { ease: 'linear' }), { target: well, offset: ['start end', 'end start'] });
})();

/*compare*/
/* ---------- round P preview (brief P): the Before/After switch. Every round P rule hangs on the round-p class on <html>,
   and the demo runs one controller or the other, so "Before" (round O exactly) is the class off plus a reload: each view
   runs its own code from a clean start (the same scroll place; the URL keeps ?compare=before so a view can be shared).
   In tab order after the footer. build.py --no-compare cuts this block out. ---------- */
(() => {
  const box = document.querySelector('[data-cmp]'); if (!box) return;
  const root = document.documentElement;
  /* ?poster (baselines, judge captures) leaves the switch out of the page */
  if (/[?&]poster\b/.test(location.search)) { box.remove(); return; }
  const after = box.querySelector('[data-cmp-after]'), before = box.querySelector('[data-cmp-before]');
  const more = box.querySelector('[data-cmp-more]'), pop = box.querySelector('[data-cmp-pop]'), main = box.querySelector('.cmp-main');
  const isOn = () => root.classList.contains('round-p');
  const open = () => { box.classList.add('is-open'); more.setAttribute('aria-expanded', 'true'); };
  const close = () => { box.classList.remove('is-open'); more.setAttribute('aria-expanded', 'false'); };
  after.setAttribute('aria-pressed', String(isOn())); before.setAttribute('aria-pressed', String(!isOn()));
  const go = on => {
    if (on === isOn()) return;
    try { const u = new URL(location.href); if (on) u.searchParams.delete('compare'); else u.searchParams.set('compare', 'before'); history.replaceState(history.state, '', u); } catch (_) {}
    location.reload();
  };
  after.addEventListener('click', () => go(true));
  before.addEventListener('click', () => go(false));
  more.addEventListener('click', () => { if (box.classList.contains('is-open')) close(); else open(); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && box.classList.contains('is-open')) { close(); more.focus(); } });
  document.addEventListener('pointerdown', e => { if (!box.contains(e.target)) close(); });
  /* its place: centred in the nav row's empty middle, at least 16 px from the nav's own items; narrower, the "Round P"
     name goes to screen readers (is-bare); where even that leaves under 8 px a side (960-1000 px, beside the desktop
     links), one "Round P" button opens After / Before (is-tiny) */
  const shown = e => e && e.getClientRects().length > 0;
  const place = () => {
    const links = document.querySelector('.nav-links'), brand = document.querySelector('.nav .brand');
    const right = [document.querySelector('.nav-right'), document.querySelector('.m-menu-btn')].find(shown);
    const row = document.querySelector('.nav-in'); if (!row || !brand) return;
    const l = (shown(links) ? links : brand).getBoundingClientRect().right, r = right ? right.getBoundingClientRect().left : innerWidth;
    if (main.parentElement !== box) box.insertBefore(main, more);
    box.classList.remove('is-bare', 'is-tiny');
    if (box.offsetWidth + 32 > r - l) box.classList.add('is-bare');
    if (box.offsetWidth + 16 > r - l) { box.classList.add('is-tiny'); pop.prepend(main); }
    if (!box.classList.contains('is-tiny')) close();
    const h = row.getBoundingClientRect();
    box.style.left = Math.round((l + r - box.offsetWidth) / 2) + 'px';
    box.style.top = Math.round(Math.max(0, h.top) + (h.height - box.offsetHeight) / 2) + 'px';
  };
  place(); if (document.fonts) document.fonts.ready.then(place);
  let t; window.addEventListener('resize', () => { clearTimeout(t); t = setTimeout(place, 60); });
})();
/*/compare*/
