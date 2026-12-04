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

## [Unreleased] - follow-up commit

### Notes
- `scripts/inject-search.js` non è idempotente: ogni `npm run perf` ri-inietta la
  coppia di tag pagefind (+2 occorrenze/pagina; baseline storica già 72, non bonificata
  in questo bootstrap). Conseguenza pratica: il pre-commit hook (che rigira perf su
  public/scripts) fa derivare gli HTML in commit che toccano anche `scripts/`.
- Candidato `/steward`: guardia di idempotenza nell'iniettore; eventuale dedup
  degli HTML (decisione owner, tocca 61 file).
