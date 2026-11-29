// Genera cv-ruben-romero.pdf (y PNG de vista previa) a partir de cv-ruben-romero.html
// Uso: cd cv && npm install && npm run build
import { fileURLToPath, pathToFileURL } from 'node:url';
import path from 'node:path';
import fs from 'node:fs';
import zlib from 'node:zlib';
import { execSync } from 'node:child_process';
import chromium from '@sparticuz/chromium';
import puppeteer from 'puppeteer-core';

const dir = path.dirname(fileURLToPath(import.meta.url));
const html = path.join(dir, 'cv-ruben-romero.html');
const out = path.join(dir, 'CV-Ruben-Romero-Ramos-2026.pdf');
const preview = process.argv.includes('--preview');

// Librerías que el Chromium de @sparticuz necesita fuera de AWS Lambda (libnss3, libnspr4...)
const libDir = '/tmp/cv-chromium-libs';
if (!fs.existsSync(path.join(libDir, 'lib', 'libnspr4.so'))) {
  fs.mkdirSync(libDir, { recursive: true });
  const br = path.join(dir, 'node_modules/@sparticuz/chromium/bin/al2023.tar.br');
  fs.writeFileSync(path.join(libDir, 'al.tar'), zlib.brotliDecompressSync(fs.readFileSync(br)));
  execSync(`tar -xf al.tar`, { cwd: libDir });
}
const env = { ...process.env, LD_LIBRARY_PATH: path.join(libDir, 'lib') };

const browser = await puppeteer.launch({
  executablePath: chromium.executablePath ? await chromium.executablePath() : undefined,
  args: [...chromium.args, '--allow-file-access-from-files', '--font-render-hinting=none'],
  headless: true,
  env,
});
const page = await browser.newPage();
await page.goto(pathToFileURL(html).href, { waitUntil: 'networkidle0' });
await page.evaluate(() => document.fonts.ready);
await page.waitForFunction(() => window.__paged === true);

// Comprobación: ninguna página debe desbordarse
const overflow = await page.evaluate(() =>
  [...document.querySelectorAll('.page')].map((p, i) => {
    const r = p.getBoundingClientRect();
    const cols = [...p.querySelectorAll('aside, main .flow')];
    return cols.map(c => {
      const last = (c.classList.contains('flow') ? c : c.lastElementChild)?.getBoundingClientRect();
      return { page: i + 1, col: c.tagName, freeMm: last ? +(((r.bottom - 11 * 3.7795) - last.bottom) / 3.7795).toFixed(1) : null };
    });
  }).flat()
);
console.table(overflow);
const leftover = await page.evaluate(() => document.getElementById('source').children.length);
if (leftover) console.warn('AVISO: bloques sin colocar:', leftover);

await page.emulateMediaType('print');
await page.pdf({ path: out, format: 'A4', printBackground: true, preferCSSPageSize: true });
console.log('PDF ->', out);

if (preview) {
  await page.setViewport({ width: 794, height: 1123, deviceScaleFactor: 1.6 });
  const pages = await page.$$('.page');
  fs.rmSync(path.join(dir, '.preview'), { recursive: true, force: true });
  fs.mkdirSync(path.join(dir, '.preview'), { recursive: true });
  for (let i = 0; i < pages.length; i++) {
    await pages[i].screenshot({ path: path.join(dir, '.preview', `p${i + 1}.png`) });
  }
  console.log('Previews -> .preview/');
}
await browser.close();
