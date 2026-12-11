/* Calculadoras orientativas. Todo se calcula en el navegador; no se guarda ni se envía nada. */
(function (root) {
  "use strict";

  // ---- Lógica pura (también usada en las pruebas con Node) ----

  // Accidente de trabajo. Ley 24.557 art. 14 ap. 2 a) y art. 15 ap. 2; Ley 26.773 art. 3.
  // k: { piso, adicParcial, adicTotal, minArt3 } (Res. SRT vigente; ver data-* en la página).
  function artCalc(vib, edad, pct, itinere, k) {
    var coef = 65 / edad;
    var total = pct >= 66;
    var formula = total ? 53 * vib * coef : 53 * vib * (pct / 100) * coef;
    var piso = total ? k.piso : k.piso * (pct / 100);
    var base = Math.max(formula, piso);
    var adic = 0;
    if (total) adic = k.adicTotal;
    else if (pct > 50) adic = k.adicParcial;
    var art3 = 0;
    if (!itinere) {
      art3 = 0.2 * base;
      if (total) art3 = Math.max(art3, k.minArt3);
    }
    return { pct: pct, formula: formula, piso: piso, base: base, usaPiso: piso > formula, adic: adic, art3: art3, total: base + adic + art3 };
  }

  // Accidente de tránsito. Renta capitalizada (art. 1746 CCyC): A × (1 − (1 + i)^−n) ÷ i, i = 4 %, n = 75 − edad.
  function transitoCalc(ingresoMensual, edad, pct, conSac) {
    var i = 0.04;
    var n = Math.max(75 - edad, 0);
    var anual = ingresoMensual * (conSac ? 13 : 12);
    var A = anual * (pct / 100);
    var cap = n > 0 ? A * (1 - Math.pow(1 + i, -n)) / i : 0;
    return { pct: pct, anual: anual, A: A, n: n, total: cap };
  }

  // Margen alrededor de un porcentaje conocido: ±20 % relativo, entre 1 y 100.
  function margen(pct) {
    var lo = Math.max(1, Math.round(pct * 0.8 * 10) / 10);
    var hi = Math.min(100, Math.round(pct * 1.2 * 10) / 10);
    return [lo, hi];
  }

  root.PACalc = { artCalc: artCalc, transitoCalc: transitoCalc, margen: margen };
  if (typeof module !== "undefined" && module.exports) module.exports = root.PACalc;
  if (typeof document === "undefined") return;

  // ---- Interfaz ----

  var money = new Intl.NumberFormat("es-AR", { style: "currency", currency: "ARS", maximumFractionDigits: 0 });
  function $m(n) { return money.format(Math.round(n / 1000) * 1000); }
  function $exact(n) { return money.format(Math.round(n)); }
  function pctTxt(p) { return String(p).replace(".", ",") + "\u00a0%"; }
  function parseMoney(s) { return Number(String(s || "").replace(/[^\d]/g, "")) || 0; }

  function init() {
    var form = document.querySelector(".calc__form");
    var res = document.querySelector(".calc__res");
    if (!form || !res) return;
    var empty = document.querySelector(".calc__empty");
    var kind = res.getAttribute("data-calc");

    // Formato de miles mientras se escribe
    form.querySelectorAll(".field__money input").forEach(function (inp) {
      inp.addEventListener("input", function () {
        var v = parseMoney(inp.value);
        inp.value = v ? v.toLocaleString("es-AR") : "";
      });
    });

    // Mostrar porcentaje o rango según la respuesta
    function toggleSabe() {
      var si = form.querySelector('input[name="sabe"]:checked').value === "si";
      form.querySelectorAll("[data-when]").forEach(function (el) { el.hidden = el.getAttribute("data-when") !== (si ? "si" : "no"); });
    }
    form.querySelectorAll('input[name="sabe"]').forEach(function (r) { r.addEventListener("change", toggleSabe); });
    toggleSabe();

    function val(name) { var el = form.querySelector('input[name="' + name + '"]:checked'); return el ? el.value : null; }
    function err(el, msg) {
      var box = el.closest(".field");
      var p = box.querySelector(".field__err");
      if (!p) { p = document.createElement("p"); p.className = "field__err"; box.appendChild(p); }
      p.textContent = msg;
      el.setAttribute("aria-invalid", "true");
      return false;
    }
    function clearErr() {
      form.querySelectorAll(".field__err").forEach(function (p) { p.remove(); });
      form.querySelectorAll("[aria-invalid]").forEach(function (el) { el.removeAttribute("aria-invalid"); });
    }

    function readPct() {
      if (val("sabe") === "si") {
        var el = form.querySelector("#pct");
        var p = Number(String(el.value).replace(",", "."));
        if (!p || p < 1 || p > 100) return err(el, "Ingresá un porcentaje entre 1 y 100.");
        return { range: margen(p), known: p };
      }
      var r = form.querySelector("#rango").value.split("-").map(Number);
      return { range: r, known: null };
    }

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      clearErr();
      var ok = true;
      var edadEl = form.querySelector("#edad");
      var edad = Number(edadEl.value);
      var edadMax = kind === "transito" ? 74 : 90;
      if (!edad || edad < 16 || edad > edadMax) ok = err(edadEl, "Ingresá una edad entre 16 y " + edadMax + ".");
      var moneyEl = form.querySelector(kind === "art" ? "#vib" : "#ing");
      var monto = parseMoney(moneyEl.value);
      if (!monto) ok = err(moneyEl, "Ingresá un monto mensual.");
      var P = readPct();
      if (!P) ok = false;
      if (!ok) return;

      var rows = res.querySelector('[data-out="rows"]');
      var lo, hi, basis;
      if (kind === "art") {
        var k = {
          piso: Number(res.getAttribute("data-piso")),
          adicParcial: Number(res.getAttribute("data-adic-parcial")),
          adicTotal: Number(res.getAttribute("data-adic-total")),
          minArt3: Number(res.getAttribute("data-min-art3"))
        };
        var itin = val("itinere") === "si";
        lo = artCalc(monto, edad, P.range[0], itin, k);
        hi = artCalc(monto, edad, P.range[1], itin, k);
        basis = "Con una incapacidad " + (P.known ? "de alrededor del " + pctTxt(P.known) + " (entre " + pctTxt(P.range[0]) + " y " + pctTxt(P.range[1]) + ")" : "entre " + pctTxt(P.range[0]) + " y " + pctTxt(P.range[1])) + ", un sueldo de " + $exact(monto) + " y " + edad + " años.";
        rows.innerHTML =
          tr("Porcentaje", pctTxt(lo.pct), pctTxt(hi.pct)) +
          tr("Fórmula de la ley", $m(lo.formula), $m(hi.formula)) +
          tr("Piso mínimo", $m(lo.piso), $m(hi.piso)) +
          tr("Se toma el mayor", $m(lo.base), $m(hi.base)) +
          (lo.adic || hi.adic ? tr("Compensación adicional", lo.adic ? $m(lo.adic) : "—", hi.adic ? $m(hi.adic) : "—") : "") +
          tr("20 % adicional", itin ? "No aplica" : $m(lo.art3), itin ? "No aplica" : $m(hi.art3)) +
          tr("Total estimado", $m(lo.total), $m(hi.total), true);
        var msg = [];
        if (lo.usaPiso || hi.usaPiso) msg.push("Con estos datos, en al menos un extremo del rango rige el piso mínimo: la fórmula da menos que ese piso.");
        if (itin) msg.push("Como fue en el trayecto, no corresponde el 20 % adicional de la Ley 26.773.");
        res.querySelector('[data-out="msg"]').textContent = msg.join(" ");
      } else {
        var sac = val("sac") === "si";
        lo = transitoCalc(monto, edad, P.range[0], sac);
        hi = transitoCalc(monto, edad, P.range[1], sac);
        basis = "Con una incapacidad física " + (P.known ? "de alrededor del " + pctTxt(P.known) + " (entre " + pctTxt(P.range[0]) + " y " + pctTxt(P.range[1]) + ")" : "entre " + pctTxt(P.range[0]) + " y " + pctTxt(P.range[1])) + ", un ingreso de " + $exact(monto) + " por mes y " + edad + " años.";
        rows.innerHTML =
          tr("Porcentaje", pctTxt(lo.pct), pctTxt(hi.pct)) +
          tr("Ingreso anual", $m(lo.anual), $m(hi.anual)) +
          tr("Pérdida por año (A)", $m(lo.A), $m(hi.A)) +
          tr("Años hasta los 75 (n)", String(lo.n), String(hi.n)) +
          tr("Incapacidad sobreviniente", $m(lo.total), $m(hi.total), true);
        var psi = val("psi");
        var items = [];
        if (psi === "leve") items.push("Daño psicológico: con secuelas leves, la pericia puede indicar tratamiento y, según el caso, un porcentaje de incapacidad psíquica. Se reclama además de lo físico.");
        if (psi === "moderado") items.push("Daño psicológico: con secuelas moderadas suele haber un porcentaje de incapacidad psíquica y un tratamiento prolongado. Se reclaman además de lo físico.");
        items.push("Daño moral: el sufrimiento que causó el hecho. Lo fija el juez según las circunstancias del caso.");
        items.push("Gastos médicos, de traslado y de tratamiento, y los daños al vehículo si los hubo.");
        res.querySelector('[data-out="extra"]').innerHTML = items.map(function (t) { return "<li>" + t + "</li>"; }).join("");
      }
      res.querySelector('[data-out="lo"]').textContent = $m(lo.total);
      res.querySelector('[data-out="hi"]').textContent = $m(hi.total);
      res.querySelector('[data-out="basis"]').textContent = basis;
      if (empty) empty.hidden = true;
      res.hidden = false;
      if (window.matchMedia("(max-width: 900px)").matches) res.scrollIntoView({ behavior: "smooth", block: "start" });
    });
  }

  function tr(a, b, c, strong) {
    var cls = strong ? ' class="is-total"' : "";
    return "<tr" + cls + '><th scope="row">' + a + "</th><td>" + b + "</td><td>" + c + "</td></tr>";
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})(typeof window !== "undefined" ? window : globalThis);
