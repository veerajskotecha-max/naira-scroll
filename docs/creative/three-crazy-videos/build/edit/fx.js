// Small frame-accurate helpers for the product-film overlays. Every helper is a pure function of time t (seconds),
// so overlay.cjs can render any frame in any order.
const FX = (() => {
  const E = id => document.getElementById(id);
  const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
  const out3 = x => 1 - Math.pow(1 - clamp(x), 3);          // ease-out cubic
  const out5 = x => 1 - Math.pow(1 - clamp(x), 5);          // snappier
  const back = x => { x = clamp(x); const c = 1.9; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };

  // Show an element between a and b. kind: 'pop' (scale settle), 'up' (rise), 'left'/'right' (slide), 'cut' (no motion).
  function show(id, t, a, b, kind = 'pop', dur = 0.16) {
    const el = E(id); if (!el) return;
    const on = t >= a && t < b;
    el.style.opacity = on ? 1 : 0;
    if (!on) { el.style.transform = 'none'; return; }
    const k = dur ? clamp((t - a) / dur) : 1;
    const base = el.dataset.rot ? ` rotate(${el.dataset.rot}deg)` : '';
    if (kind === 'pop') el.style.transform = `scale(${1.18 - 0.18 * back(k)})${base}`;
    else if (kind === 'up') el.style.transform = `translateY(${(1 - out5(k)) * 46}px)${base}`;
    else if (kind === 'left') el.style.transform = `translateX(${-(1 - out5(k)) * 70}px)${base}`;
    else if (kind === 'right') el.style.transform = `translateX(${(1 - out5(k)) * 70}px)${base}`;
    else el.style.transform = base || 'none';
  }

  // One- or two-frame flash at each time in `times`.
  function flash(id, t, times, frames = 2, fps = 24, peak = 0.85) {
    let o = 0;
    for (const c of times) { const n = Math.round((t - c) * fps); if (n >= 0 && n < frames) o = Math.max(o, peak * (1 - n / frames)); }
    E(id).style.opacity = o;
  }

  // A colour panel that sweeps across the frame and fully covers it exactly at the cut time `at`.
  function wipe(id, t, at, dur = 0.25, dir = 1) {
    const el = E(id); const p = (t - at) / dur;               // -1 .. 1 across the sweep
    if (p <= -1 || p >= 1) { el.style.opacity = 0; return; }
    el.style.opacity = 1;
    const x = (p < 0 ? -(1 - out3(p + 1)) : out3(p)) * 1080 * 1.02 * dir;   // comes in, sits at 0 on the cut, leaves
    el.style.transform = `translateX(${x}px)`;
  }

  // A thin line that draws on from its origin, with a label that appears once it is drawn.
  function callout(lineId, labelId, t, a, b, dur = 0.22) {
    const ln = E(lineId), lb = E(labelId); const on = t >= a && t < b; const k = out5((t - a) / dur);
    ln.style.opacity = on ? 1 : 0; ln.style.transform = `scaleX(${on ? k : 0})`;
    lb.style.opacity = on ? clamp((t - a - dur * 0.6) / 0.1) : 0;
  }
  // Soft, word-by-word reveal for the slow films: each word drifts up out of a blur, a beat after the one before it.
  // Give a < 0 to have the line already settled on frame 0.
  function words(id, t, a, b, o = {}) {
    const el = E(id); if (!el) return;
    if (!el.dataset.split) {
      const walk = n => { for (const c of [...n.childNodes]) {
        if (c.nodeType === 3) { const f = document.createDocumentFragment();
          c.nodeValue.split(/(\s+)/).forEach(w => { if (!w) return;
            if (/^\s+$/.test(w)) f.appendChild(document.createTextNode(' '));
            else { const sp = document.createElement('span'); sp.className = 'w'; sp.style.display = 'inline-block'; sp.textContent = w; f.appendChild(sp); } });
          n.replaceChild(f, c); }
        else if (c.nodeType === 1 && c.tagName !== 'BR') walk(c); } };
      walk(el); el.dataset.split = 1;
    }
    const stag = o.stagger ?? 0.11, fin = o.fin ?? 0.55, fout = o.fout ?? 0.4, on = t >= a && t < b;
    el.style.opacity = on ? 1 : 0; if (!on) return;
    const out = clamp((b - t) / fout);
    el.querySelectorAll('.w').forEach((w, i) => { const k = out3((t - a - i * stag) / fin);
      w.style.opacity = k * out; w.style.transform = `translateY(${(1 - k) * 16}px)`; w.style.filter = k < 0.999 ? `blur(${(1 - k) * 7}px)` : 'none'; });
  }
  // Whole element fades and settles (cards, plaques, hairlines).
  function soft(id, t, a, b, fin = 0.5, fout = 0.4, rise = 18) {
    const el = E(id); if (!el) return; const on = t >= a && t < b; el.style.opacity = on ? out3((t - a) / fin) * clamp((b - t) / fout) : 0;
    el.style.transform = on ? `translateY(${(1 - out3((t - a) / fin)) * rise}px)` : 'none';
  }
  return { E, clamp, out3, out5, back, show, flash, wipe, callout, words, soft };
})();
