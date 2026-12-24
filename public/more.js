// round seven: the ten kinds of scene (scenes.py, more.css). Leans on window.RV from home.js
(() => {
  const { $, $$, move, phone, watch } = window.RV;
  // one of several is chosen; it also walks through them by itself until somebody takes over
  const walk = (sc, B, set, ms, attr = "aria-pressed") => { let at = 0, own = false, t = 0; const go = (i) => { at = i; B.forEach((b, k) => b.setAttribute(attr, k === i)); set(i); }; B.forEach((b, i) => b.addEventListener("click", () => { own = true; clearInterval(t); go(i); })); if (ms && move) watch(sc, (v) => { clearInterval(t); if (v && !own && !phone()) t = setInterval(() => (own ? clearInterval(t) : go((at + 1) % B.length)), ms); }, "0px 0px -30% 0px"); return go; };
  $$(".x7-stp").forEach((sc) => { const P = $$(".p7", sc); walk(sc, $$(".l7 li button", sc), (i) => P.forEach((p, k) => p.classList.toggle("on", k === i)), 5200); });
  $$(".x7-day").forEach((sc) => { sc.style.setProperty("--dur", move ? "4.4s" : "0s"); walk(sc, $$(".y7 button", sc), () => {}, 4400); });
  $$(".x7-cht").forEach((sc) => { const U = $$(".u7 > div", sc); walk(sc, $$(".j7 button", sc), (i) => U.forEach((u, k) => u.classList.toggle("on", k === i)), 0); });
  $$(".x7-crd").forEach((sc) => walk(sc, $$(".o7 button", sc), () => {}, 0, "aria-expanded"));
  $$(".x7-cmp").forEach((sc) => { const q = $(".q7", sc), I = $("input", sc), set = (v) => q.style.setProperty("--c", v + "%"); let own = false; I.addEventListener("input", () => { own = true; set(I.value); }); if (move) RV.once(sc, () => { const t0 = performance.now(), f = (n) => { if (own) return; const t = Math.min(1, (n - t0) / 2600), v = 50 + Math.sin(t * Math.PI * 2) * 26 * (1 - t * 0.35); I.value = v; set(v.toFixed(2)); if (t < 1) requestAnimationFrame(f); }; setTimeout(() => requestAnimationFrame(f), 700); }); });
  $$(".s7 button").forEach((b) => b.addEventListener("click", () => b.setAttribute("aria-checked", b.getAttribute("aria-checked") !== "true")));
})();
