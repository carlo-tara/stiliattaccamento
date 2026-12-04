# Session learnings

Canone: `a-harness/references/session-learnings-template.md`. Sede progetto:
`docs/product/session-learnings.md`.

## Active (max ~10)

| id | learning | evidence | promote? |
|----|----------|----------|----------|
| L1 | Il dual-canon dei bundle non è verificabile in-place: `npm run perf` riscrive `public/`; serve una copia temporanea o il check resta waiver | bootstrap 2026-12-03, Makefile §check-parity | hook/steward |
| L2 | Sede L2 canonica per HAL è `.agents/skills/` (tracciata da git); il progetto aveva skill legacy in una dir gitignored, lasciate in place fuori scope | richiesta owner 2026-12-04: sedi senza riferimenti legacy | skill |
| L3 | Esisteva già un agent-progress legacy (2026-09): trapiantato in `docs/product/agent-progress.md`, copia originale non toccata | bootstrap 2026-12-03 | none |
| L4 | Porta 8090 occupata da un'app esterna (AQ MiniApp): con `reuseExistingServer: !CI` i test e2e girano contro il sito sbagliato. Verificare il proprietario della porta prima del gate; firefox/webkit non installati | make ready-for-review 2026-12-03, curl :8090 | hook/steward |
| L5 | Il FS reale diverge dalla vista `write_file` per path sotto dot-dir gitignored (success riportati, file assenti); per quelle sedi scrivere via terminal e verificare con `ls` | bootstrap 2026-12-03 | skill |

## Evicted

| id | learning | reason |
|----|----------|--------|
| — | — | — |

## Regole

- Append-only su Active; evict stale/one-off; promuovere a skill/hook/Make solo
  dopo failure ripetuta o preferenza utente esplicita (L1).
- Non duplicare L0/L1: punta al padre.
| L6 | `inject-search` non è idempotente: ogni `npm run perf` ri-inietta la coppia di tag pagefind (+2 occorrenze/pagina; baseline storica già a 72). Il pre-commit hook rigira perf e il commit assorbe la deriva: o il target non tocca public/scripts, o --no-verify con audit, o guardia di idempotenza nello script | hook C3 2026-12-04, conteggi git show | hook/steward |
