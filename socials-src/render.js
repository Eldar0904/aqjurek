// Renders the social graphics in socials-src/post.html to docs/socials/*.png
// Usage: node socials-src/render.js
const { chromium } = require('playwright');
const path = require('path');

const jobs = [
  ['feed-families', 'kk', 1080, 1350], ['feed-families', 'ru', 1080, 1350],
  ['feed-nannies', 'kk', 1080, 1350], ['feed-nannies', 'ru', 1080, 1350],
  ['story', 'kk', 1080, 1920], ['story', 'ru', 1080, 1920],
  ['og-image', 'kk', 1200, 630],
];

(async () => {
  const browser = await chromium.launch();
  const src = 'file://' + path.join(__dirname, 'post.html');
  const out = path.join(__dirname, '..', 'docs', 'socials');
  for (const [d, l, w, h] of jobs) {
    const page = await browser.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
    await page.goto(`${src}?d=${d}&l=${l}`, { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    const name = d === 'og-image' ? 'og-image.png' : `${d}-${l}.png`;
    await page.screenshot({ path: path.join(out, name) });
    await page.close();
    console.log('wrote', name);
  }
  await browser.close();
})();
