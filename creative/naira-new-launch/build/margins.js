const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto('file://' + __dirname + '/harness.html'); await p.waitForTimeout(500);
  const out = await p.evaluate(() => {
    const res = [];
    for (const sec of document.querySelectorAll('section')) {
      const sr = sec.getBoundingClientRect(); const hasFoot = !!sec.querySelector('.foot');
      for (const el of sec.querySelectorAll('*')) {
        if (el.closest('aside')) continue;
        const cs = getComputedStyle(el);
        if (cs.position !== 'absolute' || el.classList.contains('bg') || el.classList.contains('foot') || el.closest('.foot')) continue;
        // un-rotated box: offset geometry relative to section
        let x = 0, y = 0, q = el; while (q && q !== sec) { x += q.offsetLeft; y += q.offsetTop; q = q.offsetParent; }
        const w = el.offsetWidth, h = el.offsetHeight;
        const r = el.getBoundingClientRect();
        const rx0 = r.left - sr.left, ry0 = r.top - sr.top, rx1 = rx0 + r.width, ry1 = ry0 + r.height;
        const lim = hasFoot ? 920 : 952;
        const bad = [];
        if (x < 128) bad.push('left ' + x); if (y < 128) bad.push('top ' + y);
        if (x + w > 1792) bad.push('right ' + (x + w)); if (y + h > lim) bad.push('bottom ' + (y + h) + '>' + lim);
        const rbad = (rx0 < 120 || ry0 < 120 || rx1 > 1800 || ry1 > lim + 8) ? ` rotated-bbox [${Math.round(rx0)},${Math.round(ry0)},${Math.round(rx1)},${Math.round(ry1)}]` : '';
        if (bad.length || rbad) res.push(`${sec.id} ${el.tagName}.${el.className}: ${bad.join(', ')}${rbad}`);
      }
    }
    return res;
  });
  console.log(out.join('\n') || 'all pinned boxes inside the margins'); await b.close();
})();
