// node cover.js  -> cover.jpg (1080x1920): 3D frame from scene.html (no HUD) + HTML headline
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.resolve('scene.html')); await p.evaluate(() => document.fonts.ready);
  await p.evaluate(t => { window.render(t); document.getElementById('hud').style.display = 'none'; document.getElementById('flash').style.display = 'none'; document.getElementById('blr').style.display = 'none'; }, +(process.env.CT || 13.8));
  await p.screenshot({ path: 'build/cover_bg.png' });
  await p.goto('file://' + path.resolve('cover.html')); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  await p.screenshot({ path: 'cover.jpg', type: 'jpeg', quality: 93 }); await b.close(); console.log('cover ok'); })();
