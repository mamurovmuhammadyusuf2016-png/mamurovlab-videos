// Composite a transparent HTML overlay (window.render(t)) over a base video + audio.
// node overlay.js overlay.html base.mp4 mix.wav out.mp4            (full render, FPS env, default 60)
// PREVIEW="0,10.9,24.5" node overlay.js overlay.html base.mp4 - outdir   (stills: base frame + overlay)
const { chromium } = require('playwright');
const { spawn, execFileSync } = require('child_process');
const fs = require('fs'), path = require('path');
const [html, base, mix, out] = process.argv.slice(2);
const FPS = +(process.env.FPS || 60);
const total = +execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', base]).toString();
(async () => {
  const browser = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
  await page.goto('file://' + path.resolve(html));
  await page.evaluate(() => Promise.all([document.fonts.ready, window.ready]));
  const shot = async t => { await page.evaluate(t => window.render(t), t); return page.screenshot({ type: 'png', omitBackground: true }); };
  if (process.env.PREVIEW) {
    fs.mkdirSync(out, { recursive: true });
    for (const t of process.env.PREVIEW.split(',').map(Number)) {
      const png = path.join(out, `o_${t}.png`); fs.writeFileSync(png, await shot(t));
      execFileSync('ffmpeg', ['-v', 'error', '-y', '-ss', String(t), '-i', base, '-i', png, '-filter_complex', '[0][1]overlay,scale=540:960', '-frames:v', '1', path.join(out, `f_${t}.jpg`)]);
    }
    await browser.close(); return;
  }
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-i', base, '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'png', '-i', '-', '-i', mix,
    '-filter_complex', '[0:v][1:v]overlay=format=auto,format=yuv420p[v]', '-map', '[v]', '-map', '2:a',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-c:a', 'aac', '-b:a', '192k', '-r', String(FPS), '-t', total.toFixed(3), '-movflags', '+faststart', out],
    { stdio: ['pipe', 'inherit', 'inherit'] });
  const frames = Math.round(total * FPS);
  for (let f = 0; f < frames; f++) {
    const buf = await shot(f / FPS);
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (f % 300 === 0) console.log(`frame ${f}/${frames}`);
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await browser.close(); console.log('done', out);
})();
