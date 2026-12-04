<!-- BEGIN hal-contract: generato da a-agentzero 1.17.3 · tpl 2 — NON EDITARE TRA I FENCE -->
## HAL — contratto consumer

- HAL canonico: `/var/www/hal_gateway` (repo `hal_gateway`). **Da questo progetto**: mai modificare
  `agents/` del canonico, mai eseguire `link-workspace-skills.sh` / `deploy-all.sh` /
  `publish-global-commands.sh` (guardie: «Guardia HAL» e path assoluto), mai ricreare
  symlink HAL verso `.agents`/`agents`/`.zed`/`product` — i mount sono rimossi (de-racing).
- Script L0: invocarli con path assoluto, es. `bash /var/www/hal_gateway/agents/a-agentzero/scripts/<script>.sh`.
- Comandi L0 `/version`, `/document`, `/review`, `/improve`, `/commit`, `/todo`, `/slice`, `/cycle`, `/graph`, `/sync`, `/learn`, `/laya`: pubblicati come skill globali (`~/.agents/skills/`,
  rigenerate solo da hal_gateway via `publish-global-commands.sh`); una skill locale
  omonima ha priorità. Lettura del canone: `read`
  `/var/www/hal_gateway/agents/a-agentzero/commands/<cmd>.md`.
- **Delega MCP (scelta voce per voce)**: agenti L1 e skill embedded (jtbd, gherkin,
  enrichment, uiux, charts, illustrator, personas, laya…) NON sono globali né montati:
  il progetto le usa solo se servono, caricandole on-demand dai tool MCP del server
  hal_gateway (`skills_list` per il catalogo, `skill_read` per il SKILL.md integrale o
  un reference con `file`); fallback senza MCP: `read` del path in catalogo.
- Le skill `.agents/skills/` presenti in questo repo sono L2 di questo progetto.

### Catalogo HAL (generato — non editare a mano)

