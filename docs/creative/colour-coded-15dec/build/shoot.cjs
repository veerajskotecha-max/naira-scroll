// Screenshot HTML pages at a fixed size. Usage: node shoot.cjs W H in1.html out1.png [in2.html out2.png ...]
const { chromium } = require('playwright');
(async () => {
  const [w, h, ...pairs] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: +w, height: +h }, deviceScaleFactor: 1 });
  for (let i = 0; i < pairs.length; i += 2) {
    await page.goto('file://' + pairs[i]);
    await page.evaluate(() => document.fonts.ready);
    await page.waitForFunction(() => [...document.images].every(im => im.complete && im.naturalWidth > 0));
    await page.waitForTimeout(150);
    await page.screenshot({ path: pairs[i + 1], clip: { x: 0, y: 0, width: +w, height: +h } });
    console.log('shot', pairs[i + 1]);
  }
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
