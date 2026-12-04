import { createRequire } from 'node:module';
import { mkdtempSync, writeFileSync, readFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { describe, expect, it } from 'vitest';

const require_ = createRequire(import.meta.url);
const { injectSearch } = require_('../../scripts/inject-search.js');

const CSS = '/pagefind/pagefind-component-ui.css';
const MODAL = '<pagefind-modal';

/** @param {string} body */
function fixture(body) {
  return `<!DOCTYPE html><html lang="it"><head><title>t</title>${body}</head><body><main>x</main></body></html>`;
}

/** @param {string} html @returns {Promise<string>} */
let counter = 0;
async function applyTwice(html) {
  const dir = mkdtempSync(join(tmpdir(), `inject-search-${counter++}-`));
  const file = join(dir, 'p.html');
  writeFileSync(file, html, 'utf-8');
  injectSearch(file);
  const after1 = readFileSync(file, 'utf-8');
  injectSearch(file);
  const after2 = readFileSync(file, 'utf-8');
  return { after1, after2 };
}

/** @param {string} s @param {string} needle */
function count(s, needle) {
  return s.split(needle).length - 1;
}

describe('inject-search idempotenza', () => {
  it('non duplica i tag su HTML gia iniettato e minificato (marker persi)', async () => {
    // Stato reale post-minify: tag presenti, commenti marker rimossi
    const html =
      '<!DOCTYPE html><html lang="it"><head><title>t</title>' +
      `<link rel="preload" href="${CSS}" as="style">` +
      `<link rel="stylesheet" href="${CSS}">` +
      '<script src="/pagefind/pagefind-component-ui.js" type="module"></script>' +
      '</head><body><main data-pagefind-body>x</main>' +
      `<pagefind-modal bundle-path=\"/pagefind/\" shortcut=\"/\"></pagefind-modal>` +
      '</body></html>';
    const { after1, after2 } = await applyTwice(html);
    expect(count(after1, CSS)).toBe(2);
    expect(count(after2, CSS)).toBe(2);
    expect(count(after2, MODAL)).toBe(1);
  });

  it('sostituisce (non somma) il blocco marcato esistente', async () => {
    const html = fixture(
      '<!-- Site search (auto-injected) --><link rel="preload" href="/pagefind/old.css" as="style"><!-- /Site search -->'
    );
    const { after1, after2 } = await applyTwice(html);
    expect(count(after1, CSS)).toBe(2);
    expect(count(after2, CSS)).toBe(2);
    expect(after1).toContain('Site search (auto-injected)');
  });

  it('inietta quando i tag mancano del tutto', async () => {
    const { after1 } = await applyTwice(fixture(''));
    expect(count(after1, CSS)).toBe(2);
    expect(count(after1, MODAL)).toBe(1);
    expect(after1).toContain('data-pagefind-body');
  });
});
