// Stills of a deck: node shoot.cjs <project> <out> [id,id] [assets.json]
// Writes <id>.png and sheet-N.png, and lists text or boxes past the canvas and headings that wrap. assets.json maps "/_blob/<id>" to a local file.
const fs = require('fs'), path = require('path'), { pathToFileURL } = require('url'), { launch } = require('./browser.cjs');
const [, , proj, out, pick, assets] = process.argv; if (!out) { console.log('node shoot.cjs <project> <out> [id,id] [assets.json]'); process.exit(1); }
(async () => {
  fs.mkdirSync(out, { recursive: true }); const deck = JSON.parse(fs.readFileSync(path.join(proj, 'deck.json'))), css = fs.readFileSync(path.join(proj, 'deck.css'), 'utf8');
  const map = assets ? JSON.parse(fs.readFileSync(assets)) : {}, want = pick && pick !== 'all' ? pick.split(',') : deck.order;
  const fonts = Object.values(deck.faces || {}).filter(f => f.href).map(f => `<link rel="stylesheet" href="${f.href.replace(/&/g, '&amp;')}">`).join('');
  const b = await launch(['--allow-file-access-from-files']), done = [], bad = [];
  const one = async id => {
    let s = fs.readFileSync(path.join(proj, 'slides', id + '.html'), 'utf8').replace(/<aside>[\s\S]*<\/aside>/, '').replace(/^<section([^>]*)\shidden/, '<section$1');
    s = s.replace(/src="(\/_blob\/[^"]+)"/g, (m, u) => map[u] ? `src="${pathToFileURL(path.resolve(path.dirname(assets), map[u]))}"` : 'data-missing');
    const f = path.resolve(out, `.${id}.html`); fs.writeFileSync(f, `<!doctype html><meta charset="utf-8">${fonts}<style>body{margin:0;background:#000}section{position:relative;width:1920px;height:1080px;overflow:hidden}x-icon{display:block;border:3px dashed currentColor;box-sizing:border-box}img:not([src]){background:#26272d}${css}.fragment{opacity:1!important;transform:none!important}</style>${s}`);
    const p = await b.newPage({ viewport: { width: 1920, height: 1080 } }); await p.goto(pathToFileURL(f).href, { waitUntil: 'load', timeout: 20000 }); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(3200);
    bad.push(...(await p.evaluate(() => {
      const r = [], t = e => (e.textContent || e.alt || e.tagName).trim().slice(0, 40);
      for (const e of document.querySelectorAll('section h1,section h2,section h3,section p,section div,section img')) {
        const q = e.getBoundingClientRect(); if (e.matches('.full') || !q.width) continue;
        if (q.left < -2 || q.top < -12 || q.right > 1922 || q.bottom > 1082) r.push(`off canvas: ${e.tagName.toLowerCase()} "${t(e)}"`);
        if (e.matches('h1,h2,h3,p') && e.scrollWidth > e.clientWidth + 2) r.push(`text wider than its box: "${t(e)}"`);
        if (e.matches('h1,h2') && !e.querySelector('br') && q.height > parseFloat(getComputedStyle(e).fontSize) * 2) r.push(`heading wraps: "${t(e)}"`);
        const box = e.closest('.b'); if (box && box !== e && e.matches('p') && q.bottom > box.getBoundingClientRect().bottom - 8) r.push(`tile overflows: "${t(e)}"`);
      } return r; })).map(x => id + ': ' + x));
    await p.screenshot({ path: path.join(out, id + '.png') }); await p.close(); fs.unlinkSync(f); done.push(id);
  };
  const q = [...want]; await Promise.all([...Array(6)].map(async () => { while (q.length) await one(q.shift()); }));
  for (let k = 0; k * 9 < want.length; k++) {
    const p = await b.newPage({ viewport: { width: 1920, height: 1160 } }), f = path.resolve(out, `.sheet.html`);
    fs.writeFileSync(f, `<body style="margin:0;background:#333;color:#fff;font:18px sans-serif;display:grid;grid-template-columns:repeat(3,1fr);align-content:start;gap:8px;padding:8px;box-sizing:border-box">${want.slice(k * 9, k * 9 + 9).map((i, j) => `<div><img src="${i}.png" style="width:100%;display:block">${k * 9 + j + 1} ${i}</div>`).join('')}`);
    await p.goto(pathToFileURL(f).href); await p.screenshot({ path: path.join(out, `sheet-${k + 1}.png`) }); await p.close(); fs.unlinkSync(f);
  }
  console.log(`${done.length} slides`); console.log(bad.join('\n') || 'layout: ok'); await b.close();
})().catch(e => { console.error(e.message); process.exit(1); });
