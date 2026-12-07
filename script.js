(function () {
  var cfg = window.VARN || {};
  // WhatsApp buttons: shown only when a number is set in build.py
  document.querySelectorAll('[data-wa]').forEach(function (a) {
    if (!cfg.whatsapp) return;
    a.href = 'https://wa.me/' + cfg.whatsapp + '?text=' + encodeURIComponent(a.getAttribute('data-msg') || 'Merhaba');
    a.target = '_blank';
    a.rel = 'noopener';
    a.hidden = false;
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
