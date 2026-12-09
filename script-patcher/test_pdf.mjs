import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { assetPath, prepareDocument } from './render-pdfs.mjs';
import { chromium } from 'playwright';

for (const url of [
  'https://course.invalid/WA1%20-%20Uvod/slika.png',
  'https://raw.githubusercontent.com/lukablaskovic/FIPU-RS/main/WA1%20-%20Uvod/slika.png?v=1',
  'https://raw.githubusercontent.com/lukablaskovic/FIPU-RS/refs/heads/main/WA1%20-%20Uvod/slika.png',
  'https://github.com/lukablaskovic/FIPU-RS/blob/main/WA1%20-%20Uvod/slika.png?raw=true',
]) assert.equal(assetPath(url), 'WA1 - Uvod/slika.png');
assert.equal(assetPath('https://raw.githubusercontent.com/other/repo/main/image.png'), null);
assert.equal(assetPath('https://example.com/image.png'), null);
assert.equal(assetPath('https://course.invalid/posluz%CC%8Citelj.png'), 'poslužitelj.png');
const html = execFileSync('pandoc', ['--from=markdown+autolink_bare_uris+hard_line_breaks+gfm_auto_identifiers', '--to=html5'], {
  input: '# 1. Uvod\n\nAsistent\nUstanova\n\n<details>\n<summary>Primjer</summary>\n\n```js\nconsole.log("čćžšđ");\n```\n\n</details>', encoding: 'utf8',
});
assert.match(html, /id="1-uvod"/);
assert.match(html, /Asistent<br\s*\/>\s*Ustanova/);
assert.match(html, /<details>/);
assert.match(html, /čćžšđ/);
assert.doesNotMatch(html, /```/);
const browser = await chromium.launch();
try {
  const page = await browser.newPage({ javaScriptEnabled: false });
  await page.setContent(`
    <base href="https://course.invalid/RS5%20-%20Primjeri/">
    <a href="#vježba-">Vježba 🍕</a><h2 id="vježba-pizza">Vježba 🍕</h2>
    <details><summary>Primjer</summary>Rješenje</details>
    <a href="examples/2.3.1">Mapa</a><a href="examples/2.3.1/http_rute.py">Kod</a>
  `);
  await page.evaluate(prepareDocument, ['RS5 - Primjeri/examples/2.3.1/http_rute.py']);
  assert.equal(await page.locator('a[href^="#"]').getAttribute('href'), '#vježba-pizza');
  assert.equal(await page.locator('details').getAttribute('open'), '');
  const repo = 'https://github.com/lukablaskovic/FIPU-RS';
  assert.equal(await page.getByText('Mapa').getAttribute('href'), `${repo}/tree/main/RS5%20-%20Primjeri/examples/2.3.1`);
  assert.equal(await page.getByText('Kod').getAttribute('href'), `${repo}/blob/main/RS5%20-%20Primjeri/examples/2.3.1/http_rute.py`);
} finally {
  await browser.close();
}
console.log('PDF asset checks passed.');
