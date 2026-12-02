// Menú lateral en pantallas pequeñas
(function () {
  var btn = document.getElementById('navbtn');
  if (!btn) return;
  btn.addEventListener('click', function () {
    var open = document.body.classList.toggle('nav-open');
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
  });
  document.addEventListener('click', function (e) {
    if (!document.body.classList.contains('nav-open')) return;
    var sb = document.getElementById('sidebar');
    if (!sb.contains(e.target) && e.target !== btn) {
      document.body.classList.remove('nav-open');
      btn.setAttribute('aria-expanded', 'false');
    }
  });
})();