- **a-agentzero** — Agente radice HAL: ereditarietà a 3 livelli, competenze modulari, avvio multiprogetto, workflow generici, checklist e scaffold L2. Istruzioni: `read /var/www/hal_gateway/agents/a-agentzero/SKILL.md`
- **a-b2b** — Agente L1 per piloti B2B e contact/account research: orchestra il profilo B2B e include la skill enrichment per ricerca ICP, CRM cascade e lead valid…. Istruzioni: `read /var/www/hal_gateway/agents/a-b2b/SKILL.md`
- **a-copywriter** — Scrive e revisiona copy web generico (prodotti, categorie, blog, landing, meta, FAQ). Istruzioni: `read /var/www/hal_gateway/agents/a-copywriter/SKILL.md`
- **a-design** — Agente L1 Design & Visual Experience: unifica layout e accessibilità (uiux), grafici e data visualization (charts) e asset illustrativi (illustrator). Istruzioni: `read /var/www/hal_gateway/agents/a-design/SKILL.md`
- **a-harness** — Meta-Harness: TDD XP, Steward, DDD, Makefile gates, session progress, when-stuck, Plan→Act, L3. Istruzioni: `read /var/www/hal_gateway/agents/a-harness/SKILL.md`
- **a-knowledge** — Agente L1 Knowledge / Context Engineering: trasforma libri e documentazione tecnica (PDF, EPUB, DOCX, HTML, Markdown) in skill interrogabili on-demand. Istruzioni: `read /var/www/hal_gateway/agents/a-knowledge/SKILL.md`
- **a-product** — Agente L1 Product Management: discovery, PO (PRD, Lean Canvas, priorità, validazione), JTBD, Personas e BDD Spec. Istruzioni: `read /var/www/hal_gateway/agents/a-product/SKILL.md`
- **a-seozoom** — Agente SEO/GEO multi-progetto: orchestra import dati, analisi metriche, on-page, GEO/AEO, audit, schema, pSEO, IA, hreflang, topic-cluster e Google A…. Istruzioni: `read /var/www/hal_gateway/agents/a-seozoom/SKILL.md`
- **a-wordpress** — Analizza installazioni WordPress specifiche e sviluppa, mantiene e revisiona plugin (stabili e migrate). Istruzioni: `read /var/www/hal_gateway/agents/a-wordpress/SKILL.md`
- **charts** (in a-design) — Data Visualization integrata in a-design: scelta del tipo, encoding visuale, implementazione (SVG/D3/canvas/HTML) e QA. `read /var/www/hal_gateway/agents/a-design/charts/SKILL.md`
- **enrichment** (in a-b2b) — Contact/account enrichment B2B: dual entry (CRM cohort + domain-first), ICP/fit gates, HubSpot → Apollo → LeadMagic → SQLite master, lead-research ou…. `read /var/www/hal_gateway/agents/a-b2b/enrichment/SKILL.md`
- **gherkin** (in a-product) — QA Lead / BDD Spec integrato in a-product: suite Gherkin da jtbd seeds, inventory UI/IO, journey E2E, expand edge, /cover, add-scenario da NL, /secur…. `read /var/www/hal_gateway/agents/a-product/gherkin/SKILL.md`
- **illustrator** (in a-design) — Genera illustrazioni coerenti orchestrando stile-visivo, prompt-composizione, preview-render e qa-artefatti. `read /var/www/hal_gateway/agents/a-design/illustrator/SKILL.md`
- **jtbd** (in a-product) — Job Analyst / JTBD integrato in a-product: Jobs-To-Be-Done job-first, ODI needs/unmet, continuity di flusso, job stories e scenario seeds per BDD;. `read /var/www/hal_gateway/agents/a-product/jtbd/SKILL.md`
- **learn** (in a-agentzero) — Slash /learn con tripla modalità: /learn ? illustra gli apprendimenti dalla conversazione o sessione corrente;. `read /var/www/hal_gateway/agents/a-agentzero/learn/SKILL.md`
- **personas** (in a-product) — User Researcher integrato in a-product: definisce personas da PRD/mockup con intervista PO, verifica journey coherence vs mockup/PRD, aggiunge person…. `read /var/www/hal_gateway/agents/a-product/personas/SKILL.md`
- **sync** (in a-agentzero) — Sincronizza agenti HAL L0/L1 (deploy) e comandi L0 ereditabili;. `read /var/www/hal_gateway/agents/a-agentzero/sync/SKILL.md`
- **uiux** (in a-design) — UI/UX per siti statici e shell pagina integrato in a-design: stack M3/vanilla CSS, accessibilità WCAG, layout editoriale, pattern guida/chrome comuni…. `read /var/www/hal_gateway/agents/a-design/uiux/SKILL.md`
- **gdrive-sync-safe** — Guide to safely manage local Google Drive mirrors and prevent IDE freezes or recursive index locking. `read /var/www/hal_gateway/agents/gdrive-sync-safe/SKILL.md`
- **laya** — Interfaccia per Laya System 1: routing di categorie, choice tra opzioni, score euristico di rischio o aderenza, confidence 0-100%, context 0-100%, no…. `read /var/www/hal_gateway/agents/project-skills/laya/SKILL.md`
- **harness-hal** (solo gateway) — Delta harness per HAL Gateway: Platform API root (Makefile specchio CI), path artefatti, profile bootstrap standard, N/A documentati (int/e2e/parity)…. `read /var/www/hal_gateway/agents/project-skills/harness-hal/SKILL.md`
<!-- END hal-contract -->
# Stili di Attaccamento Wiki — Regole di progetto

## Contesto del Progetto

Questo è un progetto per una webapp PWA statica mobile-first sugli stili di attaccamento.

**Dominio canonico:** `https://stiliattaccamento.com` (unico; non usare `.it`). SEO/GEO L2: `.agents/skills/seozoom-stiliattaccamento/SKILL.md`.

### Stack Tecnologico
- **Frontend**: HTML5, CSS3, JavaScript (vanilla, ES6+)
- **Hosting**: Cloudflare Pages
- **Dominio**: stiliattaccamento.com (`scripts/seo-config.js`)
- **Design System**: Material Design M3 (Material You)
- **Tema**: Light mode (default e unico), colori pastello naturali verde-beige
- **Organizzazione**: Wiki-style con homepage
- **Argomento**: Stili di attaccamento (teoria di Bowlby e Ainsworth)
- **SEO/AI**: Schema.org markup per ottimizzazione
- **Immagini**: Generate via LLM (API credentials in .env)

