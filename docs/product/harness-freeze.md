# Freeze — Stili di Attaccamento (L2, creata da /steward 2026-12-04)

File stabili: Act mode non li modifica senza conferma umana. Canone:
`a-harness/references/freeze-template.md`.

| path | since | reason |
|------|-------|--------|
| public/css/site.min.css, public/css/site-*.min.css, public/css/site*.css | 2026-12-04 | artefatto generato: solo `make sync-assets` / `npm run perf` |
| public/js/site.min.js | 2026-12-04 | artefatto generato da `build:js` |
| public/pagefind/ | 2026-12-04 | indice generato da `build:search` (per ultimo nella pipeline) |
| public/sw.js | 2026-12-04 | CACHE_NAME va bumpato a mano OGNI modifica SW (regola di progetto), mai edit contestuale |
| scripts/lib/asset-version.js | 2026-12-04 | bump intenzionale solo in fase di deploy (cache-bust immutable 1y) |
| package-lock.json | 2026-12-04 | lockfile: modifiche solo via npm intenzionali |
| public/privacy-policy.html, public/cookie-policy.html, public/termini-condizioni.html | 2026-12-04 | legali: contatti solo in privacy-policy + data/dateModified (regola di progetto) |
| stiliattaccamento-analytics-*.json | 2026-12-04 | secret file (gitignored): mai aprire/leggerlo in contesto |

Regole:
- Un agente in `/green` che tocca un path in freeze = fail (policy On Green/Ready).
- Potatura/aggiunta solo via `/steward` con conferma.
