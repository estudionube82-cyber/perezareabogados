(function () {
  var bar = document.querySelector(".bar");
  var menu = document.querySelector(".menu-btn");
  if (menu && bar) {
    menu.addEventListener("click", function () {
      var open = bar.classList.toggle("is-open");
      menu.setAttribute("aria-expanded", open ? "true" : "false");
      menu.textContent = open ? "Cerrar" : "Menú";
    });
    bar.querySelectorAll("nav a").forEach(function (a) {
      a.addEventListener("click", function () {
        bar.classList.remove("is-open");
        menu.setAttribute("aria-expanded", "false");
        menu.textContent = "Menú";
      });
    });
  }

  var hero = document.querySelector(".hero, .page-hero");
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function barState() {
    var y = window.scrollY || window.pageYOffset;
    if (hero && bar) bar.classList.toggle("is-top", y < hero.offsetHeight - 80);
  }

  if (reduce || !("IntersectionObserver" in window)) {
    barState();
    window.addEventListener("scroll", barState, { passive: true });
    return;
  }
  document.documentElement.classList.add("js-motion");

  // Reveal al hacer scroll, escalonado entre hermanos
  var sel = ".sec__aside, .sec__main > :not(.cards):not(.tech):not(.contact):not(.notes):not(.checklist):not(.people), .card, .tech li, .flow li, .person, .contact a, .notes li, .checklist li";
  var items = document.querySelectorAll(sel);
  items.forEach(function (el) {
    el.classList.add("rv");
    if (el.matches(".card, .flow li, .person")) {
      var sibs = Array.prototype.filter.call(el.parentNode.children, function (c) { return c.matches(".card, .flow li, .person"); });
      el.style.setProperty("--d", Math.min(sibs.indexOf(el) % 4, 3) * 0.08 + "s");
    }
  });
  var rio = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (!e.isIntersecting) return;
      e.target.classList.add("is-in");
      rio.unobserve(e.target);
    });
  }, { rootMargin: "0px 0px -8% 0px", threshold: 0.06 });
  items.forEach(function (el) { rio.observe(el); });

  // Sección activa en el menú (solo en el inicio)
  var links = document.querySelectorAll('.bar nav a[href^="#"]');
  if (links.length) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        links.forEach(function (a) { a.classList.toggle("is-on", a.getAttribute("href") === "#" + e.target.id); });
      });
    }, { rootMargin: "-45% 0px -50% 0px" });
    document.querySelectorAll("main section[id]").forEach(function (s) { io.observe(s); });
  }

  var progress = document.querySelector(".x-progress");
  var img = document.querySelector(".hero__photo img");
  var wide = window.matchMedia("(min-width: 901px)");
  var ticking = false;
  function update() {
    ticking = false;
    var y = window.scrollY || window.pageYOffset;
    var max = document.documentElement.scrollHeight - window.innerHeight;
    if (progress) progress.style.transform = "scaleX(" + (max > 0 ? Math.min(y / max, 1) : 0) + ")";
    barState();
    if (img && hero) {
      if (wide.matches && y < hero.offsetHeight) img.style.translate = "0 " + (y * 0.12).toFixed(1) + "px";
      else if (!wide.matches) img.style.translate = "";
    }
  }
  function onScroll() { if (!ticking) { ticking = true; requestAnimationFrame(update); } }
  window.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", onScroll, { passive: true });
  update();
})();
