const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on('pageerror', e => console.log('ERR', e.message));
  await p.goto('file://' + path.resolve('scene.html')); await p.evaluate(() => document.fonts.ready);
  await p.evaluate(() => window.makeCover()); await p.screenshot({ path: 'cover.jpg', type: 'jpeg', quality: 92 }); await b.close(); })();
