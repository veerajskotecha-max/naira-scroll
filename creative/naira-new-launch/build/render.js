// Local harness: renders the deck's slide files with local fonts and photos.
// usage: node render.js [--pdf out.pdf] [--scale 1] [ids...]
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const ROOT = '/tmp/claude-0/s/896510294742/scratchpad/launch/';
const DECK = ROOT + 'deck/project/';
const BUILD = '/home/user/naira-scroll/.deck-build/';
const DS = '/tmp/claude-0/s/896510294742/scratchpad/claude-0/a/00000000-0000-0000-0000-000000000000/scratchpad/artifact-files/53ec0e38-7688-445b-95e8-c99d1af9ba49/project/';
const args = process.argv.slice(2);
let pdf = null, scale = 1; const ids = [];
for (let i = 0; i < args.length; i++) {
  if (args[i] === '--pdf') pdf = args[++i];
  else if (args[i] === '--scale') scale = +args[++i];
  else ids.push(args[i]);
}
const deck = JSON.parse(fs.readFileSync(DECK + 'deck.json'));
const blobs = JSON.parse(fs.readFileSync(BUILD + 'blobs.json'));
const rev = {}; for (const [n, u] of Object.entries(blobs)) rev[u] = n;
const fontCss = fs.readFileSync(ROOT + 'fonts/local.css', 'utf8').replace(/url\(([^)]+)\)/g, (m, u) => `url(file://${ROOT}fonts/${u})`);
let html = '';
const order = deck.order.filter(id => fs.existsSync(DECK + 'slides/' + id + '.html'));
for (const id of order) {
  let s = fs.readFileSync(DECK + 'slides/' + id + '.html', 'utf8');
  s = s.replace(/\/_blob\/[0-9a-f]{32}/g, u => { if (!rev[u]) { console.error('UNKNOWN BLOB', id, u); return u; } return 'file://' + BUILD + 'img/' + rev[u]; });
  s = s.replace(/project\/ds\/naira\/assets\//g, 'file://' + DS + 'assets/');
  s = s.replace(/asset:([A-Za-z0-9._-]+)/g, (m, n) => { const f = BUILD + 'img/flora/' + n; if (!fs.existsSync(f)) console.error('MISSING ASSET', id, n); return 'file://' + f; });
  if (process.env.IMGDIR) s = s.split('file://' + BUILD + 'img/').join('file://' + process.env.IMGDIR + '/');
  html += s + '\n';
}
const page = `<!doctype html><html><head><meta charset="utf-8"><title>Naira Petite · The New Edit</title><style>${fontCss}
@font-face{font-family:'Velista';src:url(file:///home/user/naira-scroll/public/fonts/Velista.ttf)}
${fs.readFileSync(DECK + 'deck.css', 'utf8')}
html,body{margin:0;padding:0}
section{position:relative;width:1920px;height:1080px;overflow:hidden;display:block;isolation:isolate}
section > .bg{z-index:-1}
section aside{display:none}
@page{size:1920px 1080px;margin:0}
section{break-after:page}
</style></head><body>${html}</body></html>`;
fs.writeFileSync(ROOT + 'qa/harness.html', page);
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: scale });
  p.on('console', m => { if (m.type() === 'error') console.log('console error:', m.text()); });
  p.on('requestfailed', r => console.log('FAILED', r.url()));
  await p.goto('file://' + ROOT + 'qa/harness.html');
  await p.evaluate(async () => { await document.fonts.ready; for (const f of document.fonts) { try { await f.load(); } catch (e) {} } await Promise.all([...document.images].map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; }))); });
  const fontState = await p.evaluate(() => [...new Set([...document.fonts].filter(f => f.status !== 'loaded' && f.status !== 'unloaded').map(f => f.family + ' ' + f.weight + ' ' + f.status))]);
  if (fontState.length) console.log('fonts not loaded:', fontState);
  // checks
  const report = await p.evaluate(() => {
    const out = [];
    for (const sec of document.querySelectorAll('section')) {
      const sr = sec.getBoundingClientRect();
      const hasFoot = !!sec.querySelector('.foot');
      const msgs = [];
      for (const el of sec.querySelectorAll('p,h1,h2,h3,img,div')) {
        if (el.closest('aside')) continue;
        const r = el.getBoundingClientRect();
        const x = r.left - sr.left, y = r.top - sr.top;
        if (r.width === 0 && r.height === 0) continue;
        if (x < -1 || y < -1 || x + r.width > 1921 || y + r.height > 1081) msgs.push(`off-canvas ${el.tagName}.${el.className} [${Math.round(x)},${Math.round(y)},${Math.round(r.width)}x${Math.round(r.height)}] ${el.textContent.trim().slice(0, 40)}`);
        if (['P', 'H1', 'H2', 'H3'].includes(el.tagName)) {
          if (el.scrollWidth > el.clientWidth + 1) msgs.push(`h-overflow ${el.className} ${el.scrollWidth}>${el.clientWidth} "${el.textContent.trim().slice(0, 50)}"`);
          const cs = getComputedStyle(el);
          if (parseFloat(cs.fontSize) < 24) msgs.push(`small font ${cs.fontSize} ${el.className}`);
          // count lines
          const lh = parseFloat(cs.lineHeight) || parseFloat(cs.fontSize) * 1.2;
          const lines = Math.round((r.height - parseFloat(cs.paddingTop) - parseFloat(cs.paddingBottom)) / lh);
          el.dataset.lines = lines;
          if (hasFoot && !el.closest('.foot') && cs.position !== 'absolute' && y + r.height > 921) msgs.push(`into footer band ${el.className} bottom=${Math.round(y + r.height)} "${el.textContent.trim().slice(0, 40)}"`);
        }
        if (el.tagName === 'IMG' && hasFoot && y + r.height > 921 && !el.classList.contains('hero-img') && !el.classList.contains('op-img') && !el.classList.contains('bg')) msgs.push(`img into footer band ${el.className} bottom=${Math.round(y + r.height)}`);
      }
      // multi-line names
      for (const el of sec.querySelectorAll('.name,.hero-name,.bname,.ix-name,.op-title,.band-title,.lede,.toc-name')) if (+el.dataset.lines > 1) msgs.push(`wraps ${el.dataset.lines} lines: ${el.className} "${el.textContent.trim().slice(0, 50)}"`);
      const boxes = sec.querySelectorAll('*').length;
      let depth = 0; for (const d of sec.querySelectorAll('div')) { let k = 0, q = d; while (q && q !== sec) { if (q.tagName === 'DIV') k++; q = q.parentElement; } depth = Math.max(depth, k); }
      out.push({ id: sec.id, boxes, depth, msgs });
    }
    return out;
  });
  for (const r of report) { if (ids.length && !ids.includes(r.id)) continue; console.log(`${r.id}: ${r.boxes} boxes, div depth ${r.depth}${r.msgs.length ? '\n   ' + r.msgs.join('\n   ') : ''}`); }
  const secs = await p.$$('section');
  for (const s of secs) {
    const id = await s.getAttribute('id');
    if (ids.length && !ids.includes(id)) continue;
    await s.screenshot({ path: ROOT + 'qa/shots/' + id + '.png' });
  }
  if (pdf) { await p.pdf({ path: pdf, width: '1920px', height: '1080px', printBackground: true, preferCSSPageSize: true }); console.log('pdf written', pdf); }
  await b.close();
})();
