(function () {
  var cfg = window.VARN || {};
  var product = document.querySelector('[data-product]');
  var name = product ? product.getAttribute('data-product') : '';

  var kind = product ? product.getAttribute('data-kind') : '';
  function selected() {
    var r = document.querySelector('input[name="size"]:checked');
    return r ? { size: r.value, price: r.getAttribute('data-price') } : null;
  }
  function message() {
    var s = selected();
    if (kind) {
      var c = document.querySelector('input[name="color"]:checked');
      return 'Merhaba! ' + name + ' ' + kind + ' ' + (c ? c.value + ' renk, ' : '') + (s ? s.size + ' beden ' : '') + 'olarak sipariş etmek istiyorum.' + (product.getAttribute('data-price') ? ' (' + product.getAttribute('data-price') + ')' : '');
    }
    return s ? 'Merhaba! ' + name + ' posterini ' + s.size + ' (' + s.price + ') olarak sipariş etmek istiyorum.' : 'Merhaba!';
  }

  // Size selection updates the price
  document.querySelectorAll('input[name="size"]').forEach(function (r) {
    r.addEventListener('change', function () {
      var p = document.getElementById('price');
      if (p && r.getAttribute('data-price')) p.textContent = r.getAttribute('data-price');
      updateWa();
    });
  });

  // WhatsApp button: shown only when a number is set in build.py
  var wa = document.querySelector('[data-wa]');
  function updateWa() {
    if (!wa || !cfg.whatsapp) return;
    wa.href = 'https://wa.me/' + cfg.whatsapp + '?text=' + encodeURIComponent(message());
  }
  if (wa && cfg.whatsapp) {
    wa.target = '_blank';
    wa.rel = 'noopener';
    wa.hidden = false;
    updateWa();
  }

  // Instagram order: copy the order message, then open the DM
  var order = document.querySelector('[data-order]');
  if (order) {
    order.addEventListener('click', function () {
      var msg = message();
      var out = document.getElementById('copied');
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(msg).then(function () {
          if (out) out.textContent = 'Sipariş mesajın kopyalandı — DM’e yapıştırman yeterli.';
        }, function () {});
      }
    });
  }

  // Colour choice shows that colour's photo and goes into the order message
  document.querySelectorAll('input[name="color"]').forEach(function (r) {
    r.addEventListener('change', function () {
      var st = document.getElementById('stage');
      if (st && r.getAttribute('data-img')) {
        st.src = r.getAttribute('data-img');
        st.alt = r.getAttribute('data-alt');
        document.querySelectorAll('.thumbs button').forEach(function (x) {
          x.setAttribute('aria-pressed', x.getAttribute('data-src') === r.getAttribute('data-img') ? 'true' : 'false');
        });
      }
      updateWa();
    });
  });

  // Product gallery: poster / on-the-wall toggle
  var stage = document.getElementById('stage');
  var buttons = document.querySelectorAll('.thumbs button');
  buttons.forEach(function (b) {
    b.addEventListener('click', function () {
      stage.src = b.getAttribute('data-src');
      stage.alt = b.getAttribute('data-alt');
      buttons.forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
    });
  });
})();

// Home hero: rotating posters with crossfade
(function () {
  var slides = [].slice.call(document.querySelectorAll('.hero-slide'));
  if (slides.length < 2) return;
  var dots = [].slice.call(document.querySelectorAll('.hero-dot'));
  var label = document.getElementById('hero-label');
  var MS = 7000, i = 0, timer = null;
  document.documentElement.style.setProperty('--slide-ms', MS + 'ms');

  function show(n) {
    var prev = slides[i];
    i = (n + slides.length) % slides.length;
    var next = slides[i];
    if (prev !== next) {
      prev.classList.remove('active');
      prev.classList.add('leaving');
      setTimeout(function () { prev.classList.remove('leaving'); }, 1900);
      // restart the slow zoom on the incoming image
      next.classList.remove('active'); void next.offsetWidth; next.classList.add('active');
    }
    dots.forEach(function (d, k) {
      d.classList.remove('active', 'done');
      if (k < i) d.classList.add('done');
    });
    var dot = dots[i]; void dot.offsetWidth; dot.classList.add('active');
    if (label) {
      label.classList.add('fade');
      setTimeout(function () {
        label.textContent = next.getAttribute('data-no') + ' / 06 — ' + next.getAttribute('data-name');
        label.href = next.getAttribute('data-href');
        label.classList.remove('fade');
      }, 400);
    }
  }
  function start() { stop(); timer = setInterval(function () { show(i + 1); }, MS); }
  function stop() { if (timer) clearInterval(timer); timer = null; }

  dots.forEach(function (d, k) { d.addEventListener('click', function () { show(k); start(); }); });
  document.addEventListener('visibilitychange', function () { document.hidden ? stop() : start(); });
  // preload the rest after the first image is ready
  slides.slice(1).forEach(function (s) { if (s.decode) s.decode().catch(function () {}); });
  show(0);
  start();
})();

