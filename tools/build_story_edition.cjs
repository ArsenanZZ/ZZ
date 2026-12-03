// Builds the "唠嗑版" edition of Chinese race stories.
//
//   node tools/build_story_edition.cjs            build every source
//   node tools/build_story_edition.cjs <slug>     build one
//
// Source: tools/story-edition/<slug>.txt. Output: <original folder>/<slug>-story.html.
// The original article stays as written; it only gains a "唠嗑版" link in its top bar.
// Photos, captions and credits are copied verbatim from the original. @12 or @12-15 places
// figures by their order in the original, @..15 places everything up to 15 not placed yet, and
// every figure must be placed exactly once.
const fs = require('fs');
const path = require('path');

const ROOT = path.resolve(__dirname, '..');
const SRC = path.join(__dirname, 'story-edition');
const only = process.argv[2];

const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const must = (cond, msg) => { if (!cond) throw new Error(msg); };
const swap = (html, re, value, what) => {
  must(re.test(html), 'template is missing ' + what);
  return html.replace(re, () => value);
};

function build(slug) {
  const raw = fs.readFileSync(path.join(SRC, slug + '.txt'), 'utf8').replace(/\r/g, '');
  const cut = raw.indexOf('\n---\n');
  must(cut > 0, 'no --- after the header');
  const meta = Object.fromEntries(raw.slice(0, cut).split('\n').filter(Boolean).map(l => {
    const i = l.indexOf(':'); return [l.slice(0, i).trim(), l.slice(i + 1).trim()];
  }));
  for (const k of ['page', 'title', 'intro', 'figures']) must(meta[k], 'header needs ' + k);

  const pagePath = path.join(ROOT, meta.page);
  let page = fs.readFileSync(pagePath, 'utf8');
  const pageUrl = '/' + meta.page.replace(/\\/g, '/');
  const outRel = path.posix.join(path.posix.dirname(meta.page), slug + '-story.html');

  const mainAt = page.indexOf('<main');
  const firstChapter = page.indexOf('<header class="chapter"', mainAt);
  const endingAt = page.indexOf('<footer class="ending"', firstChapter);
  must(mainAt > 0 && firstChapter > 0 && endingAt > 0, 'unexpected article structure');

  const figures = page.slice(mainAt, endingAt).match(/<figure[\s\S]*?<\/figure>/g);
  const headCount = (page.slice(mainAt, firstChapter).match(/<figure/g) || []).length;
  must(figures.length === Number(meta.figures),
    `original now has ${figures.length} figures, source was written for ${meta.figures}`);

  const proseTag = (page.match(/<p class="prose"[^>]*>/) || ['<p class="prose">'])[0];
  const label0 = (page.slice(firstChapter).match(/chapter-label">([^<]*)</) || [])[1] || '';
  const used = new Map();
  let chapter = 0, tone = 0;
  const body = raw.slice(cut + 5).split('\n').map(l => l.trim()).filter(Boolean).map(line => {
    if (line.startsWith('# ')) {
      const parts = line.slice(2).split('|').map(s => s.trim());
      const h2 = parts.pop();
      return `<header class="chapter"><span class="chapter-number">${String(++chapter).padStart(2, '0')}</span>` +
        `<p class="chapter-label">${esc(parts[0] || label0)}</p><h2>${esc(h2)}</h2></header>`;
    }
    if (line.startsWith('@')) {
      const out = [];
      for (const part of line.slice(1).split(',')) {
        if (part.trim().startsWith('..')) {
          const to = Number(part.trim().slice(2));
          must(to > headCount && to <= figures.length, 'bad figure reference ' + line);
          for (let n = headCount + 1; n <= to; n++) if (!used.has(n)) { used.set(n, 1); out.push(figures[n - 1]); }
          must(out.length, 'nothing left to place for ' + line);
          continue;
        }
        const [a, b = a] = part.trim().split('-').map(Number);
        must(a > headCount && b >= a && b <= figures.length, 'bad figure reference ' + line);
        for (let n = a; n <= b; n++) {
          must(!used.has(n), `figure ${n} placed twice`);
          used.set(n, 1); out.push(figures[n - 1]);
        }
      }
      return out.join('\n');
    }
    return proseTag + esc(line).replace(/\*\*(.+?)\*\*/g, (m, t) => {
      const n = tone++ % 4;
      return `<strong data-cn-tone="${n}" data-cn-emphasis="${n % 2 ? 'bold' : 'underline'}">${t}</strong>`;
    }) + '</p>';
  });
  const missing = [];
  for (let n = headCount + 1; n <= figures.length; n++) if (!used.has(n)) missing.push(n);
  must(!missing.length, 'figures not placed: ' + missing.join(', '));

  let head = page.slice(0, firstChapter);
  let ending = page.slice(endingAt);
  head = swap(head, /<title>[\s\S]*?<\/title>/, `<title>${esc(meta.title)}</title>`, 'title');
  head = swap(head, /<h1>[\s\S]*?<\/h1>/, `<h1>${esc(meta.title)}</h1>`, 'h1');
  head = swap(head, /<section class="intro">[\s\S]*?<\/section>/,
    `<section class="intro"><p>${esc(meta.intro)}</p></section>`, 'intro');
  const attr = s => esc(s).replace(/"/g, '&quot;');
  head = head.replace(/<(meta|link)\b[^>]*>/g, tag => {
    const set = (name, v) => tag.replace(new RegExp(`\\b${name}="[^"]*"`), () => `${name}="${attr(v)}"`);
    if (/"(og:)?description"/.test(tag)) return set('content', meta.intro);
    if (/"og:title"/.test(tag)) return set('content', meta.title);
    if (/"og:url"/.test(tag)) return set('content', 'https://zhennanzhang.com/' + outRel);
    if (/"canonical"/.test(tag)) return set('href', 'https://zhennanzhang.com/' + outRel);
    return tag;
  });
  head = head.replace(/<a [^>]*data-story-edition[^>]*>[^<]*<\/a>/g, '');
  const bar = head.match(/<nav class="copy-tools"[^>]*>([\s\S]*?)(<button[\s\S]*?<\/nav>)/);
  must(bar, 'unexpected top bar');
  const links = bar[1].replace(/<span>([^<]*)<\/span>/, (m, t) => `<a href="${pageUrl}" style="color:inherit">${t}</a>`) +
    (bar[1].includes('<span>') || bar[1].includes(pageUrl) ? '' : `<a href="${pageUrl}" style="color:inherit">摄影杂志版</a>`);
  head = head.replace(bar[0], () => `<nav class="copy-tools">${links}<span>唠嗑版</span>${bar[2]}`);
  // The reference list belongs to the original article and stays there; keep only how a time was recorded.
  ending = ending.replace(/\s*<(p|div|section|aside) class="source-note"[^>]*>[\s\S]*?<\/\1>/g, note => {
    const kept = note.match(/[^。<>]*个人轨迹记录[^。<>]*。/);
    return kept ? `\n<p class="source-note">${kept[0]}</p>` : '';
  });
  if (meta.closing) ending = ending.replace(/<h2>[^<]*<\/h2>/, `<h2>${esc(meta.closing)}</h2>`);
  fs.writeFileSync(path.join(ROOT, outRel), head + body.join('\n') + '\n' + ending);

  // One link in the original's top bar; nothing else in that file changes.
  const link = `<a href="/${outRel}" data-story-edition style="color:inherit">唠嗑版</a>`;
  const clean = page.replace(/<a [^>]*data-story-edition[^>]*>[^<]*<\/a>/g, '');
  const linked = swap(clean, /(<nav class="copy-tools"[^>]*>[\s\S]*?)(?=<button)/,
    clean.match(/<nav class="copy-tools"[^>]*>[\s\S]*?(?=<button)/)[0] + link, 'nav');
  if (linked !== page) fs.writeFileSync(pagePath, linked);

  const chars = body.filter(b => b.startsWith('<p')).join('').replace(/<[^>]+>/g, '').length;
  console.log(`${outRel}  chapters=${chapter} figures=${used.size + headCount}/${figures.length} prose=${chars}`);
}

let failed = 0;
for (const f of fs.readdirSync(SRC).filter(f => f.endsWith('.txt')).sort()) {
  const slug = f.slice(0, -4);
  if (only && slug !== only) continue;
  try { build(slug); } catch (e) { failed++; console.error(`${slug}: ${e.message}`); }
}
process.exit(failed ? 1 : 0);
