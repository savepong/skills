// Records a page scrolling, as a clip for a full-screen slide: node record-site.cjs <url> <out/name> [seconds=14] [max scroll px=6000] [light|dark] [locale=th-TH]
// Writes name.mp4 (H.264, 1920x1080) and name.jpg (its first frame). Needs ffmpeg.
const fs = require('fs'), os = require('os'), path = require('path'), { execFileSync } = require('child_process'), { launch } = require('./browser.cjs');
const [, , url, name, secs = 14, most = 6000, scheme = 'dark', locale = 'th-TH'] = process.argv; if (!name) { console.log('node record-site.cjs <url> <out/name> [seconds] [max px] [light|dark] [locale]'); process.exit(1); }
const FPS = 25;
(async () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'rec-')), b = await launch();
  const p = await (await b.newContext({ viewport: { width: 1920, height: 1080 }, colorScheme: scheme, locale })).newPage();
  await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 30000 }); await p.waitForTimeout(3000);   // `load` never fires on some sites
  await p.addStyleTag({ content: 'html{scroll-behavior:auto!important}::-webkit-scrollbar{display:none}' });
  await p.evaluate(async m => { for (let y = 0; y < Math.min(document.documentElement.scrollHeight, m + 1080); y += 700) { scrollTo(0, y); await new Promise(r => setTimeout(r, 180)); } scrollTo(0, 0); }, +most);   // wake lazy pictures
  await p.waitForTimeout(1200);
  const max = Math.max(0, Math.min(await p.evaluate(() => document.documentElement.scrollHeight) - 1080, +most)), n = Math.round(secs * FPS), hold = Math.round(1.6 * FPS);
  for (let i = 0; i < n; i++) { const q = Math.max(0, Math.min(1, (i - hold) / (n - 2 * hold))); await p.evaluate(y => scrollTo(0, y), Math.round(max * (q * .75 + q * q * (3 - 2 * q) * .25))); await p.screenshot({ path: path.join(dir, String(i).padStart(4, '0') + '.jpg'), type: 'jpeg', quality: 92 }); }
  await b.close(); fs.mkdirSync(path.dirname(path.resolve(name)), { recursive: true });
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', FPS, '-i', path.join(dir, '%04d.jpg'), '-c:v', 'libx264', '-crf', '21', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', name + '.mp4']);
  fs.copyFileSync(path.join(dir, '0000.jpg'), name + '.jpg'); fs.rmSync(dir, { recursive: true });
  const mb = fs.statSync(name + '.mp4').size / 1e6; console.log(`${name}.mp4 ${mb.toFixed(1)} MB, scrolled ${max}px${mb > 32 ? '  TOO BIG: Slides takes 32 MB' : ''}`);
})().catch(e => { console.error(e.message); process.exit(1); });
