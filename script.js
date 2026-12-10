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
      return 'Merhaba! ' + name + ' ' + kind + 'ü ' + (c ? c.value + ' renk, ' : '') + (s ? s.size + ' beden ' : '') + 'olarak sipariş etmek istiyorum.';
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
