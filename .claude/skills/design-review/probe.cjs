// Readability probe for the design-review skill (21 Nov 2026).
// Measures a built or served site against the checks in SKILL.md section 8,
// which were distilled from Impeccable (Apache-2.0) and Hallmark (MIT): no code
// is copied from either. It reports; it never edits, and it is not a CI check.
//
//   node .claude/skills/design-review/probe.cjs http://localhost:8241 / /domain/d01/ /method/reading/
//
// Every finding is a reason to look, not a verdict: re-measure on the page
// before reporting it (CLAUDE.md habit 2). Known blind spot: text over an
// image, or over a background drawn by a pseudo-element, is judged against the
// nearest solid background of an ancestor.
const { chromium } = require('playwright');

const [base, ...paths] = process.argv.slice(2);
if (!base || !paths.length) {
  console.error('usage: node probe.cjs <base-url> <path> [<path> ...]');
  process.exit(2);
}

(async () => {
  const browser = await chromium.launch();
  for (const [w, h, tag] of [[1440, 900, 'desktop'], [390, 844, 'phone']]) {
    for (const path of paths) {
      const ctx = await browser.newContext({ viewport: { width: w, height: h } });
      const page = await ctx.newPage();
      const errors = [];
      page.on('pageerror', e => errors.push(e.message));
      const res = await page.goto(base + path, { waitUntil: 'load' });
      if (!res || res.status() !== 200) { console.log(`## ${tag} ${path}: status ${res && res.status()}`); await ctx.close(); continue; }
      await page.evaluate(() => document.querySelectorAll('details').forEach(d => { d.open = true; }));
      const f = await page.evaluate(() => {
        const out = { contrast: [], sentenceTooSmall: [], labelTooSmall: [], charsPerLine: [], loneWord: [], crowdedHeading: [], skippedHeading: [], navWraps: [], sidewaysScroll: false };
        const shown = e => { const s = getComputedStyle(e); const r = e.getBoundingClientRect(); return s.visibility !== 'hidden' && s.display !== 'none' && r.width > 1 && r.height > 1 && !e.closest('.sr-only,[aria-hidden="true"],svg'); };
        const ownText = e => [...e.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join('').trim();
        // Colours: rgb(), rgba() and color(srgb ...), with alpha blended over the backdrop.
        const parse = c => {
          let m = c.match(/^rgba?\(([^)]+)\)/);
          if (m) { const v = m[1].split(/[ ,\/]+/).filter(Boolean).map(Number); return { r: v[0] / 255, g: v[1] / 255, b: v[2] / 255, a: v[3] === undefined ? 1 : v[3] }; }
          m = c.match(/^color\(srgb ([^)]+)\)/);
          if (m) { const v = m[1].split(/[ \/]+/).filter(Boolean).map(Number); return { r: v[0], g: v[1], b: v[2], a: v[3] === undefined ? 1 : v[3] }; }
          return null;
        };
        const blend = (fg, bg) => ({ r: fg.r * fg.a + bg.r * (1 - fg.a), g: fg.g * fg.a + bg.g * (1 - fg.a), b: fg.b * fg.a + bg.b * (1 - fg.a), a: 1 });
        const lum = c => { const t = x => x <= 0.03928 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4); return 0.2126 * t(c.r) + 0.7152 * t(c.g) + 0.0722 * t(c.b); };
        const backdrop = e => {
          const layers = [];
          for (let x = e; x; x = x.parentElement) { const c = parse(getComputedStyle(x).backgroundColor); if (c && c.a > 0) { layers.push(c); if (c.a >= 0.99) break; } }
          let bg = { r: 1, g: 1, b: 1, a: 1 };
          for (let i = layers.length - 1; i >= 0; i--) bg = blend(layers[i], bg);
          return bg;
        };
        const seen = new Set();
        const once = (k, list, msg, cap = 12) => { if (!seen.has(k) && list.length < cap) { seen.add(k); list.push(msg); } };
        for (const e of document.querySelectorAll('body *')) {
          if (!shown(e)) continue;
          const t = ownText(e); if (t.length < 2) continue;
          const s = getComputedStyle(e); const size = parseFloat(s.fontSize);
          const key = e.tagName.toLowerCase() + (typeof e.className === 'string' && e.className ? '.' + e.className.trim().split(/\s+/)[0] : '');
          const fg = parse(s.color);
          if (fg) {
            const bg = backdrop(e); const L1 = lum(blend(fg, bg)), L2 = lum(bg);
            const ratio = (Math.max(L1, L2) + 0.05) / (Math.min(L1, L2) + 0.05);
            const large = size >= 24 || (size >= 18.66 && +s.fontWeight >= 700);
            if (ratio < (large ? 3 : 4.5)) once('c' + key, out.contrast, `${key} ${ratio.toFixed(2)}:1 at ${size}px "${t.slice(0, 40)}"`);
          }
          // A sentence: eight words or more, or ending in a full stop, and not set as a label (capitals, tracked).
          const words = t.split(/\s+/).length;
          const sentence = s.textTransform !== 'uppercase' && (words >= 8 || (/[.?!]$/.test(t) && words >= 4));
          if (sentence && size < 13) once('s' + key, out.sentenceTooSmall, `${key} ${size}px "${t.slice(0, 50)}"`);
          if (!sentence && size < 11) once('l' + key, out.labelTooSmall, `${key} ${size}px "${t.slice(0, 30)}"`);
        }
        // Real characters per line, counted on the rendered lines (never width / ch).
        const lineCounts = el => { const rg = document.createRange(); const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT); const lines = {}; let n;
          while ((n = w.nextNode())) for (let i = 0; i < n.length; i++) { rg.setStart(n, i); rg.setEnd(n, i + 1); const r = rg.getBoundingClientRect(); if (!r.height) continue; const k = Math.round(r.top / 4); lines[k] = (lines[k] || 0) + 1; }
          return Object.values(lines); };
        const prose = [...document.querySelectorAll('main p, main li, main dd')].filter(e => shown(e) && e.textContent.length > 250).slice(0, 6);
        for (const p of prose) { const c = lineCounts(p); c.pop(); if (c.length) out.charsPerLine.push(Math.round(c.reduce((a, b) => a + b, 0) / c.length)); }
        // A single word alone on the last line of a paragraph.
        for (const p of document.querySelectorAll('main p')) {
          if (!shown(p) || [...p.children].some(c => !/^(A|EM|STRONG|B|I|CODE|SPAN|TIME|ABBR)$/.test(c.tagName) || getComputedStyle(c).display !== 'inline')) continue; const c = lineCounts(p); if (c.length < 2) continue;
          const last = c[c.length - 1]; const word = p.textContent.trim().split(/\s+/).pop();
          if (last <= word.length + 1 && out.loneWord.length < 12) out.loneWord.push(`"…${p.textContent.trim().slice(-40)}"`);
        }
        // Headings in order, and nearer their own content than the block above.
        let prev = 0;
        for (const hd of document.querySelectorAll('h1,h2,h3,h4,h5,h6')) {
          if (!shown(hd)) continue; const L = +hd.tagName[1];
          if (prev && L > prev + 1) out.skippedHeading.push(`h${prev} then ${hd.tagName.toLowerCase()} "${hd.textContent.trim().slice(0, 40)}"`);
          prev = L;
          if (L < 2 || L > 4) continue;
          let a = hd.previousElementSibling; while (a && !shown(a)) a = a.previousElementSibling;
          let b = hd.nextElementSibling; while (b && !shown(b)) b = b.nextElementSibling;
          if (!a || !b) continue; const r = hd.getBoundingClientRect();
          const above = r.top - a.getBoundingClientRect().bottom, below = b.getBoundingClientRect().top - r.bottom;
          if (above < below * 0.75 && below - above >= 12) out.crowdedHeading.push(`${hd.tagName.toLowerCase()} above ${Math.round(above)}px, below ${Math.round(below)}px "${hd.textContent.trim().slice(0, 40)}"`);
        }
        // Navigation links and buttons should not wrap.
        for (const a of document.querySelectorAll('.site-header nav a, nav.breadcrumb a, button')) {
          if (!shown(a)) continue; const c = lineCounts(a); if (c.length > 1) once('n' + a.textContent, out.navWraps, `"${a.textContent.trim().slice(0, 40)}"`);
        }
        const de = document.documentElement; window.scrollTo(400, 0); out.sidewaysScroll = de.scrollWidth > de.clientWidth + 1 && window.scrollX > 0; window.scrollTo(0, 0);
        return out;
      });
      console.log(`## ${tag} ${path}${f.sidewaysScroll ? '  SIDEWAYS SCROLL' : ''}${errors.length ? '  SCRIPT ERRORS: ' + errors.join(' | ') : ''}`);
      if (f.charsPerLine.length) console.log(`   characters per line: ${f.charsPerLine.join(', ')}`);
      for (const k of ['contrast', 'sentenceTooSmall', 'labelTooSmall', 'crowdedHeading', 'skippedHeading', 'loneWord', 'navWraps']) {
        if (f[k].length) console.log(`   ${k} (${f[k].length}): ${f[k].slice(0, 5).join(' ; ')}`);
      }
      await ctx.close();
    }
  }
  await browser.close();
})();
