#!/usr/bin/env node
// Stivens.io studio-build tool. Node 18+, no dependencies.
//   node tools/studio.mjs check                  audit site/ before deploy
//   node tools/studio.mjs live https://domain     check the live site
//   node tools/studio.mjs lock                    verify Tier 1 hash registry
//   node tools/studio.mjs lock --update [files]   (re)register Tier 1 files — only with Stivo's yes
import { readFileSync, existsSync, readdirSync, statSync, writeFileSync } from 'node:fs';
import { join, dirname, relative, resolve, sep, posix } from 'node:path';
import { createHash } from 'node:crypto';
import { fileURLToPath } from 'node:url';

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const SITE = join(ROOT, 'site');
const LOCK = join(ROOT, 'tools', 'tier1.lock.json');
let fails = 0, warns = 0;
const fail = (where, msg) => { fails++; console.log(`FAIL  ${where}: ${msg}`); };
const warn = (where, msg) => { warns++; console.log(`WARN  ${where}: ${msg}`); };
const ok = (msg) => console.log(`ok    ${msg}`);
const toPosix = (p) => p.split(sep).join('/');

function walk(dir, out = []) {
  if (!existsSync(dir)) return out;
  for (const name of readdirSync(dir)) {
    const p = join(dir, name);
    if (statSync(p).isDirectory()) walk(p, out); else out.push(p);
  }
  return out;
}
const read = (p) => readFileSync(p, 'utf8');
const attr = (tag, name) => { const m = tag.match(new RegExp(`${name}\\s*=\\s*("([^"]*)"|'([^']*)')`, 'i')); return m ? (m[2] ?? m[3]) : null; };
const metaContent = (html, key, val) => {
  for (const t of html.match(/<meta\b[^>]*>/gi) || []) if ((attr(t, key) || '').toLowerCase() === val) return attr(t, 'content');
  return null;
};
const stripTags = (html) => html.replace(/<script[\s\S]*?<\/script>/gi, ' ').replace(/<style[\s\S]*?<\/style>/gi, ' ').replace(/<[^>]+>/g, ' ');

// Map a site path like "/services" or "/ht/" to a file in site/
function resolveSitePath(urlPath, fromFile) {
  let p = urlPath.split('#')[0].split('?')[0];
  if (!p) return fromFile; // pure anchor
  if (!p.startsWith('/')) p = posix.join('/' + toPosix(relative(SITE, dirname(fromFile))), p);
  p = decodeURIComponent(p);
  const candidates = p.endsWith('/') ? [p + 'index.html'] : [p, p + '.html', p + '/index.html'];
  for (const c of candidates) { const f = join(SITE, ...c.split('/').filter(Boolean)); if (existsSync(f) && statSync(f).isFile()) return f; }
  return null;
}

function creditOff() {
  const cm = join(ROOT, 'CLAUDE.md');
  return existsSync(cm) && /CREDIT:\s*off/i.test(read(cm));
}

