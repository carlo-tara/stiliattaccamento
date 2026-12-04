---
name: harness-stiliattaccamento
extends: a-harness
version: 1.2.1
extends-version: 1.11.8
description: >-
  Delta harness per Stili di Attaccamento: target Makefile reali dello stack
  (vitest, validation, playwright, perf), waiver dual-canon e lint, percorsi
  locali di glossario/BC/progress, profilo bootstrap standard.
---

# Harness — Stili di Attaccamento (L2)

Skill figlia (L2). Eredita `a-agentzero` → `a-harness` → **questo file**.
Sede L2: `.agents/skills/` (canone HAL: `.agents/skills/{dominio}-{progetto}/`).

## Progetto

| Campo | Valore |
|-------|--------|
| Nome | Stili di Attaccamento (stiliattaccamento.com) |
| Working directory | `/var/www/stiliattaccamento` |
| Stack | HTML5/CSS3/JS vanilla (ES6+), Node per build; hosting Cloudflare Pages |
| Bootstrap profile | standard (2026-12-03) |
| Effort default | thorough per contenuti/pipeline; fast per rename one-liner |

## Path locali

| Artefatto | Path |
|-----------|------|
| Platform API | `Makefile` (root) |
| Glossario | `docs/glossary.md` |
| Bounded contexts | `docs/bounded-contexts.md` |
| Progress | `docs/product/agent-progress.md` (append-only) |
| Learnings | `docs/product/session-learnings.md` |
| Harness changelog | `docs/harness-CHANGELOG.md` |
| Freeze | `docs/product/harness-freeze.md` (creata 2026-12-04) |
| Features | `docs/` (specifiche), `jtbd/` (personas/job stories) |

## Target Makefile (adattatori reali)

| Target | Comando effettivo |
|--------|-------------------|
| `test-unit` | `npm run test:unit` (vitest `tests/unit`) |
| `test-int` | `npm run test:validation` (html/css/links/schema su `public/`) |
| `test-e2e` | `npm run test:e2e` (playwright; mutex `logs/.test-e2e.lock` + throttle 60 min, `FORCE=1` scavalca) |
| `check-seo` | `npm run validate-seo` |
| `pre-commit` | `check-parity` (waiver) + `check-static-diff` (`node --check` sui .js del diff) |
| `ready-for-review` | `check-standards test-unit test-int test-e2e` |
| `sync-assets` | `npm run perf` (rigenera bundle/artefatti committati) |
| `db-up` / `seed-data` | N/A — sito statico |

## Waiver documentati (dai gate L1)

1. **lint / types** → SKIP esplicito: il progetto non ha eslint né TypeScript.
   Se un tool viene installato, cablarlo in `LINT=` / `TYPES=` nel Makefile
   (guard canonica già presente, forma `makefile-template.mk`).
2. **check-parity (dual-canon)** → waiver: canone = `public/css/*.css`,
   `public/js/*.js` sorgenti, `public/templates/`; runtime = `site*.min.*`,
   `public/pagefind/` committati. `npm run perf` è distruttivo su `public/`,
   quindi il drift non è verificato in-place: il restage è delegato all'hook
   `scripts/git-hooks/` (pre-commit) e la rigenerazione a `make sync-assets`.
   Un check non distruttivo (copia temporanea) è un candidato `/steward`.
4. **perf non idempotente (storico)** → risolto: guardia di idempotenza in
   `scripts/inject-search.js` (steward 2026-12-04); il pre-commit hook non assorbe più
   +2 tag/pagina. Deduplica dei tag accumulati (72/pagina) NON eseguita: decisione owner.
3. **Ordine pipeline vincolante** (checklist di progetto): tutti gli inject →
   `minify:static` → `build:search`; `build:search` indicizza l'HTML finale.
   Invertire reintroduce drift. Dopo modifiche CSS/JS/templates: bump
   `scripts/lib/asset-version.js` + `npm run perf` + commit artefatti.

## Effort

| Task type | Effort |
|-----------|--------|
| Rename / typo one-liner | fast |
| Slice contenuto/HTML (pagina wiki) | thorough |
| Modifica pipeline `scripts/` o CSS system | thorough (spezza slice) |
| Bootstrap / steward | thorough |

## Bounded context attivi

Mappa completa in `docs/bounded-contexts.md`. Sintesi:
**Contenuto wiki · Design system · Runtime interattivo · Pipeline build ·
SEO/GEO · Media generativi · Delivery PWA · Harness**.

## Override workflow

- Ogni slice che tocca HTML deve rispettare la checklist di progetto
  (≥2 immagini Qwen su pagine nuove, Schema.org, alt text, tono ToV).
- Delega SEO → skill L2 `seozoom-stiliattaccamento`; contenuti → `content-voice`;
  UI → `uiux-designer`.
- Nessun override su TDD/DDD: segui L1.

## Stato gate e2e (aggiornato 2026-12-04)

- `test-e2e` **VERDE**: 108 passed (chromium + firefox + Mobile Chrome via
  `PW_ARGS` default; axe 5 pagine + 31 spec × 3 progetti).
- Porta: `E2E_PORT` nel config (default 8090; il gate usa **8234** per evitare
  la collisione storica con un'app esterna che `reuseExistingServer` riusava).
- Webkit: escluso dai default (deps di sistema assenti; senza password sudo).
  Matrice completa: `PW_ARGS='' E2E_PORT=8234 make test-e2e` dopo
  `npx playwright install webkit && sudo npx playwright install-deps webkit`.
- a11y risolta: submenu `visibility:hidden` + contrasto SurveyJS
  (`--sjs-primary-backcolor` override) — dettagli in `docs/harness-CHANGELOG.md`.
- Nota: `test-e2e` con stamp verde <60 min fa è DEFERRED by design (throttle).

Slash e deleghe: eredità L1 (`/slice`, `/cycle`, `/graph`, `/steward`, `/learn`,
`/sync`) + comandi locali del progetto (che vincolano sui globali omonimi).