### Struttura Repository
- `docs/`: Documenti di specifica (.md e .pdf)
- `jtbd/`: Personas e job stories (.md)
- `public/`: File statici del sito (HTML, CSS, JS) - pubblicati su Cloudflare Pages

## Regole di Codice

### HTML5
- Usa sempre HTML5 semantico (`<header>`, `<nav>`, `<main>`, `<article>`, `<section>`, `<footer>`)
- Aggiungi attributo `lang="it"` all'elemento `<html>`
- Implementa Schema.org markup per ogni pagina (Article, FAQPage, BreadcrumbList, etc.)
- Usa attributi ARIA per accessibilità (`aria-label`, `aria-describedby`, etc.)
- Validazione HTML5: tutti i file devono essere validi secondo W3C
- **⚠️ OBBLIGATORIO per Nuove Pagine HTML**: Ogni nuova pagina DEVE includere almeno 2 immagini generate via Qwen API (vedi sezione "Immagini Obbligatorie" sotto)

### CSS3
- **Mobile-first**: Scrivi CSS per mobile, poi usa media queries per desktop
- Usa CSS custom properties (variabili) per:
  - Colori (light mode)
  - Spacing (rem/em)
  - Typography scale
- **Material Design M3**: Segui le linee guida Material You
  - Usa colori pastello naturali verde-beige
  - Light mode è l'unica modalità disponibile (forzata)
  - Contrasti ottimizzati per WCAG AA compliance (4.5:1 minimo)
- Metodologia: BEM per naming classi
- Nessun framework CSS esterno (solo vanilla CSS3)
- Usa `rem` e `em` invece di `px` quando possibile

### JavaScript
- Vanilla JavaScript ES6+ (nessun framework o libreria esterna)
- Usa `const` e `let`, mai `var`
- Funzioni arrow quando appropriato
- Codice modulare: separa in moduli riutilizzabili
- **Consenso cookie/analytics**: sorgente `site-notice.js`, incluso in `site.min.js` via `build-js.js`; non usare file o URL separati con `cookie` nel nome (blocco ad blocker); BEM `.site-notice*`
- Service Worker per funzionalità PWA
- Gestione errori: usa try/catch appropriatamente
- Commenti JSDoc per funzioni complesse

### PWA Requirements
- `manifest.json` con metadata appropriati
- Service Worker (`public/sw.js`) per offline functionality
  - Precache **best-effort** (`Promise.allSettled`); evitare `cache.addAll()` su URL bloccabili
  - Non precachare script consent/analytics; bump `CACHE_NAME` ad ogni modifica SW
- Icons in vari formati (192x192, 512x512)
- Install prompt per mobile e desktop

### SEO e AI Optimization
- Schema.org markup strutturato su ogni pagina
- Meta tags appropriati (`description`, `og:title`, `og:description`, etc.)
- Structured data per:
  - Articles (wiki pages)
  - FAQ sections
  - Breadcrumbs
  - Person (autori)
- Contenuti ottimizzati per AI: linguaggio chiaro, ben strutturato

## Convenzioni di Naming

- **File**: kebab-case (`test-autovalutazione.html`)
- **Classi CSS**: BEM (`wiki-article__title--highlighted`)
- **Variabili JS**: camelCase (`userAttachmentStyle`)
- **Costanti JS**: UPPER_SNAKE_CASE (`API_BASE_URL`)
- **ID HTML**: kebab-case (`quiz-container`)

## Formattazione

- Indentazione: 2 spazi (no tab)
- Fine riga: LF (Unix)
- Encoding: UTF-8
- Max lunghezza riga: 100 caratteri
- Rimuovi trailing whitespace

## Organizzazione File

