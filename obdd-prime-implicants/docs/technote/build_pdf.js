// Build note.pdf from note.html with headless Chromium (Playwright).
// MathJax is loaded from the CDN URL in note.html; if MATHJAX_JS points to a local
// tex-svg.js (e.g. from `npm install mathjax@3`), that file is served instead.
// Usage: node build_pdf.js [out.pdf]
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
(async () => {
  const out = process.argv[2] || path.join(__dirname, 'note.pdf');
  const browser = await chromium.launch();
  const page = await browser.newPage();
  const local = process.env.MATHJAX_JS;
  if (local) {
    await page.route('**/mathjax@3/es5/tex-svg.js', r =>
      r.fulfill({ body: fs.readFileSync(local), contentType: 'application/javascript' }));
  }
  await page.goto('file://' + path.join(__dirname, 'note.html'));
  await page.waitForFunction(() => window.MathJax && MathJax.startup && MathJax.startup.promise);
  await page.evaluate(() => MathJax.startup.promise);
  const errs = await page.evaluate(() => document.querySelectorAll('mjx-merror, [data-mjx-error]').length);
  if (errs) console.error('MathJax errors:', errs);
  await page.pdf({ path: out, format: 'A4', printBackground: true, preferCSSPageSize: true });
  await browser.close();
  console.log('wrote', out);
})();
