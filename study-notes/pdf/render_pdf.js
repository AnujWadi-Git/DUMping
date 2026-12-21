// Render notes.html to Study-Notes.pdf and report any page whose content overflows.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const dir = __dirname;
  const out = process.argv[2] || path.join(dir, 'Study-Notes.pdf');
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + path.join(dir, process.argv[3] || 'notes.html'), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  const report = await p.evaluate(() => [...document.querySelectorAll('.page')].map((pg, i) => {
    const inner = pg.querySelector('.inner');
    const foot = pg.querySelector('.foot').getBoundingClientRect().top;
    // lowest descendant bottom in the inner area
    let low = 0;
    inner.querySelectorAll('*').forEach(e => { low = Math.max(low, e.getBoundingClientRect().bottom - pg.getBoundingClientRect().top); });
    const room = foot - pg.getBoundingClientRect().top - low;      // px of free space above footer
    return { page: i + 1, freePx: Math.round(room), fonts: document.fonts.size };
  }));
  const bad = report.filter(r => r.freePx < 6);
  console.log(report.map(r => `p${r.page}:${r.freePx}`).join('  '));
  console.log(bad.length ? 'OVERFLOW/TIGHT on pages: ' + bad.map(r => r.page).join(',') : 'all pages fit');
  await p.pdf({ path: out, width: '210mm', height: '297mm', printBackground: true, margin: { top: 0, right: 0, bottom: 0, left: 0 } });
  await b.close();
})();
