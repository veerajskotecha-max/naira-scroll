// Renders an animated type overlay page to transparent PNG frames, for ffmpeg to lay over the film.
// The page draws itself for a time t (seconds) through window.setT(t); its body is transparent (1080x1920, class "story").
// Usage: node overlay.cjs <page.html> <outdir> <seconds> [fps=30]
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
(async () => {
  const [html, out, secs, fpsArg] = process.argv.slice(2); const fps = +(fpsArg || 30), n = Math.round(+secs * fps);
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  const errs = []; page.on('requestfailed', r => errs.push(r.url()));
  await page.goto('file://' + path.resolve(html));
  await page.evaluate(() => document.fonts.ready);
  await page.evaluate(() => Promise.all([...document.images].map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; }))));
  for (let i = 0; i < n; i++) {
    await page.evaluate(t => window.setT(t), i / fps);
    await page.screenshot({ path: path.join(out, String(i).padStart(4, '0') + '.png'), omitBackground: true });
  }
  // font fallback check on the final frame
  const cdp = await page.context().newCDPSession(page); await cdp.send('DOM.enable'); await cdp.send('CSS.enable');
  const { root } = await cdp.send('DOM.getDocument', { depth: -1 }); const fb = new Set();
  const walk = async nd => { if (nd.nodeType === 1 && (nd.children || []).some(c => c.nodeType === 3 && c.nodeValue.trim())) {
      try { const { fonts } = await cdp.send('CSS.getPlatformFontsForNode', { nodeId: nd.nodeId }); for (const f of fonts) if (!f.isCustomFont) fb.add(f.familyName); } catch (e) {} }
    for (const c of nd.children || []) await walk(c); };
  await walk(root);
  console.log(JSON.stringify({ frames: n, fps, failed: errs, fallbackFonts: [...fb] }));
  await browser.close();
})();
