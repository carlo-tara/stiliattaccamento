# Bounded contexts — stiliattaccamento

Mappa dei confini (template a-harness `bounded-context-map-template.md`).
Ogni `/slice` dichiara quale context è attivo. Sito statico: niente import
runtime fra moduli JS, ma **dipendenze di build** reali (canone → artefatto).

## Context map

| Context | Path modulo | Responsabilità | Integrazioni |
|---------|-------------|----------------|--------------|
| Contenuto wiki | `public/*.html`, `public/profili/`, `docs/` (specifiche) | pagine, copy ToV, `<figure>`, Schema.org Article/FAQ | → SEO/GEO (markup); ← Media (immagini), Design (classi BEM) |
| Design system | `public/css/main.css`, `pages-*.css`, `docs/design/` | token M3 pastello, BEM, light mode, scale | → Pipeline (`build:css` → bundle) |
| Runtime interattivo | `public/js/*.js`, `public/js/modules/` | quiz, radar, menu, consenso, PWA prompt | → Pipeline (`build:js`); consuma DOM/ids di Contenuto |
| Pipeline build | `scripts/build-*.js`, `inject-*.js`, `minify-static.js`, `lib/asset-version.js` | bundle, shell inline, cache-bust, artefatti committati | produce `public/` runtime per Delivery; ordine vincolante (L2 §waiver 3) |
| SEO/GEO | `scripts/inject-seo.js`, `validate-seo.js`, `generate-sitemap.js`, `seo/`, `public/llms.txt` | meta, sitemap, structured data, validazione | legge Contenuto; gate `make check-seo` |
| Media generativi | `scripts/generate-images.js`, `prompts.json`, `public/images/` | illustrazioni Qwen (≥2/pagina), WebP 800×600 / tarocchi verticali | → Contenuto (`<figure>`); owner: skill illustrator |
| Delivery PWA | `public/sw.js`, `manifest.json`, `_headers`, `robots.txt`, `scripts/deploy.sh` | offline, cache edge, install prompt, hosting Cloudflare | ← Pipeline (artefatti finali); `build:search` per ultimo |
| Harness | `Makefile`, `.agents/skills/harness-*`, `docs/product/` | gate, progress, learnings, sync L2 | osserva tutti; zero scritture di prodotto |

## Regole

1. Nessun `require`/`import` da `scripts/` verso runtime `public/js/` (e viceversa
   — i test in `tests/` possono leggere entrambi).
2. `public/js/modules/` = shared kernel del runtime; `scripts/lib/` = shared
   kernel della pipeline. Modificarli = slice `thorough`, impatto multi-pagina.
3. Artefatti generati (`*.min.*`, `public/pagefind/`) si toccano solo via
   pipeline (`make sync-assets` / `npm run perf`), mai a mano.
4. Ogni nuova pagina HTML tocca 3 context (Contenuto + Media + SEO/GEO):
   dichiararli tutti nello slice.

## Port pubblici (interfacce fra context)

| Port | Context | Consumatori |
|------|---------|-------------|
| `asset-version.js` (`CSS_VERSION`/`JS_VERSION`) | Pipeline | Delivery (query `?v=`), tutte le HTML |
| `prompts.json` (chiave `{page}-{position}`) | Media | Contenuto (path `images/{page}-{posizione}.webp`) |
| `modules/mappa-dimensions.js` | Runtime | Pagine mappa/test |
| `check_answerable`→SQL n/a — gate `make` | Harness | CI locale, `/cycle` |

## Eventi di build (ordine contrattuale)

| Fase | Comando | Emesso da |
|------|---------|-----------|
| inject tutti | `build:css`→`build:js`→`inject-shell`→`inject-analytics`→`inject-wiki-tabs`→`inject-performance`→`inject-search` | Pipeline |
| minify | `minify:static` (dopo gli inject) | Pipeline |
| search | `build:search` (per ultimo, su HTML finale) | Pipeline→Pagefind |

## Waiver temporanei

| Waiver | Motivo | Scadenza |
|--------|--------|----------|
| `check-parity` non cablato | `npm run perf` è distruttivo; niente harness non-distruttivo | review `/steward` |
| `lint`/`types` SKIP | eslint/TS assenti | all'adozione di un tool |
