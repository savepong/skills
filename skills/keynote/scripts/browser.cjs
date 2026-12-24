// Finds playwright-core and a Chromium already on this machine. Override with PLAYWRIGHT_CORE and CHROME.
const fs = require('fs'), os = require('os'), path = require('path');
const ls = d => { try { return fs.readdirSync(d).map(f => path.join(d, f)); } catch { return []; } };
function lib() {
  const c = [process.env.PLAYWRIGHT_CORE, ...['playwright-core', 'playwright'].flatMap(m => [path.join(process.cwd(), 'node_modules', m), ...ls(path.join(os.homedir(), '.npm/_npx')).map(d => path.join(d, 'node_modules', m))])].filter(Boolean);
  for (const m of c) if (fs.existsSync(m)) return require(m);
  throw Error('playwright-core not found. Run once: npx -y playwright install chromium-headless-shell');
}
function exe() {
  if (process.env.CHROME) return process.env.CHROME;
  const roots = [path.join(os.homedir(), 'Library/Caches/ms-playwright'), path.join(os.homedir(), '.cache/ms-playwright')];
  for (const dir of roots.flatMap(ls).filter(d => /chromium/.test(d)).sort().reverse()) for (const sub of ls(dir)) for (const n of ['chrome-headless-shell', 'headless_shell', 'chrome']) { const p = path.join(sub, n); if (fs.existsSync(p) && fs.statSync(p).isFile()) return p; }
  const mac = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'; if (fs.existsSync(mac)) return mac;
  throw Error('no Chromium found: set CHROME to its path');
}
exports.launch = (args = []) => lib().chromium.launch({ executablePath: exe(), args: ['--force-color-profile=srgb', ...args] });