### Struttura `public/`
```
public/
├── index.html              # Homepage wiki
├── css/
│   ├── main.css            # Stili principali (sorgente)
│   ├── pages-*.css         # CSS per tipo pagina (sorgente)
│   ├── site.min.css        # Bundle core (build)
│   └── site-*.min.css      # Bundle per pagina (build)
├── js/
│   ├── site.min.js         # Bundle script globali (build)
│   ├── template-loader.js  # Footer async, init nav/breadcrumb
│   ├── breadcrumb-generator.js
│   ├── theme.js            # Light mode forzato
│   ├── mobile-menu.js      # Menu hamburger
│   ├── nav-highlight.js    # Evidenziazione nav attiva
│   ├── site-notice.js      # Consenso cookie/analytics (sorgente; bundled in site.min.js)
│   ├── ga4.js              # Google Analytics 4 (post-consenso, test)
│   ├── pwa.js              # Registrazione Service Worker
│   ├── test-surveyjs.js    # Quiz SurveyJS
│   ├── mappa-personale.js  # Radar chart Chart.js
│   ├── modules/            # Moduli condivisi (es. mappa-dimensions.js)
│   └── archive/            # Codice legacy (es. main.legacy.js)
├── fonts/                  # Lato + Playfair self-hosted (woff2)
├── templates/              # Header, footer, topbar (header/topbar inlined via inject-shell)
├── _headers                # Cache Cloudflare
├── images/                 # Immagini statiche
├── icons/                  # PWA icons (192, 512)
├── pagefind/               # Indice ricerca Pagefind (build; committare)
├── manifest.json
├── sw.js
├── robots.txt
├── sitemap.xml
└── llms.txt
```

## Design System

### Material Design M3
- Usa Material You color system
- Light mode: unica modalità disponibile (forzata in `theme.js`)
- Background chiaro, colori pastello verde-beige per accent
- Typography: Material Design type scale
- Spacing: Material Design spacing scale (4dp grid)

### Responsive Breakpoints
```css
/* Mobile first */
/* Default: mobile (< 600px) */
@media (min-width: 600px) { /* Tablet */ }
@media (min-width: 960px) { /* Desktop */ }
@media (min-width: 1280px) { /* Large desktop */ }
```

## Contenuti

**Guida canonica:** [`docs/design/tone-of-voice.md`](docs/design/tone-of-voice.md). Skill operativa: `.agents/skills/content-voice/SKILL.md`. Brand: `.agents/brands/stiliattaccamento.md`.

### Tono di Voce e Stile Umano

**REGOLA FONDAMENTALE**: Tutti i testi devono sembrare scritti da una persona, non da un'intelligenza artificiale.

#### Come scrivere testi umani e naturali:

1. **Variazione sintattica**: Alterna frasi brevi e lunghe. Evita strutture ripetitive.
   - ❌ "L'attaccamento sicuro è importante. L'attaccamento sicuro permette di esplorare. L'attaccamento sicuro crea fiducia."
   - ✅ "L'attaccamento sicuro è importante perché permette di esplorare il mondo con fiducia. Quando senti di avere una base solida, tutto cambia."

2. **Usa il linguaggio quotidiano**: Scrivi come parleresti a un amico che chiede consiglio, non come in un manuale tecnico.
   - ❌ "Si suggerisce di implementare le seguenti strategie comportamentali..."
   - ✅ "Puoi provare questo. Funziona per molte persone."

3. **Imperfetta ma autentica**: Le persone usano frasi incomplete, parentesi, pause. Questo è OK quando appropriato.
   - ✅ "Quando succede questo... beh, è normale sentirsi così. Davvero."

4. **Evita pattern riconoscibili da IA**:
   - ❌ "È importante notare che..." / "Vale la pena ricordare che..."
   - ❌ Elenchi infiniti tutti con la stessa struttura
   - ❌ Conclusione sempre con "ricorda che..."
   - ✅ Scrivi in modo diretto, senza prefazioni eccessive

5. **Empatia concreta, non generica**:
   - ❌ "Comprendiamo le tue difficoltà"
   - ✅ "Probabilmente ti senti sopraffatto in questo momento. È normale."

6. **Esempi personali e specifici**:
   - ❌ "Alcune persone potrebbero provare..."
   - ✅ "Magari ti è capitato di pensare 'ok, questa volta funzionerà' e poi..."

### Formattazione Testi e Maiuscole

**Maiuscole negli Header e Titoli**:

