/* Abra Real Estate — theme toggle, mobile menu and the land unit calculator. */
(function () {
  var root = document.documentElement;
  var header = document.getElementById('header');
  var themeBtn = document.getElementById('themeBtn');
  var menuBtn = document.getElementById('menuBtn');
  var themeColor = document.getElementById('themeColor');

  function isDark() { return root.getAttribute('data-theme') === 'dark'; }
  function label() {
    if (themeBtn) themeBtn.setAttribute('aria-label', isDark() ? 'Switch to light mode' : 'Switch to dark mode');
    if (themeColor) themeColor.setAttribute('content', isDark() ? '#1A1D1B' : '#F7F5EF');
  }
  if (themeBtn) {
    themeBtn.addEventListener('click', function () {
      if (isDark()) root.removeAttribute('data-theme'); else root.setAttribute('data-theme', 'dark');
      try { localStorage.setItem('abra-theme', isDark() ? 'dark' : 'light'); } catch (e) {}
      label();
    });
    label();
  }
  if (menuBtn && header) {
    menuBtn.addEventListener('click', function () {
      var open = !header.classList.contains('menu-open');
      header.classList.toggle('menu-open', open);
      menuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }
  var year = document.getElementById('year');
  if (year) year.textContent = new Date().getFullYear();

  /* Land unit calculator (only on the units guide) */
  var calc = document.getElementById('unitCalc');
  if (calc) {
    var SQFT = { marla: 272.25, marla225: 225, kanal: 5445, gaz: 9, ghunta: 1089, jareb: 21780, acre: 43560, sqft: 1 };
    var NAMES = { marla: 'marla (272.25 sq ft)', marla225: 'marla (225 sq ft)', kanal: 'kanal', gaz: 'square yards (gaz)', ghunta: 'ghunta', jareb: 'jareb', acre: 'acre', sqft: 'square feet' };
    var val = document.getElementById('calcValue');
    var unit = document.getElementById('calcUnit');
    var out = document.getElementById('calcOut');
    function fmt(n) { return n.toLocaleString('en-PK', { maximumFractionDigits: 2 }); }
    function run() {
      var v = parseFloat(val.value);
      if (!isFinite(v) || v < 0) { out.textContent = 'Enter a number to convert.'; return; }
      var sq = v * SQFT[unit.value];
      out.textContent = fmt(v) + ' ' + NAMES[unit.value] + ' = ' + fmt(sq) + ' sq ft = ' + fmt(sq / 9) +
        ' sq yd (gaz) = ' + fmt(sq / 272.25) + ' marla = ' + fmt(sq / 1089) + ' ghunta = ' + (sq / 43560).toLocaleString('en-PK', { maximumFractionDigits: 4 }) + ' acre';
    }
    val.addEventListener('input', run);
    unit.addEventListener('change', run);
    run();
  }
})();
