const { chromium } = require('playwright');
const fs = require('fs');
const F = '/tmp/claude-0/s/896510294742/scratchpad/launch/fonts/';
const pieces = JSON.parse(fs.readFileSync('/home/user/naira-scroll/.deck-build/pieces.json'));
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  const css = fs.readFileSync(F + 'local.css', 'utf8').replace(/url\(([^)]+)\)/g, (m, u) => `url(file://${F}${u})`);
  fs.writeFileSync('/tmp/claude-0/s/896510294742/scratchpad/launch/qa/m.html', `<html><head><style>${css}
  @font-face{font-family:'Velista';src:url(file:///home/user/naira-scroll/public/fonts/Velista.ttf)}
  body{margin:0} span{white-space:nowrap}</style></head><body><div id=x></div></body></html>`);
  await p.goto('file:///tmp/claude-0/s/896510294742/scratchpad/launch/qa/m.html'); await p.evaluate(async()=>{for(const f of document.fonts){try{await f.load()}catch(e){}}});
  const tests = [];
  const add = (label, font, s) => tests.push({ label, font, s });
  const V = "'Velista','Cormorant Garamond',Georgia,serif", C = "'Cormorant Garamond',Georgia,serif", J = "'Jost','Poppins',Arial,sans-serif";
  for (const x of pieces) {
    add('V44 ' + x.no, `400 44px ${V}`, x.title);
    add('J24n ' + x.no, `300 24px ${J}`, x.title);
    add('J24s ' + x.no, `300 24px ${J}`, x.title + (x.status === 'soon' ? ' · soon' : ''));
    add('C34i ' + x.no, `italic 400 34px ${C}`, x.lede.length < 80 ? x.lede : '');
  }
  for (const s of ['Pear Tusk Earrings', 'Fish Drop Earrings', 'Triad Two-Finger Ring']) add('V80', `400 80px ${V}`, s);
  for (const s of ['Earrings', 'Rings', 'Necklaces', '& Sets', 'Bracelets', 'To Order']) add('V128', `400 128px ${V}`, s);
  for (const s of ['The', 'New', 'Edit']) add('V240', `400 240px ${V}`, s);
  for (const s of ['14', '11', '9', '32', '66']) add('V280', `400 280px ${V}`, s);
  for (const s of ['The Baguette, in Seven', 'Rivière Classique', 'The Rivière, in Five', 'Ovale & Carré', 'The Filament, in Seven', 'Rivière Classique, in Four']) add('V64', `400 64px ${V}`, s);
  for (const s of ['Crystal Silver', 'Crystal Rose', 'Amethyst Silver', 'Confetti Silver', 'Noir Silver', 'Verdant Ovale', 'Confetti Carré', 'Crystal, silver tone']) add('C32i', `italic 400 32px ${C}`, s);
  for (const s of ['N° 37 · ₹1,299', 'Launching soon', 'Available now']) add('J24', `400 24px ${J}`, s);
  const r = await p.evaluate((tests) => {
    const el = document.getElementById('x');
    return tests.map(t => { const s = document.createElement('span'); s.style.font = t.font; s.textContent = t.s; el.appendChild(s); const w = s.getBoundingClientRect().width; return [t.label, Math.round(w), t.s]; });
  }, tests);
  await p.evaluate(() => document.fonts.ready);
  const r2 = await p.evaluate((tests) => {
    const el = document.getElementById('x'); el.innerHTML = '';
    return tests.map(t => { const s = document.createElement('span'); s.style.font = t.font; s.textContent = t.s; el.appendChild(s); const w = s.getBoundingClientRect().width; return [t.label, Math.round(w), t.s]; });
  }, tests);
  const st = await p.evaluate(() => [...document.fonts].map(f => f.family + ' ' + f.weight + ' ' + f.style + ' ' + f.status).filter((v,i,a)=>a.indexOf(v)===i));
  console.log(st.join('\n'));
  const groups = {};
  for (const [l, w, s] of r2) { const g = l.split(' ')[0]; (groups[g] = groups[g] || []).push([w, l, s]); }
  for (const g in groups) { const arr = groups[g].sort((a, b) => b[0] - a[0]); console.log('== ' + g + ' max ' + arr[0][0]); console.log(arr.slice(0, g.startsWith('J24') || g === 'V44' || g === 'C34i' ? 8 : 20).map(a => `   ${a[0]} ${a[1]} ${a[2]}`).join('\n')); }
  await b.close();
})();