// Image zoom: fullscreen viewer with wheel / pinch / double-click zoom and drag to pan
(function () {
  var stageImg = document.getElementById('stage');
  if (!stageImg) return;
  var opener = document.querySelector('[data-zoom]');
  var lastFocus = null;

  function list() {
    var thumbs = [].slice.call(document.querySelectorAll('.thumbs button'));
    if (!thumbs.length) return [{ src: stageImg.getAttribute('src'), alt: stageImg.alt }];
    return thumbs.map(function (b) { return { src: b.getAttribute('data-src'), alt: b.getAttribute('data-alt') }; });
  }
  function startIndex(items) {
    var cur = stageImg.getAttribute('src');
    for (var k = 0; k < items.length; k++) if (items[k].src === cur) return k;
    return 0;
  }

  var lb = document.createElement('div');
  lb.className = 'lb';
  lb.hidden = true;
  lb.setAttribute('role', 'dialog');
  lb.setAttribute('aria-modal', 'true');
  lb.setAttribute('aria-label', 'Görsel görüntüleyici');
  lb.innerHTML =
    '<div class="lb-top"><span class="lb-count"></span><span class="lb-hint">ÇİFT TIKLA · TEKERLEK · İKİ PARMAK İLE YAKINLAŞTIR</span>' +
    '<button type="button" class="lb-close" aria-label="Kapat">✕</button></div>' +
    '<div class="lb-stage"><img class="lb-img" alt="" draggable="false">' +
    '<button type="button" class="lb-nav lb-prev" aria-label="Önceki görsel">←</button>' +
    '<button type="button" class="lb-nav lb-next" aria-label="Sonraki görsel">→</button></div>' +
    '<div class="lb-bottom"><span></span><div class="lb-tools">' +
    '<button type="button" class="lb-out" aria-label="Uzaklaştır">−</button><span class="lb-level" aria-live="polite">100%</span>' +
    '<button type="button" class="lb-in" aria-label="Yakınlaştır">+</button>' +
    '<button type="button" class="lb-reset" aria-label="Sığdır">SIĞDIR</button></div><span></span></div>';
  document.body.appendChild(lb);

  var area = lb.querySelector('.lb-stage'), img = lb.querySelector('.lb-img');
  var count = lb.querySelector('.lb-count'), level = lb.querySelector('.lb-level');
  var prevB = lb.querySelector('.lb-prev'), nextB = lb.querySelector('.lb-next');
  var items = [], idx = 0, s = 1, tx = 0, ty = 0, MAX = 4;

  function clamp() {
    var mx = Math.max(0, (img.offsetWidth * s - area.clientWidth) / 2);
    var my = Math.max(0, (img.offsetHeight * s - area.clientHeight) / 2);
    tx = Math.min(mx, Math.max(-mx, tx));
    ty = Math.min(my, Math.max(-my, ty));
  }
  function apply(anim) {
    clamp();
    area.classList.toggle('anim', !!anim);
    img.style.transform = 'translate(-50%,-50%) translate(' + tx + 'px,' + ty + 'px) scale(' + s + ')';
    area.classList.toggle('zoomed', s > 1.01);
    level.textContent = Math.round(s * 100) + '%';
  }
  // zoom to scale n, keeping the point (px,py) (relative to the area centre) fixed
  function zoomTo(n, px, py, anim) {
    n = Math.min(MAX, Math.max(1, n));
    px = px || 0; py = py || 0;
    tx = px - (px - tx) * (n / s);
    ty = py - (py - ty) * (n / s);
    s = n;
    if (s === 1) { tx = 0; ty = 0; }
    apply(anim);
  }
  function rel(e) {
    var r = area.getBoundingClientRect();
    return { x: e.clientX - r.left - r.width / 2, y: e.clientY - r.top - r.height / 2 };
  }
  function show(i) {
    idx = (i + items.length) % items.length;
    s = 1; tx = 0; ty = 0;
    img.src = items[idx].src;
    img.alt = items[idx].alt || '';
    count.textContent = (idx + 1) + ' / ' + items.length;
    var multi = items.length > 1;
    prevB.hidden = nextB.hidden = !multi;
    apply(false);
  }
  function open() {
    items = list();
    lastFocus = document.activeElement;
    lb.hidden = false;
    document.documentElement.style.overflow = 'hidden';
    show(startIndex(items));
    lb.querySelector('.lb-close').focus();
  }
  function close() {
    lb.hidden = true;
    document.documentElement.style.overflow = '';
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }

  stageImg.addEventListener('click', open);
  if (opener) opener.addEventListener('click', open);
  lb.querySelector('.lb-close').addEventListener('click', close);
  prevB.addEventListener('click', function () { show(idx - 1); });
  nextB.addEventListener('click', function () { show(idx + 1); });
  lb.querySelector('.lb-in').addEventListener('click', function () { zoomTo(s * 1.5, 0, 0, true); });
  lb.querySelector('.lb-out').addEventListener('click', function () { zoomTo(s / 1.5, 0, 0, true); });
  lb.querySelector('.lb-reset').addEventListener('click', function () { zoomTo(1, 0, 0, true); });
  img.addEventListener('load', function () { apply(false); });
  window.addEventListener('resize', function () { if (!lb.hidden) apply(false); });

  document.addEventListener('keydown', function (e) {
    if (lb.hidden) return;
    if (e.key === 'Escape') close();
    else if (e.key === 'ArrowRight' && items.length > 1) show(idx + 1);
    else if (e.key === 'ArrowLeft' && items.length > 1) show(idx - 1);
    else if (e.key === '+' || e.key === '=') zoomTo(s * 1.5, 0, 0, true);
    else if (e.key === '-') zoomTo(s / 1.5, 0, 0, true);
    else if (e.key === 'Tab') { // keep focus inside the viewer
      var f = [].slice.call(lb.querySelectorAll('button')).filter(function (b) { return !b.hidden; });
      var first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { last.focus(); e.preventDefault(); }
      else if (!e.shiftKey && document.activeElement === last) { first.focus(); e.preventDefault(); }
    }
  });

  area.addEventListener('wheel', function (e) {
    e.preventDefault();
    var p = rel(e);
    zoomTo(s * Math.exp(-e.deltaY * 0.0022), p.x, p.y, false);
  }, { passive: false });

  area.addEventListener('dblclick', function (e) {
    if (e.target.closest('button')) return;
    var p = rel(e);
    zoomTo(s > 1.01 ? 1 : 2.5, p.x, p.y, true);
  });

  // pointers: one = pan (or swipe between images at 100%), two = pinch
  var pts = new Map(), startDist = 0, startS = 1, last = null, moved = 0, lastTap = 0;
  area.addEventListener('pointerdown', function (e) {
    if (e.target.closest('button')) return;
    area.setPointerCapture(e.pointerId);
    pts.set(e.pointerId, { x: e.clientX, y: e.clientY });
    moved = 0;
    if (pts.size === 2) {
      var a = [].slice.call(pts.values());
      startDist = Math.hypot(a[0].x - a[1].x, a[0].y - a[1].y);
      startS = s;
    } else {
      last = { x: e.clientX, y: e.clientY, sx: e.clientX };
      area.classList.add('dragging');
    }
  });
  area.addEventListener('pointermove', function (e) {
    if (!pts.has(e.pointerId)) return;
    pts.set(e.pointerId, { x: e.clientX, y: e.clientY });
    if (pts.size === 2) {
      var a = [].slice.call(pts.values());
      var d = Math.hypot(a[0].x - a[1].x, a[0].y - a[1].y);
      var mid = rel({ clientX: (a[0].x + a[1].x) / 2, clientY: (a[0].y + a[1].y) / 2 });
      if (startDist) zoomTo(startS * d / startDist, mid.x, mid.y, false);
      moved = 99;
    } else if (last) {
      var dx = e.clientX - last.x, dy = e.clientY - last.y;
      moved += Math.abs(dx) + Math.abs(dy);
      if (s > 1.01) { tx += dx; ty += dy; apply(false); }
      last.x = e.clientX; last.y = e.clientY;
    }
  });
  function up(e) {
    if (!pts.has(e.pointerId)) return;
    pts.delete(e.pointerId);
    if (pts.size < 2) startDist = 0;
    if (pts.size === 0) {
      area.classList.remove('dragging');
      // swipe left/right to change image when not zoomed
      if (last && s <= 1.01 && items.length > 1) {
        var sw = e.clientX - last.sx;
        if (Math.abs(sw) > 60) { show(idx + (sw < 0 ? 1 : -1)); last = null; return; }
      }
      // double-tap on touch screens
      if (e.pointerType === 'touch' && moved < 10) {
        var now = Date.now();
        if (now - lastTap < 300) { var p = rel(e); zoomTo(s > 1.01 ? 1 : 2.5, p.x, p.y, true); lastTap = 0; }
        else lastTap = now;
      }
      last = null;
    }
  }
  area.addEventListener('pointerup', up);
  area.addEventListener('pointercancel', up);
})();

