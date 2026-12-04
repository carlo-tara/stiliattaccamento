# Changelog — harness-stiliattaccamento (L2)

## [1.2.1] - 2026-12-04

### Changed

- Sync selettivo [sync:safe]: re-pin `extends-version` 1.11.7→1.11.8 (delta del padre: solo re-pin cascata L0 1.17.3 o voci additive/safe nel range, body della L2 invariato — regola 4 di `agent-versioning.md`). Bump patch.

## [1.2.0] - 2026-12-04

### Fixed
- `test-e2e` VERDE (108 passed): collisione porta risolta con `E2E_PORT` nel
  config (gate: 8234) e `PW_ARGS` default senza progetti webkit (deps di sistema
  assenti); matrice completa = `PW_ARGS='' E2E_PORT=8234 make test-e2e` dopo
  installazione deps.
- `playwright.config.js`: `testMatch` include ora `e2e/**/*.spec.js` — 4 spec non
  erano mai state scoperte; asserzioni obsolete allineate (titoli, strict mode
  multi-JSON-LD con parse, catena click nav off-canvas, overlay laterale).
- a11y axe reale: submenu `visibility:hidden`; contrasto SurveyJS via
  `--sjs-primary-backcolor` e `--color-accent-disorganized-text`.
- Deduplicazione tag storici pagefind (~72/pagina, inerti): NON eseguita,
  decisione owner (/steward).

## [1.1.0] - 2026-12-04

### Added
- Prima esecuzione `/steward`: audit scorecard (vedi docs/harness-CHANGELOG.md);
  freeze list `docs/product/harness-freeze.md` (8 path: artefatti generati, sw.js,
  asset-version, legali, secret file); waiver dual-canon aggiornato con fix.

### Fixed
- `scripts/inject-search.js`: guardia di idempotenza sui TAG (`/pagefind/pagefind-
  component-ui.js`, `<pagefind-modal>`) — i marker commento vengono rimossi dal
  minify (`INJECT_COMMENT_PATTERNS` non li copre), quindi la rimozione regex non
  trovava nulla e ogni run ri-apponeva il blocco (+2 tag/pagina). RED 1/3 →
  GREEN 3/3 con `tests/unit/inject-search.test.js`; suite 126/126.

## [1.0.0] - 2026-12-03

### Added

- Bootstrap `/bootstrap` profile **standard** da canone `a-harness` (hal_gateway):
  Platform API `Makefile` con adattatori reali dello stack (`test-unit` vitest,
  `test-int` validation, `test-e2e` playwright con mutex+throttle ex platform-api
  §9, `check-seo`, `pre-commit`, `ready-for-review`, `sync-assets`); waiver
  documentati lint/types (tool assenti) e check-parity (perf distruttivo su
  `public/`, restage delegato all'hook git).
- Percorsi harness: `docs/glossary.md`, `docs/bounded-contexts.md`,
  `docs/product/session-learnings.md`, `docs/harness-CHANGELOG.md`.
- `logs/` in `.gitignore` (lock/stamp gate e2e).

### Notes

- Sede L2: `.agents/skills/` (canone HAL). `docs/` e la precedente sede provvisoria
  sono in `.gitignore` ("# project file"): artefatti locali, non committabili
  senza rimozione della regola (decisione owner, non presa in bootstrap).
