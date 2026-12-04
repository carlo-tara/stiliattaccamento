# Harness changelog — stiliattaccamento

Registra solo cambiamenti a **fabbrica** (Makefile, hook, regole, gate), non
feature di prodotto. Canone: `a-harness/references/harness-changelog-template.md`.

## [Unreleased]

### Added
- (vuoto)

### Changed
- (vuoto)

### Removed
- (vuoto)

## [1.0.0] - 2026-12-03

### Added
- Bootstrap harness, profile **standard** (`@a-harness /bootstrap` da hal_gateway):
  - `Makefile` Platform API (target L1 con adattatori Node/vitest/playwright reali;
     guard QUIET/STRICT/FORSE, throttle+mutex su `test-e2e` ex platform-api §9)
  - Skill L2 `.agents/skills/harness-stiliattaccamento/` (SKILL.md + CHANGELOG)
  - `docs/glossary.md` (ubiquitous language dominio + ingegneria)
  - `docs/bounded-contexts.md` (context map 8 moduli)
  - `docs/product/session-learnings.md` (inizializzata)
  - sezione bootstrap in `docs/product/agent-progress.md`
  - `.gitignore`: `logs/` (artefatti gate e2e)

### Waiver
- `lint`/`types`: tool non presenti nel progetto (SKIP esplicito, guard canonica)
- `check-parity`: dual-canon non verificabile in modo non distruttivo
  (`npm run perf` riscrive `public/`); delegato a hook pre-commit + `make sync-assets`

### Notes
- Freeze list non creata: profilo `creator`, solo via `/steward`.
- Prossimo passo consigliato: `/steward` audit iniziale.

## [1.2.0] - 2026-12-04 — e2e verde

### Fixed
- `test-e2e` VERDE: 108 passed (axe 5 pagine × 3 progetti + spec 31 × 3,
  chromium/firefox/Mobile Chrome). Cause risolte:
  1. `playwright.config.js`: `testMatch` non includeva `e2e/**/*.spec.js` →
     4 spec non scoperte da sempre; portate a 30 passed + fix asserzioni
     obsolete (regex titolo case-sensitive, strict mode multi-`ld+json` →
     `allTextContents`+parse, click su nav off-canvas chiuso → catena
     hamburger→submenu, overlay interceptato dal pannello → click laterale).
  2. a11y reali (axe): `aria-hidden-focus` submenu → `visibility:hidden` in
     `.nav-submenu` (+ `.open` → visible) in `public/css/main.css`;
     `color-contrast` SurveyJS → override variabile `--sjs-primary-backcolor`
     (#19b394 → #2f5d47) + token testo `--color-accent-disorganized-text`
     (#5f5342) in themes/pages-mappa/mappa-personale.js.
  3. ambiente: collisione porta → `E2E_PORT` nel config (default 8090),
     gate usa 8234; webkit fuori default (`PW_ARGS`, deps assenti,
     `sudo npx playwright install-deps webkit` per la matrice completa).

## [1.1.0] - 2026-12-04 — /steward audit #1

### Fixed
- `scripts/inject-search.js` idempotente: guardia sui tag (`/pagefind/pagefind-
  component-ui.js`, `<pagefind-modal>`) perché `minify:static` rimuove i marker
  commento `Site search` (non sono in `INJECT_COMMENT_PATTERNS` in
  `scripts/lib/minify-options.js`) → `removeSearchBlocks` non trovava nulla e ogni
  run ri-apponeva il blocco. RED: 1/3 fail → GREEN: 3/3 (`tests/unit/inject-search.test.js`,
  suite 126/126). Il pre-commit hook non assorbe più +2 tag/pagina.

### Added
- `docs/product/harness-freeze.md` (8 path: artefatti generati, `sw.js`,
  `asset-version.js`, `package-lock.json`, legali, secret analytics).

### Notes (scorecard audit #1)
- gate: ready-for-review raggiungibile; test-e2e bloccato da ambiente (8090, browser)
- hooks: pre-commit attivo (rigira perf + restage); con iniettore idempotente è una
  garanzia, non una sorgente di deriva
- freeze: creata; dev-secreops: nessun secret tracciato (analytics json ignored,
  mai leggerlo in contesto), `npm audit` = 0 vuln
- potatura: nessuno target morto (Makefile ↔ tabelle L2 allineati, check
  `make help` vs tabella L2: OK); anti self-harness: nessun loop secondario
- dedup storico tag pagefind (61 HTML, ~72 occ./pagina): NON eseguito, decisione owner

## [Unreleased] - follow-up commit

### Notes
- `scripts/inject-search.js` non è idempotente: ogni `npm run perf` ri-inietta la
  coppia di tag pagefind (+2 occorrenze/pagina; baseline storica già 72, non bonificata
  in questo bootstrap). Conseguenza pratica: il pre-commit hook (che rigira perf su
  public/scripts) fa derivare gli HTML in commit che toccano anche `scripts/`.
- Candidato `/steward`: guardia di idempotenza nell'iniettore; eventuale dedup
  degli HTML (decisione owner, tocca 61 file).