// Home: full-bleed hero slider + transparent header that turns solid on scroll
(function () {
  var hs = document.querySelector('.hs');
  if (!hs) return;
  var header = document.querySelector('.header'), bar = document.querySelector('.bar');
  function measure() {
    document.documentElement.style.setProperty('--hh', header.offsetHeight + 'px');
    if (bar) document.documentElement.style.setProperty('--bar', bar.offsetHeight + 'px');
  }
  function onScroll() {
    header.classList.toggle('solid', window.scrollY > 40);
  }
  measure(); onScroll();
  window.addEventListener('resize', function () { measure(); onScroll(); });
  window.addEventListener('scroll', onScroll, { passive: true });

  var slides = [].slice.call(hs.querySelectorAll('.hs-slide'));
  var dots = [].slice.call(hs.querySelectorAll('.hero-dot'));
  var count = document.getElementById('hs-count');
  if (slides.length < 2) return;
  var MS = 6500, i = 0, timer = null, n = slides.length;
  document.documentElement.style.setProperty('--slide-ms', MS + 'ms');
  function pad(x) { return (x < 10 ? '0' : '') + x; }
  function show(k) {
    var prev = slides[i];
    i = (k + n) % n;
    var next = slides[i];
    if (prev !== next) {
      prev.classList.remove('active');
      prev.setAttribute('aria-hidden', 'true');
      prev.querySelectorAll('a').forEach(function (a) { a.tabIndex = -1; });
      next.classList.remove('active'); void next.offsetWidth; next.classList.add('active');
    }
    next.removeAttribute('aria-hidden');
    next.querySelectorAll('a').forEach(function (a) { a.removeAttribute('tabindex'); });
    dots.forEach(function (d, j) { d.classList.remove('active', 'done'); if (j < i) d.classList.add('done'); });
    var dot = dots[i]; void dot.offsetWidth; dot.classList.add('active');
    if (count) count.textContent = pad(i + 1) + ' / ' + pad(n);
  }
  function start() { stop(); timer = setInterval(function () { show(i + 1); }, MS); }
  function stop() { if (timer) clearInterval(timer); timer = null; }
  dots.forEach(function (d, j) { d.addEventListener('click', function () { show(j); start(); }); });
  document.addEventListener('visibilitychange', function () { document.hidden ? stop() : start(); });
  // swipe on touch screens
  var sx = null;
  hs.addEventListener('touchstart', function (e) { sx = e.touches[0].clientX; }, { passive: true });
  hs.addEventListener('touchend', function (e) {
    if (sx === null) return;
    var dx = e.changedTouches[0].clientX - sx; sx = null;
    if (Math.abs(dx) > 50) { show(i + (dx < 0 ? 1 : -1)); start(); }
  });
  show(0); start();
})();

