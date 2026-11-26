// The purchase is initiated by a manually sent Premium SMS, not a website click.
// No SMS URI is created while the tariff and shortcode are placeholders.
(() => {
  const link = document.querySelector('[data-instructions-link]');
  const box = document.querySelector('#sms-instructions');
  if (!link || !box) return;
  link.addEventListener('click', () => {
    window.setTimeout(() => box.focus({preventScroll: true}), 0);
  });
})();
