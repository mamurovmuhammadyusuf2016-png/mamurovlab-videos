// Parallel renderer: node render_par.js scene.html out.mp4   (env: FPS=60 TIMELINE=timeline.json AUDIO=build/mix.wav WORKERS=3)
// Splits the frame range over N headless browsers, encodes each part with identical H.264 settings, joins them (stream copy) and muxes the audio.
const { chromium } = require('playwright'); const { spawn, execFileSync } = require('child_process'); const fs = require('fs'); const path = require('path');
const FPS = +(process.env.FPS || 60), TL = JSON.parse(fs.readFileSync(process.env.TIMELINE || 'timeline.json')), total = TL.total, frames = Math.ceil(total * FPS);
async function worker(html, f0, f1, out) {
  const browser = await chromium.launch(), page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
  await page.goto('file://' + path.resolve(html)); await page.evaluate(() => document.fonts.ready);
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', String(FPS), '-g', '120', '-an', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let f = f0; f < f1; f++) { await page.evaluate(t => window.render(t), f / FPS); const buf = await page.screenshot({ type: 'jpeg', quality: 93 }); if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r)); if ((f - f0) % 100 === 0) console.log(`[${path.basename(out)}] ${f - f0}/${f1 - f0}`); }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await browser.close();
}
(async () => {
  if (process.argv[2] === '--worker') { const [, , , html, f0, f1, out] = process.argv; await worker(html, +f0, +f1, out); return; }
  const [html, out] = process.argv.slice(2), K = +(process.env.WORKERS || 3), dir = path.join(path.dirname(path.resolve(out)), 'build', 'parts'); fs.mkdirSync(dir, { recursive: true });
  const per = Math.ceil(frames / K), parts = []; const procs = [];
  for (let k = 0; k < K; k++) { const f0 = k * per, f1 = Math.min(frames, f0 + per); if (f0 >= f1) continue; const p = path.join(dir, `p${k}.mp4`); parts.push(p);
    procs.push(new Promise((res, rej) => { const c = spawn('node', [__filename, '--worker', html, f0, f1, p], { stdio: 'inherit', env: process.env }); c.on('close', code => code ? rej(new Error('worker ' + k + ' failed')) : res()); })); }
  console.log('frames', frames, 'workers', parts.length, 'total', total); await Promise.all(procs);
  fs.writeFileSync(path.join(dir, 'list.txt'), parts.map(p => `file '${p}'`).join('\n'));
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', path.join(dir, 'list.txt'), '-i', process.env.AUDIO, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', total.toFixed(3), '-movflags', '+faststart', out]);
  console.log('done', out);
})();
