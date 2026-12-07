(function () {
  var cfg = window.VARN || {};
  var product = document.querySelector('[data-product]');
  var name = product ? product.getAttribute('data-product') : '';

  function selected() {
    var r = document.querySelector('input[name="size"]:checked');
    return r ? { size: r.value, price: r.getAttribute('data-price') } : null;
  }
  function message() {
    var s = selected();
    return s ? 'Merhaba! ' + name + ' posterini ' + s.size + ' (' + s.price + ') olarak sipariş etmek istiyorum.' : 'Merhaba!';
  }

  // Size selection updates the price
  document.querySelectorAll('input[name="size"]').forEach(function (r) {
    r.addEventListener('change', function () {
      var p = document.getElementById('price');
      if (p) p.textContent = r.getAttribute('data-price');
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
