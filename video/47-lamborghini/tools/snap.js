const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on('console', m => console.log('console:', m.text())); p.on('pageerror', e => console.log('ERR', e.message));
  await p.goto('file://' + path.resolve('scene.html')); await p.evaluate(() => document.fonts.ready);
  for (const t of process.argv.slice(2).map(Number)) { const t0 = Date.now(); await p.evaluate(t => window.render(t), t);
    await p.screenshot({ path: `build/snap/${t.toFixed(2)}.jpg`, type: 'jpeg', quality: 80 }); console.log(t, Date.now() - t0, 'ms'); }
  await b.close(); })();
