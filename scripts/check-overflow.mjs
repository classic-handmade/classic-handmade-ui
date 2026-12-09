#!/usr/bin/env node
// Opens every examples/*/after.html at phone widths and fails if a page scrolls sideways.
//   npm install --no-save playwright && npx playwright install chromium
//   node scripts/check-overflow.mjs
import { chromium } from 'playwright';
import { readdirSync, existsSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { pathToFileURL } from 'node:url';

const examples = resolve(process.argv[2] ?? join(import.meta.dirname, '..', 'examples'));
const widths = [360, 390];

const pages = readdirSync(examples, { withFileTypes: true })
  .filter((entry) => entry.isDirectory())
  .map((entry) => join(examples, entry.name, 'after.html'))
  .filter((file) => existsSync(file));

const browser = await chromium.launch();
const problems = [];

for (const width of widths) {
  const page = await browser.newPage({ viewport: { width, height: 800 } });
  for (const file of pages) {
    await page.goto(pathToFileURL(file).href);
    const extra = await page.evaluate(
      () => document.documentElement.scrollWidth - document.documentElement.clientWidth,
    );
    if (extra > 0) {
      problems.push(`${file}: ${extra}px wider than the screen at ${width}px`);
    }
  }
  await page.close();
}

await browser.close();
problems.forEach((problem) => console.log(problem));
console.log(`${pages.length} pages at ${widths.join(' and ')}px, ${problems.length} problem(s)`);
process.exit(problems.length ? 1 : 0);
