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