// Home: product rail arrows
(function () {
  var rail = document.querySelector('.rail');
  if (!rail) return;
  var prev = document.querySelector('.rail-prev'), next = document.querySelector('.rail-next');
  function step() { var c = rail.querySelector('.r-card'); return c ? (c.offsetWidth + 22) * Math.max(1, Math.floor(rail.clientWidth / (c.offsetWidth + 22))) : rail.clientWidth; }
  function upd() {
    prev.disabled = rail.scrollLeft <= 4;
    next.disabled = rail.scrollLeft + rail.clientWidth >= rail.scrollWidth - 4;
  }
  prev.addEventListener('click', function () { rail.scrollBy({ left: -step(), behavior: 'smooth' }); });
  next.addEventListener('click', function () { rail.scrollBy({ left: step(), behavior: 'smooth' }); });
  rail.addEventListener('scroll', upd, { passive: true });
  window.addEventListener('resize', upd);
  upd();
})();

// Home: collection panels rotate their photos (left and right offset)
(function () {
  [].slice.call(document.querySelectorAll('.sp')).forEach(function (panel, n) {
    var slides = [].slice.call(panel.querySelectorAll('.sp-slide'));
    if (slides.length < 2) return;
    var i = 0;
    function next() {
      slides[i].classList.remove('active');
      i = (i + 1) % slides.length;
      slides[i].classList.add('active');
    }
    setTimeout(function () { setInterval(function () { if (!document.hidden) next(); }, 4800); }, n * 2400);
  });
})();