- Usa Title Case naturale, NON Title Case forzato:
  - ❌ "Dall'Indipendenza Solitaria alla Connessione Sicura"
  - ✅ "Dall'indipendenza solitaria alla connessione sicura" 
  - ✅ "Dall'Indipendenza solitaria alla connessione sicura" (se il contesto richiede maggiore enfasi, al massimo)

- Regola generale: Prima lettera maiuscola, resto minuscole (tranne nomi propri)
  - ✅ "Quando cercare aiuto"
  - ✅ "Come supportare il partner"
  - ✅ "I 4 stili base" (non "I 4 Stili Base")
  - ✅ "Esercizi pratici" (non "Esercizi Pratici")

- Eccezioni (usa maiuscole SOLO quando necessario):
  - Nomi propri: "Bowlby", "Ainsworth", "Italia"
  - Termini tecnici standard: "Schema.org", "Material Design M3"
  - Acronimi: "AI", "PWA", "HTML5"

- Negli header di profili (h1/h2 per stili):
  - ✅ "Ansioso alto" o "ANSIOSO ALTO" (solo se è uno stile distintivo del sito)
  - ❌ "ANSIOSO ALTO" in ogni header se non serve enfasi visiva

**Frasi e Paragrafi**:

- Scrivi frasi che un essere umano scriverebbe naturalmente:
  - Variano in lunghezza (alcune corte, altre più lunghe)
  - Hanno flusso naturale, non rigide
  - Usano connettivi vari ("però", "anche se", "mentre", "quando")
  - Evitano ripetizioni meccaniche della stessa struttura

- I paragrafi non devono sembrare "template riempiti":
  - ❌ Ogni paragrafo inizia con "L'attaccamento [stile] è caratterizzato da..."
  - ✅ Variano l'inizio: "Se hai questo stile...", "Quando senti...", "Capita spesso che..."

### Linguaggio
- Tutto in italiano
- **Linguaggio inclusivo**: Usa sempre termini neutri (persona, partner, chi) invece di riferimenti di genere quando non necessari
- **Terminologia**: Usa sempre "Oscillante" invece di "Disorganizzato" in tutti i contenuti
- Linguaggio chiaro e accessibile
- Evita jargon senza spiegazione
- Tone: compassionevole, non giudicante
- Focus su consapevolezza, non "guarigione"
- **Scrivi come una persona, non come un manuale o un assistente AI**

### Schema.org per Wiki
Ogni pagina wiki deve includere:
```json
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Titolo articolo",
  "description": "Descrizione",
  "author": {
    "@type": "Person",
    "name": "Nome autore"
  },
  "datePublished": "YYYY-MM-DD",
  "dateModified": "YYYY-MM-DD"
}
```

## Best Practices

