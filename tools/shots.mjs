#!/usr/bin/env node
// Full-page screenshots of every page at 390, 360 and 1280 wide → qa/shots/
// First run in a project:  npm i -D playwright  &&  npx playwright install chromium
import { createServer } from 'node:http';
import { readFileSync, existsSync, statSync, mkdirSync, readdirSync } from 'node:fs';
import { join, dirname, resolve, extname, relative, sep } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const SITE = join(ROOT, 'site'), OUT = join(ROOT, 'qa', 'shots');
const WIDTHS = [390, 360, 1280];
const TYPES = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.webp': 'image/webp', '.txt': 'text/plain', '.xml': 'application/xml', '.ico': 'image/x-icon' };

let chromium;
try { ({ chromium } = await import('playwright')); }
catch { console.log('Playwright is not installed in this project. Run:\n  npm i -D playwright\n  npx playwright install chromium\nthen run this again.'); process.exit(2); }

// Tiny static server with the same clean-URL rules as the live hosts
const server = createServer((req, res) => {
  let p = decodeURIComponent(new URL(req.url, 'http://x').pathname);
  const tries = p.endsWith('/') ? [p + 'index.html'] : [p, p + '.html', p + '/index.html'];
  for (const t of tries) {
    const f = join(SITE, ...t.split('/').filter(Boolean));
    if (existsSync(f) && statSync(f).isFile()) { res.writeHead(200, { 'content-type': TYPES[extname(f)] || 'application/octet-stream' }); return res.end(readFileSync(f)); }
  }
  res.writeHead(404, { 'content-type': 'text/html' }); res.end(existsSync(join(SITE, '404.html')) ? readFileSync(join(SITE, '404.html')) : 'Not found');
});
await new Promise(r => server.listen(0, '127.0.0.1', r));
const base = `http://127.0.0.1:${server.address().port}`;

const walk = (d, o = []) => { for (const n of readdirSync(d)) { const p = join(d, n); statSync(p).isDirectory() ? walk(p, o) : p.endsWith('.html') && o.push(p); } return o; };
const pages = walk(SITE).map(f => '/' + relative(SITE, f).split(sep).join('/').replace(/index\.html$/, '').replace(/\.html$/, ''));
mkdirSync(OUT, { recursive: true });

const browser = await chromium.launch(process.env.STUDIO_CHROME ? { executablePath: process.env.STUDIO_CHROME } : {});
const problems = [];
for (const w of WIDTHS) {
  const page = await browser.newPage({ viewport: { width: w, height: 800 }, deviceScaleFactor: w < 500 ? 2 : 1, reducedMotion: 'reduce' });
  for (const path of pages) {
    await page.goto(base + path, { waitUntil: 'networkidle' });
    await page.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 600) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 60)); } window.scrollTo(0, 0); });
    const overflow = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
    if (overflow > 1) {
      const culprits = await page.evaluate(() => [...document.querySelectorAll('body *')]
        .filter(e => e.getBoundingClientRect().right > window.innerWidth + 1 && ![...e.children].some(c => c.getBoundingClientRect().right > window.innerWidth + 1))
        .slice(0, 3).map(e => e.tagName.toLowerCase() + (e.className ? '.' + String(e.className).split(' ')[0] : '')));
      problems.push(`${path} @${w}px: sideways scroll by ${overflow}px (widest: ${culprits.join(', ') || 'unknown'})`);
    }
    const name = (path === '/' ? 'home' : path.slice(1).replace(/\//g, '_')) + `-${w}.png`;
    await page.screenshot({ path: join(OUT, name), fullPage: true });
    console.log(`shot  ${name}`);
  }
  await page.close();
}
await browser.close(); server.close();
console.log(problems.length ? '\n' + problems.map(p => 'FAIL  ' + p).join('\n') : '\nNo sideways scroll at any width.');
console.log(`Screenshots in ${relative(ROOT, OUT)} — open and look at every one.`);
process.exit(problems.length ? 1 : 0);
