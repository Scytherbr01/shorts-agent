// Usage:
//   node render.mjs <projectDir> stills            -> <projectDir>/storyboard/shot_XXX.jpg + storyboard.jpg
//   node render.mjs <projectDir> still <seconds>    -> <projectDir>/still.jpg
//   node render.mjs <projectDir> video [--fps 30] [--from s] [--to s] [--part name]
// projectDir must contain story.json and words.json (and voiceover audio for the final mux).
import http from 'http';
import fs from 'fs';
import path from 'path';
import { spawn, execFileSync } from 'child_process';
import { fileURLToPath } from 'url';
import puppeteer from 'puppeteer-core';

const SKILL = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const [, , projArg, mode = 'stills', ...rest] = process.argv;
const PROJ = path.resolve(projArg);
const opt = (k, d) => { const i = rest.indexOf('--' + k); return i >= 0 ? rest[i + 1] : d; };
const W = +opt('w', 720), H = +opt('h', 1280), FPS = +opt('fps', 30);

const types = { '.js': 'text/javascript', '.mjs': 'text/javascript', '.html': 'text/html', '.json': 'application/json', '.woff2': 'font/woff2' };
const server = http.createServer((req, res) => {
  const u = decodeURIComponent(req.url.split('?')[0]);
  const f = u.startsWith('/proj/') ? path.join(PROJ, u.slice(6)) : path.join(SKILL, u);
  fs.readFile(f, (e, d) => { if (e) { res.writeHead(404); res.end(); return; } res.writeHead(200, { 'Content-Type': types[path.extname(f)] || 'application/octet-stream' }); res.end(d); });
});
await new Promise(r => server.listen(0, '127.0.0.1', r));
const port = server.address().port;

const chrome = process.env.CHROME || ['/usr/bin/google-chrome', '/usr/bin/chromium', '/usr/bin/chromium-browser', '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'].find(p => fs.existsSync(p));
const browser = await puppeteer.launch({
  executablePath: chrome, headless: 'new',
  args: ['--no-sandbox', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', `--window-size=${W},${H}`],
});
const page = await browser.newPage();
page.on('console', m => { if (m.type() === 'error') console.error('[page]', m.text()); });
page.on('pageerror', e => console.error('[page error]', e.message));
await page.setViewport({ width: W, height: H });
await page.goto(`http://127.0.0.1:${port}/renderer/index.html`);
await page.waitForFunction('window.ready === true');
const info = await page.evaluate(c => window.init(c), { story: '/proj/story.json', words: '/proj/words.json', width: W, height: H, shadows: opt('shadows', '1') !== '0' });
console.log(`duration ${info.duration.toFixed(2)}s, ${info.shots.length} shots`);

const frame = async (t, o = {}) => Buffer.from(await page.evaluate((t, o) => window.renderAt(t, o), t, o), 'base64');

if (mode === 'stills') {
  const dir = path.join(PROJ, 'storyboard'); fs.mkdirSync(dir, { recursive: true });
  for (const f of fs.readdirSync(dir)) fs.unlinkSync(path.join(dir, f));
  let n = 0;
  for (const s of info.shots) {
    const t = s.start + Math.min(0.6 * (s.end - s.start), 1.6);
    fs.writeFileSync(path.join(dir, `shot_${String(n).padStart(3, '0')}.jpg`), await frame(t, { label: `#${s.idx} ${t.toFixed(1)}s`, q: 0.8 }));
    n++;
  }
  const cols = 6, rows = Math.ceil(n / cols);
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', path.join(dir, 'shot_%03d.jpg'), '-vf', `scale=240:-1,tile=${cols}x${rows}:padding=4:color=black`, '-frames:v', '1', path.join(PROJ, 'storyboard.jpg')]);
  console.log('storyboard ->', path.join(PROJ, 'storyboard.jpg'));
} else if (mode === 'still') {
  fs.writeFileSync(path.join(PROJ, opt('out', 'still.jpg')), await frame(parseFloat(rest[0])));
} else if (mode === 'video') {
  const from = +opt('from', 0), to = Math.min(+opt('to', info.duration), info.duration);
  const part = opt('part', 'silent');
  const outFile = path.join(PROJ, `${part}.mp4`);
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-c:v', 'mjpeg', '-framerate', String(FPS), '-i', '-',
    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', outFile], { stdio: ['pipe', 'inherit', 'inherit'] });
  const N = Math.round((to - from) * FPS); const t0 = Date.now();
  for (let i = 0; i < N; i++) {
    const buf = await frame(from + i / FPS);
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (i % 60 === 0) { const el = (Date.now() - t0) / 1000; console.log(`${part}: frame ${i}/${N}  ${(i / Math.max(el, 0.01)).toFixed(1)} fps`); }
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r));
  const hits = await page.evaluate(() => window.coinHits || []);
  fs.writeFileSync(path.join(PROJ, 'sfx_times.json'), JSON.stringify(hits));
  console.log('video ->', outFile);
}
await browser.close(); server.close();
