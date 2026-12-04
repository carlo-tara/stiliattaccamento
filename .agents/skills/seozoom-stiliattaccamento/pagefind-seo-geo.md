# Pagefind + SEO/GEO — ricerca interna Stili di Attaccamento

Playbook operativo **L2** per `seozoom-stiliattaccamento`. Canone multi-progetto: `a-seozoom/competencies/geo-citabilita/references/ricerca-on-site-seo-geo.md` (L1).

Usare quando l'utente chiede di aggiornare la ricerca interna, rigenerare Pagefind, integrare keyword SeoZoom nella search, o dopo modifiche HTML/templates che impattano l'indice.

**Working directory:** `/var/www/stiliattaccamento`

---

## Stato attuale (implementato)

| Strato L1 | Stato | Implementazione |
|-----------|-------|-----------------|
| **1 — Indice full-text** | ✅ Attivo | Pagefind 1.5.x → `public/pagefind/` |
| **2 — Mappa intent** | ⏳ Roadmap | Non ancora — ranking solo Pagefind + hub owner organici |
| **3 — UI featured + GA4 search** | ⏳ Parziale | Modal Component UI; eventi GA4 search da aggiungere |

### Architettura deployata

```
public/**/*.html (post inject-*)
        ↓
data-pagefind-body su <main>  (inject-search.js)
        ↓
pagefind.yml (it, exclude_selectors)
        ↓
npm run build:search → public/pagefind/
        ↓
Runtime: pagefind-modal + trigger in header (shortcut /)
```

---

## File e script (repo)

| Ruolo | Path |
|-------|------|
| Config indicizzazione | `pagefind.yml` |
| Iniezione UI + `data-pagefind-body` | `scripts/inject-search.js` |
| Build indice | `scripts/build-search.js` |
| Template trigger ricerca | `public/templates/header.html` (`pagefind-modal-trigger`, `.site-search-trigger*`) |
| Stili trigger + token modal | `public/css/main.css` |
| Cache CDN indice | `public/_headers` → `/pagefind/*` immutable 1y |
| Test integrazione | `tests/unit/pagefind-search.test.js` |
| Artefatti indice (committati) | `public/pagefind/` |

### Pipeline build (ordine obbligatorio)

```bash
npm run perf
# build:css → build:js → inject-shell → inject-analytics → inject-wiki-tabs
# → inject-performance → inject-search → minify:static → build:search
```

Deploy completo (build + commit artefatti + push):

```bash
npm run deploy
# oppure comando /deploy
```

**Regola:** `inject-search` e `minify:static` **prima** di `build:search` — Pagefind indicizza l'HTML finale.

---

## Configurazione Pagefind (`pagefind.yml`)

```yaml
site: public
force_language: it
exclude_selectors:
  - ".site-notice"
  - ".breadcrumb"
  - ".wiki-tabs"
  - "footer"
```

| Opzione | Motivo |
|---------|--------|
| `force_language: it` | Sito monolingua; UI Pagefind in italiano |
| `data-pagefind-body` su `<main>` | Solo contenuto wiki indicizzato; template parziali in `public/templates/` esclusi (no `<html>`) |
| `exclude_selectors` | Banner cookie, breadcrumb, tab wiki, footer non devono competere nei snippet |

### Cosa **non** indicizzare

- `public/templates/*.html` — frammenti senza `<html>` (Pagefind li ignora)
- Pagine legali (`cookie-policy`, `privacy-policy`, `termini-condizioni`) — **sono** indicizzate oggi; valuta `data-pagefind-ignore` se non devono comparire in search

---

## UI ricerca (Component UI 1.5)

Iniettato da `inject-search.js` in ogni pagina HTML:

- **Head:** `/pagefind/pagefind-component-ui.css`, `pagefind-component-ui.js` (module)
- **Body:** `<pagefind-modal bundle-path="/pagefind/" shortcut="/">`
- **Header:** `<pagefind-modal-trigger>` con bottone `.site-search-trigger__btn`

**UX:** pulsante «Cerca» in header; scorciatoia **`/`** apre il modal. Design: skill `uiux-designer` → sezione SiteSearch in `componenti.md`.

Path assoluti `/pagefind/…` — funzionano da qualsiasi profondità URL (`profili/`, `libri/`, …).

---

## SEO tecnico

### robots.txt

L'indice Pagefind **non** va crawlato da Google:

```
Disallow: /pagefind/
```

(da mantenere in `public/robots.txt`)

### Hub money (owner URL per ranking futuro — strato 2)

Allineare featured/search boost agli owner già definiti in `SKILL.md`:

| Pagina | Intent cluster |
|--------|----------------|
| `public/index.html` | Brand «stili di attaccamento» |
| `public/stili-base.html` | Tipi / 4 stili |
| `public/test.html` | Test attaccamento |
| `public/fondamenti.html` | Teoria |
| `public/modello-gradienti.html` | Abbandono / gradienti |
| `public/come-supportare-partner.html` | Partner evitante |
| `public/dinamiche-coppia.html` | Coppia / cicli |

Quando si implementa la mappa intent (strato 2), usare gli stessi owner del SEO organico — regola anti-cannibalizzazione L1.

---

## Workflow operativo

### A — Dopo modifiche contenuto HTML

```bash
npm run perf
git add -u public/ public/pagefind/
# commit se richiesto
```

### B — Dopo modifiche template header o inject-search

```bash
npm run perf   # rigenera inject su tutte le pagine + reindice
```

Bump `CSS_VERSION` in `scripts/lib/asset-version.js` se cambi stili `.site-search-trigger*`.

### C — Deploy produzione

```bash
npm run deploy
```

Cloudflare Pages deploya da `main` dopo push.

### D — Smoke test manuale

1. Apri homepage → clic «Cerca» o premi `/`
2. Query: `test`, `ansioso`, `coppia`, `oscillante`
3. Verifica URL risultati e snippet in italiano
4. Test unitario: `npm run test:unit -- tests/unit/pagefind-search.test.js`

---

## Roadmap strato 2–3 (allineamento L1)

Quando esiste export SeoZoom fresco in `seo/YYMMDD/`:

1. Script `generate_search_intent_map.py` (o equivalente Node) da `monitored.csv`
2. Output `search-intent-map.json` + overrides opzionali
3. Iniettare `data-pagefind-meta` / `data-pagefind-weight` a build (pattern liberating.it)
4. JS ranking custom + card «Percorso consigliato» + GA4 `search`
5. Review `unassigned` e anti-cannibalizzazione (Pos ≤ 30) — vedi L1 § routing intent

**Soglie keyword L1 (default):** Vol ≥ 10 OR Opportunity ≥ 70 OR Pos ≤ 20.

Fino ad allora: Pagefind full-text + titoli H1/H2 del wiki sono sufficienti per MVP ricerca.

---

## Troubleshooting

| Problema | Causa probabile | Fix |
|----------|-----------------|-----|
| Modal vuoto / 404 su `/pagefind/` | Indice non generato o non committato | `npm run build:search`; verifica `public/pagefind/pagefind.js` |
| Ricerca in inglese | Lingua non forzata | `force_language: it` in `pagefind.yml` |
| Risultati con nav/footer | Manca `data-pagefind-body` | `npm run inject-search` |
| Template in indice | Frammento con `<html>` completo | Evitare; usare solo parziali in `templates/` |
| Push lento / hook | pre-commit rigenera perf | Usa `npm run deploy`; pre-push **non** esegue più perf |
| Indice stale in CDN | `_headers` immutable 1y su `/pagefind/*` | Rebuild + deploy; path hash interni a Pagefind |

---

## Checklist agente

- [ ] `npm run perf` completato senza errori
- [ ] `public/pagefind/` presente e committato se deploy
- [ ] `Disallow: /pagefind/` in `robots.txt`
- [ ] Smoke query brand + cluster + profilo
- [ ] Se tocchi CSS search: bump `CSS_VERSION` + `npm run perf`
- [ ] Copy/label search: tono content-voice (`Cerca nel sito`, non jargon SEO)
- [ ] Per integrazione SeoZoom intent: leggere export fresco prima di strato 2

---

## Riferimenti

| Livello | File |
|---------|------|
| L1 canone | `a-seozoom/competencies/geo-citabilita/references/ricerca-on-site-seo-geo.md` |
| L2 skill progetto | `.agents/skills/seozoom-stiliattaccamento/SKILL.md` |
| UI search | `.agents/skills/uiux-designer/componenti.md` § SiteSearch |
| Esempio consumer avanzato | `liberating.it/.agents/skills/seozoom-liberating/pagefind-seo-geo.md` |