function check() {
  if (!existsSync(SITE)) { fail('site/', 'folder missing — run Phase 1 setup'); return; }
  const files = walk(SITE);
  const pages = files.filter(f => f.endsWith('.html'));
  const rel = (f) => toPosix(relative(SITE, f));
  const skipCredit = creditOff();
  for (const need of ['index.html', '404.html', 'robots.txt', 'sitemap.xml', 'llms.txt']) if (!existsSync(join(SITE, need))) fail(need, 'missing');

  const indexable = [];
  for (const f of pages) {
    const where = rel(f), html = read(f), is404 = /(^|\/)404\.html$/.test(where);
    const title = (html.match(/<title>([\s\S]*?)<\/title>/i) || [])[1]?.trim();
    if (!title) fail(where, 'no <title>'); else if (title.length > 65) warn(where, `title is ${title.length} chars (aim ≤ 60)`);
    const desc = metaContent(html, 'name', 'description');
    if (!desc) fail(where, 'no meta description'); else if (desc.length > 160) warn(where, `description is ${desc.length} chars (aim ≤ 155)`);
    if (!/<html[^>]*\blang=/i.test(html)) fail(where, '<html> has no lang');
    if (!/name=["']viewport["']/i.test(html)) fail(where, 'no viewport meta');
    const h1s = (html.match(/<h1\b/gi) || []).length;
    if (h1s !== 1) fail(where, `${h1s} <h1> tags (need exactly 1)`);
    const noindex = /<meta[^>]+name=["']robots["'][^>]*noindex/i.test(html);
    if (!is404) {
      if (!/<link[^>]+rel=["']canonical["']/i.test(html)) fail(where, 'no canonical link');
      for (const og of ['og:title', 'og:description', 'og:image']) if (!metaContent(html, 'property', og)) fail(where, `no ${og}`);
      if (noindex) fail(where, 'has noindex — remove before launch');
      else indexable.push(where);
    }
    if (!skipCredit && !/stivens\.io/i.test(html.match(/<footer[\s\S]*<\/footer>/i)?.[0] || '')) fail(where, 'footer missing "Built by Stivens.io" credit');
    if (/href=["']tel:/i.test(html) && !/class=["'][^"']*\bcall-fab\b/i.test(html)) fail(where, 'has a phone number but no mobile call button (.call-fab)');

    // links + images
    for (const tag of html.match(/<(a|link|img|script|source)\b[^>]*>/gi) || []) {
      for (const a of ['href', 'src']) {
        const v = attr(tag, a); if (!v) continue;
        if (/^(https?:|mailto:|tel:|sms:|data:|javascript:|\/\/|#)/i.test(v) || v.includes('{{')) continue;
        if (a === 'href' && /^<a/i.test(tag) && /\.html(#|\?|$)/i.test(v)) fail(where, `links to "${v}" — use the clean URL without .html`);
        if (!resolveSitePath(v, f)) fail(where, `broken ${a}: ${v}`);
      }
      if (/^<img/i.test(tag)) {
        if (attr(tag, 'alt') === null) fail(where, `image without alt: ${attr(tag, 'src')}`);
        if (!attr(tag, 'width') || !attr(tag, 'height')) warn(where, `image without width/height: ${attr(tag, 'src')}`);
      }
    }
    for (const block of html.match(/<script[^>]+application\/ld\+json[^>]*>([\s\S]*?)<\/script>/gi) || []) {
      const json = block.replace(/^<script[^>]*>/i, '').replace(/<\/script>$/i, '');
      try { JSON.parse(json); } catch { fail(where, 'JSON-LD is not valid JSON'); }
    }
    const text = stripTags(html) + ' ' + (html.match(/(content|alt|value|href)=["'][^"']*["']/gi) || []).join(' ');
    if (/\{\{WEB3FORMS_ACCESS_KEY\}\}/.test(html)) fail(where, 'Web3Forms access key missing — get a free key at web3forms.com (use Stivo\'s email until handoff) and paste it in');
    const ph = (text.replace(/\{\{WEB3FORMS_ACCESS_KEY\}\}/g, '').match(/\{\{[^}]*\}?\}?|TODO|lorem ipsum/gi) || []).length;
    if (ph) fail(where, `${ph} placeholder(s) left ({{…}}, TODO or lorem)`);
  }

  // sitemap vs pages
  const smPath = join(SITE, 'sitemap.xml');
  if (existsSync(smPath)) {
    const locs = [...read(smPath).matchAll(/<loc>\s*([^<\s]+)\s*<\/loc>/g)].map(m => m[1]);
    const smPaths = new Set(locs.map(u => { try { return new URL(u.replace('{{domain}}', 'x.invalid')).pathname; } catch { return u; } }));
    for (const p of indexable) {
      const clean = '/' + p.replace(/index\.html$/, '').replace(/\.html$/, '');
      if (!smPaths.has(clean)) fail('sitemap.xml', `missing ${clean}`);
    }
    for (const p of smPaths) if (!resolveSitePath(p, join(SITE, 'index.html'))) fail('sitemap.xml', `lists ${p} but no page exists`);
    if (/\{\{/.test(read(smPath))) fail('sitemap.xml', 'domain placeholder still in sitemap');
  }
  const rb = join(SITE, 'robots.txt');
  if (existsSync(rb)) {
    const t = read(rb);
    if (!/^sitemap:/im.test(t)) fail('robots.txt', 'no Sitemap: line');
    if (/^disallow:\s*\/\s*$/im.test(t)) fail('robots.txt', 'blocks the whole site');
    if (/\{\{/.test(t)) fail('robots.txt', 'domain placeholder still there');
  }
  const ll = join(SITE, 'llms.txt'); if (existsSync(ll) && /\{\{|TODO/.test(read(ll))) fail('llms.txt', 'placeholders left');
  for (const f of files) if (/\.(jpe?g|png|webp|gif)$/i.test(f) && statSync(f).size > 300 * 1024) warn(rel(f), `${Math.round(statSync(f).size / 1024)} KB — compress to ≤ 200 KB`);
  if (/\{\{/.test(read(join(SITE, 'styles.css')))) fail('styles.css', 'brand color placeholder ({{…}}) still set');
  const wr = join(ROOT, 'wrangler.jsonc'); if (existsSync(wr) && /"name":\s*"\{\{/.test(read(wr))) fail('wrangler.jsonc', 'project name placeholder');
  ok(`${pages.length} pages checked`);
}

async function live(base) {
  if (!base) { console.log('usage: node tools/studio.mjs live https://domain.com'); process.exit(2); }
  const origin = new URL(base).origin, host = new URL(base).host;
  const get = (u, redirect = 'follow') => fetch(u, { redirect, headers: { 'user-agent': 'studio-build-check' } });
  let locs = [];
  try {
    const sm = await get(origin + '/sitemap.xml');
    if (sm.status !== 200) fail('sitemap.xml', `status ${sm.status}`);
    locs = [...(await sm.text()).matchAll(/<loc>\s*([^<\s]+)\s*<\/loc>/g)].map(m => origin + new URL(m[1]).pathname);
  } catch (e) { fail('sitemap.xml', e.message); }
  if (!locs.length) locs = [origin + '/'];
  for (const u of locs) {
    try {
      const r = await get(u, 'manual');
      if (r.status !== 200) fail(u, `status ${r.status}${r.headers.get('location') ? ' → ' + r.headers.get('location') : ''}`);
      else {
        const html = await r.text();
        if (!creditOff() && !/stivens\.io/i.test(html)) fail(u, 'credit not found in live HTML');
        if (/noindex/i.test(html.match(/<meta[^>]+robots[^>]*>/i)?.[0] || '')) fail(u, 'live page has noindex');
        ok(`${u} 200`);
      }
    } catch (e) { fail(u, e.message); }
  }
  const expectRedirect = async (from, to, label) => {
    try {
      const r = await get(from, 'manual'); const loc = r.headers.get('location') || '';
      const target = loc ? new URL(loc, from).href : '';
      if (![301, 302, 307, 308].includes(r.status) || !target.startsWith(to)) fail(label, `${from} → status ${r.status} ${target || '(no redirect)'} (expected redirect to ${to})`);
      else ok(`${label}: ${from} → ${target}`);
    } catch (e) { warn(label, `${from}: ${e.message}`); }
  };
  await expectRedirect(`http://${host}/`, `https://${host}`, 'https');
  if (!host.startsWith('www.') && !/^(localhost|[0-9.]+)(:\d+)?$/.test(host)) await expectRedirect(`https://www.${host}/`, `https://${host}`, 'www→apex');
  const sample = locs.map(u => new URL(u).pathname).find(p => p !== '/' && !p.endsWith('/'));
  if (sample) await expectRedirect(`${origin}${sample}.html`, `${origin}${sample}`, '.html→clean');
  for (const secret of ['/CLAUDE.md', '/tools/studio.mjs', '/content/README.txt', '/.git/config', '/wrangler.jsonc']) {
    try { const r = await get(origin + secret, 'manual'); if (r.status === 200) fail('privacy', `${secret} is publicly reachable — only site/ may be deployed`); }
    catch (e) { warn('privacy', `${secret}: ${e.message}`); }
  }
  ok('private project files not reachable');
  try {
    const r = await get(`${origin}/studio-check-${Date.now()}`, 'manual');
    if (r.status !== 404) fail('404', `junk URL returned ${r.status} (need a real 404)`); else ok('junk URL → 404');
  } catch (e) { fail('404', e.message); }
}

const norm = (buf) => buf.toString('utf8').replace(/\r\n/g, '\n'); // CRLF-safe for Windows checkouts
const hash = (f) => createHash('sha256').update(norm(readFileSync(f))).digest('hex');
function lock(args) {
  const reg = existsSync(LOCK) ? JSON.parse(read(LOCK)) : { note: 'Tier 1 registry — update only with Stivo\'s approval and a CLAUDE.md amendment', files: {} };
  if (args.includes('--update')) {
    const targets = args.filter(a => a !== '--update');
    const list = targets.length ? targets.map(t => toPosix(relative(ROOT, resolve(t)))) : Object.keys(reg.files);
    if (!list.length) { console.log('Nothing registered yet. Usage: lock --update site/index.html site/about.html …'); return; }
    for (const p of list) {
      const f = join(ROOT, p);
      if (!existsSync(f)) { fail(p, 'not found'); continue; }
      reg.files[p] = hash(f); ok(`registered ${p}`);
    }
    reg.updated = new Date().toISOString().slice(0, 10);
    writeFileSync(LOCK, JSON.stringify(reg, null, 2) + '\n');
    console.log('Registry written. Log this in CLAUDE.md §9 Amendments.');
    return;
  }
  const entries = Object.entries(reg.files);
  if (!entries.length) { ok('no Tier 1 files registered yet (normal before client approval)'); return; }
  for (const [p, h] of entries) {
    const f = join(ROOT, p);
    if (!existsSync(f)) fail(p, 'Tier 1 file is missing');
    else if (hash(f) !== h) fail(p, 'Tier 1 file changed since it was locked — stop and tell Stivo');
    else ok(`${p} unchanged`);
  }
}

const [cmd, ...rest] = process.argv.slice(2);
if (cmd === 'check') check();
else if (cmd === 'live') await live(rest[0]);
else if (cmd === 'lock') lock(rest);
else { console.log('usage: node tools/studio.mjs check | live <url> | lock [--update files…]'); process.exit(2); }
console.log(`\n${fails} FAIL, ${warns} WARN`);
process.exit(fails ? 1 : 0);
