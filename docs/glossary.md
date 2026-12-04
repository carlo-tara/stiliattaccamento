# Glossario dominio (ubiquitous language)

Documento vivo (template a-harness `glossary-template.md`). I termini qui sono
obbligatori in codice, contenuti e test. Aggiornare via `/steward` o PO.

> Nota: `docs/glossario-pratico.md` è il glossario **divulgativo** per i lettori
> del sito (contenuto). Questo è il glossario **canonico di progetto** (ingegneria
> + dominio), sede della ubiquitous language usata da Makefile, test e skill.

## Entità di dominio

| Termine canonico | Definizione | Sinonimi vietati |
|------------------|-------------|------------------|
| Stile di attaccamento | Pattern relazionale derivato dalla teoria di Bowlby/Ainsworth | "tipo di personalità" |
| Sicuro | Stile con base fiduciaria stabile | — |
| Ansioso | Stile con iperattivazione dell'attachment e ricerca di conferma | "dipendente" |
| Evitante | Stile con disattivazione e autosufficienza difensiva | "indipendente sano" |
| Oscillante | Stile con strategia incoerente/fluttuante tra avvicinamento e fuga | **Disorganizzato** (regola di progetto: vietato in tutti i contenuti) |
| Profilo | Pagina wiki dedicata a uno stile o variante | "card" (solo per il componente UI) |
| Autovalutazione | Quiz di consapevolezza (SurveyJS, `test-surveyjs.js`) | "test diagnostico" |
| Mappa personale | Radar chart dei punteggi per stile (`mappa-personale.js`) | "grafico" generico |
| Consenso | Preferenza analytics/cookie via `site-notice.js` | "banner cookie" come nome file |

## Entità di ingegneria

| Termine canonico | Definizione | Sinonimi vietati |
|------------------|-------------|------------------|
| Canone | Sorgente editabile (`public/css/main.css`, `pages-*.css`, `public/js/*.js` non-minified, `public/templates/`) | "originale" |
| Bundle | Artefatto generato e committato (`site.min.css`, `site-*.min.css`, `site.min.js`) | — |
| Indice Pagefind | Artefatto di ricerca generato in `public/pagefind/` (indica l'HTML **finale**) | "search index" nel codice |
| Cache-bust | Parametro `?v=` da `scripts/lib/asset-version.js` | "versione css" |
| Gate | Target `make` verificabile (es. `ready-for-review`) | "check" generico |
| Slice | Unità di lavoro planificata (`/slice`), medio-discreta | "task" senza scope |
| Platform API | Il `Makefile` di root | "script build" |
| L2 | Skill figlia di progetto in `.agents/skills/` | — |

## Verbi / azioni

| Termine canonico | Definizione | Sinonimi vietati |
|------------------|-------------|------------------|
| Rigenerare | `make sync-assets` / `npm run perf` su sorgenti modificate | "buildare" |
| Certificare | Ratifica umana di un Term/misura (mai operata dall'agente) | "validare" |
| Deploy | `npm run deploy` (perf + commit artefatti + push su Cloudflare Pages) | "push" |

## Convenzioni di naming (owner: Content + Design)

- File: kebab-case; classi CSS: BEM; ID HTML: kebab-case; JS: camelCase/UPPER_SNAKE.
- Tema: light mode unico, pastello verde-beige, Material Design M3.
- Dominio canonico: `stiliattaccamento.com` (mai `.it`).
- Linguaggio: inclusivo (persona/partner/chi),compassionevole, non giudicante;
  focus su consapevolezza, non "guarigione".

## Note

- Bounded context owner per i termini ambigui: vedi `docs/bounded-contexts.md`.
- "Oscillante" sostituisce ovunque "Disorganizzato" (checklist pre-commit).
