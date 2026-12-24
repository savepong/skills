// One-colour white logos for black slides: node white-logos.cjs <out> <file>[:mode] ...
// Modes, by what the source looks like: ink (default, dark or coloured on white or transparent) · alpha (already a clean cut-out) · white (white artwork on a colour).
// Writes trimmed PNGs plus sheet.png. Look at the sheet: a logo with several tones may need another mode or a hand-made version.
const fs = require('fs'), path = require('path'), { launch } = require('./browser.cjs');
const [, , out, ...files] = process.argv; if (!files.length) { console.log('node white-logos.cjs <out> <file>[:ink|alpha|white] ...'); process.exit(1); }
const MIME = { '.svg': 'image/svg+xml', '.png': 'image/png', '.webp': 'image/webp', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg' };
(async () => {
  fs.mkdirSync(out, { recursive: true }); const b = await launch(), p = await b.newPage({ viewport: { width: 1580, height: 1200 } });
  await p.setContent('<body style="margin:0;background:#050506;color:#999;font:15px sans-serif;display:flex;flex-wrap:wrap;gap:12px;padding:12px">');
  for (const a of files) {
    const [, f, mode = 'ink'] = a.match(/^(.*?)(?::(ink|alpha|white))?$/), name = path.basename(f).replace(/\.\w+$/, '');
    const r = await p.evaluate(async ([src, mode, name]) => {
      const sm = (x, a, b) => (x = Math.max(0, Math.min(1, (x - a) / (b - a))), x * x * (3 - 2 * x));
      const M = { ink: (r, g, b) => sm(Math.max(1 - r, 1 - g, 1 - b), .12, .42), alpha: () => 1, white: (r, g, b) => sm(Math.min(r, g, b), .45, .85) }[mode];
      const im = new Image(); im.src = src; await im.decode(); const k = src.startsWith('data:image/svg') ? 1200 / Math.max(im.naturalWidth, im.naturalHeight) : 1, W = Math.round(im.naturalWidth * k), H = Math.round(im.naturalHeight * k);
      const mk = (w, h) => Object.assign(document.createElement('canvas'), { width: w, height: h }), c = mk(W, H), g = c.getContext('2d'); g.drawImage(im, 0, 0, W, H);
      const d = g.getImageData(0, 0, W, H), q = d.data; let x0 = W, y0 = H, x1 = -1, y1 = -1;
      for (let i = 0; i < q.length; i += 4) { const v = q[i + 3] / 255 * M(q[i] / 255, q[i + 1] / 255, q[i + 2] / 255), x = i / 4 % W, y = Math.floor(i / 4 / W); q[i] = q[i + 1] = q[i + 2] = 255; q[i + 3] = v * 255; if (v > .1) { x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y); } }
      if (x1 < 0) return null; const e = mk(x1 - x0 + 1, y1 - y0 + 1); e.getContext('2d').putImageData(d, -x0, -y0);
      const t = document.createElement('div'); t.style = 'width:300px;height:190px;background:#16171B;border-radius:20px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px'; e.style = 'max-width:240px;max-height:130px'; t.append(e, `${name} ${mode} ${e.width}x${e.height}`); document.body.append(t);
      return [e.toDataURL('image/png').split(',')[1], e.width, e.height];
    }, [`data:${MIME[path.extname(f).toLowerCase()]};base64,${fs.readFileSync(f, 'base64')}`, mode, name]);
    if (!r) { console.log(`${name}: nothing left in mode ${mode}, try another`); continue; }
    fs.writeFileSync(path.join(out, name + '.png'), Buffer.from(r[0], 'base64')); console.log(`${name} ${r[1]}x${r[2]}${Math.max(r[1], r[2]) < 250 ? '  small: ask for a sharper file' : ''}`);
  }
  await p.screenshot({ path: path.join(out, 'sheet.png'), fullPage: true }); await b.close();
})().catch(e => { console.error(e.message); process.exit(1); });
