# Changelog — harness-stiliattaccamento (L2)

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