### Performance
- Pipeline build: `npm run perf` — `build:css` → `build:js` → `inject-shell` → `inject-analytics` → `inject-wiki-tabs` → `inject-performance` → **`inject-search`** → **`minify:static`** → **`build:search`**
- **Ordine obbligatorio:** tutti gli inject **poi** `minify:static` **poi** `build:search` (Pagefind indicizza l'HTML finale; invertire reintroduce drift)
- **Deploy produzione:** `npm run deploy` (perf + commit artefatti `public/` + push) o comando `/deploy` — vedi `.agents/commands/deploy.md`
- **Cache-bust:** incrementare `CSS_VERSION` / `JS_VERSION` in `scripts/lib/asset-version.js` ad ogni deploy che modifica CSS o JS; poi `npm run perf` (propaga `?v=` su tutte le HTML). CSS/JS hanno cache `immutable` 1 anno in `_headers`
- Ricerca interna: Pagefind Component UI; indice in `public/pagefind/`; `Disallow: /pagefind/` in `robots.txt`; playbook `.agents/skills/seozoom-stiliattaccamento/pagefind-seo-geo.md`
- Minifica CSS e JS per produzione (`build-css.js`, `build-js.js`)
- Ottimizza immagini (WebP, varianti responsive via `optimize-images.js`)
- Lazy loading per immagini
- Preload per risorse critiche (font, hero LCP su homepage)
- Header/topbar inlined via `inject-shell.js` (zero CLS)
- Cache edge: `public/_headers` (Cloudflare Pages)

### Accessibilità
- WCAG 2.1 AA compliance
- Contrast ratio minimo 4.5:1 per testo
- Keyboard navigation funzionante
- Screen reader friendly (ARIA labels)

### Sicurezza
- Non committare file `.env` (solo `.env.example`)
- Sanitizza input utente
- HTTPS only (Cloudflare Pages)
- Content Security Policy headers

## Workflow

### Quando Creare Nuovi File
1. Nuova pagina wiki → nuovo file HTML in `public/`
   - **OBBLIGATORIO**: Aggiungi almeno 2 prompt in `scripts/prompts.json`
   - **OBBLIGATORIO**: Genera immagini con `node scripts/generate-images.js --page=nome-pagina.html`
   - **OBBLIGATORIO**: Inserisci immagini nell'HTML con tag `<figure>` completo (img + figcaption)
   - Dopo SEO e contenuto: `npm run seo && npm run perf && npm run inject-a11y`
2. Nuovo componente → aggiungi CSS in `main.css` o `pages-*.css` e JS in `modules/`; poi `npm run perf`
3. Nuova immagine → usa sempre il processo di generazione Qwen (vedi sezione "Immagini Obbligatorie")

### Quando Modificare File Esistenti
- Aggiorna documentazione se cambi funzionalità
- Mantieni retrocompatibilità quando possibile
- Testa su più browser prima di commit
- Dopo modifiche CSS/JS/templates: `npm run perf` e committa artefatti generati (incluso `public/pagefind/` se cambia l'indice)
- Dopo modifiche a `templates/header.html` o `topbar.html`: `npm run inject-shell` (o `npm run perf` completo)
- **Git hooks** (`scripts/git-hooks/`, via `npm install` → `prepare`): pre-commit restage `public/` e `public/pagefind/` se sorgenti build cambiano; **pre-push non esegue `perf`** — usa `npm run deploy` per push produzione

### Pagine legali
- **File:** `public/privacy-policy.html`, `public/cookie-policy.html`, `public/termini-condizioni.html`
- **Contatti canonici:** aggiornare solo in Privacy Policy (`#chi-siamo`, `#contatti`); Cookie Policy e Termini rimandano lì — non duplicare
- **Titolare del trattamento:** Carlo Gandolfo · `ciao@carlogandolfo.it` · Milano, Lombardia (Italia)
- **Mai** placeholder tipo «se disponibile» o email/form inventati
- Ad ogni modifica: aggiornare data visibile in pagina **e** `dateModified` nel JSON-LD Schema.org

## Note Speciali

### Immagini Obbligatorie per Nuove Pagine HTML ⚠️

**REGOLA FONDAMENTALE**: Ogni nuova pagina HTML DEVE includere almeno 2 immagini generate via Qwen Text2Image API.

#### Processo Obbligatorio:

1. **Pianifica le Immagini**:
   - Identifica almeno 2 sezioni chiave (dopo h1/h2 principali, in card importanti)
   - Immagini devono essere: astratte, surrealiste, NON fotorealistiche, colori pastello, accoglienti

2. **Aggiungi Prompt in `scripts/prompts.json`**:
   ```json
   {
     "nuova-pagina.html": {
       "posizione-1": {
         "prompt": "Abstract surrealist composition, soft pastel colors, welcoming atmosphere, non-photorealistic, dreamlike quality, representing [concetto]",
         "position": "after-h2-sezione-principale",
         "alt": "Descrizione accessibile in italiano",
         "figcaption": "Didascalia opzionale"
       }
     }
   }
   ```

3. **Genera le Immagini**:
   ```bash
   node scripts/generate-images.js --page=nuova-pagina.html
   ```

4. **Inserisci nell'HTML**:
   ```html
   <figure class="wiki-image">
     <img src="images/nuova-pagina-posizione-1.webp" 
          alt="[alt text]" 
          loading="lazy"
          class="wiki-image__img">
     <figcaption class="wiki-image__caption">[figcaption]</figcaption>
   </figure>
   ```

#### Requisiti Immagini:
- **Stile**: Astratte, surrealiste, NON fotorealistiche
- **Palette**: Colori pastello, accoglienti
- **Dimensioni**: 800x600px, formato WebP
- **Alt text**: Obbligatorio, descrittivo, in italiano
- **Figcaption**: Opzionale ma consigliato per contesto

#### Prompt Template:
Inizia sempre con: "Abstract surrealist" o "Abstract"
Include sempre: "soft pastel colors", "non-photorealistic", "welcoming" o "embracing"
Descrivi il concetto in modo astratto (es. "flowing shapes", "dreamlike quality")

### Immagini LLM
- Le immagini vengono generate via Qwen Text2Image API (NON altri LLM)
- Credenziali API in `.env` (non committare)
- Usa variabili d'ambiente per API keys (`QWEN_API_KEY`, `QWEN_API_URL`)
- Script di generazione: `scripts/generate-images.js`
- File prompt: `scripts/prompts.json`
- Output: `public/images/{page}-{position}.webp`
- Opzioni script: `--page=`, `--position=`, `--force`, `--limit=N`
- Vedi `scripts/README.md` per documentazione completa

#### Carte tarocchi (12 profili)
- Skill: `.agents/skills/illustrator-stiliattaccamento/SKILL.md`; style file: `.agents/illustration-styles/stiliattaccamento-tarocchi.md`
- **Mai** testo, numeri o cornici nell'immagine; titoli arcana solo in HTML (`figcaption`)
- **Mai** «tarot card» / «Marseille style» nei prompt — usare illustrazione full-bleed verticale
- Rigenerazione: `node scripts/generate-images.js --page=profili/...html --position=tarocchi --force`
- Verticale: API `928*1664`, output `600*800` webp (`vertical: true` in `prompts.json`)

### Cloudflare Pages
- Build command: nessuno (file statici pre-buildati in repo)
- Pre-deploy: `npm run deploy` (o `npm run perf` + commit + push; `npm run seo` se HTML/meta cambiati)
- Output directory: `public/`
- Cache headers: `public/_headers`
- Deploy automatico da branch `main`

## Checklist Pre-Commit

- [ ] Codice formattato correttamente
- [ ] HTML valido (W3C validator)
- [ ] **Se nuova/modificata pagina HTML: almeno 2 immagini generate e incluse**
- [ ] **Immagini con alt text descrittivo e figcaption quando appropriato**
- [ ] CSS mobile-first
- [ ] JavaScript senza errori console
- [ ] Schema.org markup presente
- [ ] Se modificate pagine legali: contatti e date aggiornati in `privacy-policy.html`
- [ ] Light mode verificato
- [ ] PWA manifest aggiornato
- [ ] Nessun file `.env` committato
- [ ] Dopo modifiche CSS/JS/templates: bump `scripts/lib/asset-version.js` se cambiano bundle; `npm run perf` eseguito e artefatti committati (incluso `public/pagefind/` se l'indice search cambia)
- [ ] PageSpeed Insights mobile ≥ 90 (CLS ≤ 0.1) su pagine modificate
- [ ] Test su mobile e desktop

## Domande Frequenti

**Q: Posso usare un framework CSS?**
A: No, solo vanilla CSS3 per mantenere il bundle size minimo.

**Q: Devo supportare IE11?**
A: No, solo browser moderni (ultime 2 versioni).

**Q: Come gestisco le immagini generate da LLM?**
A: Usa lo script `scripts/generate-images.js` che legge le credenziali da `.env`. Aggiungi i prompt in `scripts/prompts.json`, poi esegui lo script per generare. Vedi `scripts/README.md` per dettagli.

**Q: Sono obbligato a includere immagini in nuove pagine HTML?**
A: Sì, OBBLIGATORIO. Ogni nuova pagina HTML deve avere almeno 2 immagini generate via Qwen API. Vedi sezione "Immagini Obbligatorie" in questo file e `CONTRIBUTING.md` per il processo completo.

---

**Ricorda**: 
- Questo progetto promuove consapevolezza, non "guarigione". Il linguaggio deve essere compassionevole e non giudicante.
- **Usa sempre linguaggio inclusivo** con termini neutri (persona, partner, chi).
- **Sostituisci sempre "Disorganizzato" con "Oscillante"** in tutti i contenuti.

