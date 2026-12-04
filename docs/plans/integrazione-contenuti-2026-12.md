# Piano di integrazione contenuti — Give and Take, Quiet, saggezza contemplativa

> **Stato:** approvato il 2026-12-03, implementazione non ancora iniziata.
> **Principio:** innesti, non riscritture. 4 pagine nuove nei cluster esistenti +
> touchpoint brevi (box/h2 finali). Nessun paragrafo esistente viene riscritto.
> **Tono:** canonical `docs/design/tone-of-voice.md` — compagno di viaggio, EFT
> ("il nemico è il ciclo"), consapevolezza non guarigione, "oscillante" mai
> "disorganizzato".

---

## 1. I 5 insegnamenti del video (estratti via STT, non da riassunti)

Fonte: *"Come rispondere agli attacchi verbali | 5 insegnamenti buddisti sulla
comunicazione"* — La Via del Buddha, YouTube, 17:13
(https://youtu.be/J1vIpnM4beo). Trascrizione con faster-whisper small (int8, IT);
timestamp verificati. I termini Pali sono corretti a mano (il modello renderizza
"samma vaka" etc.).

| # | Insegnamento | Da (mm:ss) | Nucleo |
|---|---|---|---|
| 1 | **Ascoltare con presenza totale** | 2:11 | Prima della parola retta (sammā vācā) c'è la presenza mentale (sammā sati). La maggior parte non ascolta: aspetta il turno. Ascoltare tono, postura, respiro; creare silenzio interiore; pratica: tornare al respiro mentre l'altro parla, ascoltare anche il non detto. |
| 2 | **Parlare dalla verità senza ferire** | 4:42 | Le tre porte: è vero? è necessario? è gentile? "La verità senza compassione è crudeltà, la compassione senza verità è codardia". Osservazione vs giudizio ("quando hai fatto X mi sono sentito Y"). Linguaggio dell'io. Musāvāda veramaṇī: parola falsa include esagerare, manipolare, dire ciò che l'altro vuole sentire per paura del conflitto o bisogno di approvazione. |
| 3 | **Il silenzio come comunicazione** | 7:31 | Non tutti i pensieri diventano parole. Il silenzio non è assenza ma presenza piena. "Non devi rispondere a ogni provocazione, giustificarti, convincere nessuno". Pratica: un respiro prima di rispondere — la parola nasce da reattività o saggezza? "Parla quando le tue parole sono migliori del silenzio". |
| 4 | **Riconoscere le emozioni dietro le parole** | 10:15 | "La rabbia è sempre una sofferenza mascherata" (è EFT: emozione secondaria sopra primaria). Di fronte a un attacco: non difendersi, nominare il dolore dietro («percepisco tanta paura nelle tue parole»). Non è accettare l'abuso: rispondere dalla comprensione invece che dalla reattività. Prima di parlare: cosa sento davvero io? |
| 5 | **Comunicazione come ponte, non muro** | 12:41 | Mettā: parlare per connettere, non per vincere. Cercare punti di contatto, vedere l'altro come compagno di viaggio. Pratica prima di una conversazione difficile: pausa, attenzione al cuore, «come posso dire questo in modo che l'altro si senta visto, anche senza accordo?». Vulnerabilità: condividere emozioni non solo pensieri, dire "mi dispiace" e "ho bisogno di aiuto" — "non è debolezza, è la forza di essere autentici". |

Chiusura del video: "la comunicazione consapevole è una pratica, non una
destinazione... ci saranno giorni in cui reagirai: va bene, tornare alla
consapevolezza". → risuona con "Quando ricadi" di `approfondimenti/crescita.html`:
usare questo aggancio letterale nella pagina.

**Bonus EFT:** l'insegnamento 4 coincide con la teoria delle emozioni
secondarie di Johnson già adottata dal sito — presentarli come conferma
reciproca ("la tradizione contemplativa dice in 2500 anni ciò che l'EFT
osserva in studio").

## 2. Wu Wei — ponte implicito (decisione utente 2026-12-03)

Niente capitolo dedicato, niente lezione comparativa buddhismo/taoismo.
Il wu wei ("non forzare") è **già implicito** nel video: il respiro prima di
rispondere, il non convincere nessuno, la wave che si posa da sola. Nel piano:

- Una sola **box "Curiosità"** in `saggezza-contemplativa.html` (~4 righe):
  i taoisti lo chiamano wu wei — agire senza forzare; aggancio alla pausa
  dell'insegnamento 3. Attribuzione corretta al taoismo nella box stessa,
  senza farne una sezione.
- Voce di glossario in `risorse.html` (wu wei + dukkha, anicca, anatta,
  tathatā, satori, brahmavihāra, retto parlare, spiritual bypassing).
- Curiosità che apre al taoismo come prospettiva futura (vedi §5), non come
  contenuto di questa fase.

## 3. Le 4 pagine nuove

### Fase 1 — `libri/` (priorità approvata)

**`libri/give-and-take.html`** — Adam Grant (2011, 3ª ed. 2024 "Give and Take 3.0")
- Schema `Book` + `Person` (autore); template identico alle pagine libri esistenti:
  *Perché leggerlo su questo sito / Concetti chiave / Per chi è utile /
  Collegamenti nel sito / Altri libri*.
- Angoli: ansioso = **datore compulsivo** (dare per comprare sicurezza, poi
  risentimento; "self-sacrificing giver"), evitante = **refrattario allo
  scambio** (non dare per non dover ricevere), secure = **other-centered giver**
  con confini; taker/matcher come strategie leggibili senza condanne.
- Link interni: `approfondimenti/lavoro.html` (hub), `amicizie.html`,
  `finanze.html`, `dinamiche-coppia.html`, `profili/ansioso-medio.html`.
- 2 immagini Qwen (prompt astratti: mani/scambio di semi luminosi; equilibrio
  dinamico di forme pastel — niente testo).

**`libri/quiet.html`** — Susan Cain (2012)
- Angolo differenziante: **l'introversione è temperamento, l'evitamento è
  difesa**. Box "In pratica": «Questa solitudine ti ricarica o ti protegge?».
  Cenni: free trait theory (Brian Little), "restorative niche".
- Link interni: `profili/evitante-alto.html` (L'Eremita — aggancio naturale),
  `lavoro.html` (open space), `amicizie.html`, `crescita.html`.
- 2 immagini Qwen: guscio/porta socchiusa con luce pastello; soglia e confine
  morbido.
- Aggiornare i blocchi "Altri libri" delle pagine libri affini.

### Fase 2 — `approfondimenti/`

**`approfondimenti/comunicazione-consapevole.html`** — Attaccamento e parola consapevole
- H1: *Come rispondere quando le parole feriscono* (natural case, Title case ok).
- Struttura da verticale tematica: box "In pratica" in testa → 5 h2 (uno per
  insegnamento, rielaborati in parole nostre: mai riassunto testuale del video)
  → h2 "Il ciclo che risponde" (attaccamento × comunicazione: ansioso prepara la
  controreplica, evitante muro di silenzio, oscillante alternativa dei due;
  secure = pausa) → FAQ (4-5 domande GEO: "come rispondere a un attacco verbale",
  "sileno punitivo", "dirlo senza ferire") → Riferimenti con link al video e
  canale citati → Altri approfondimenti.
- Schema: `Article` + `FAQPage` + breadcrumb come le sorelle.
- Link: `dinamiche-coppia.html`, `come-supportare-partner.html`, `tradimento.html`,
  `separazione.html`, `crescita.html`.
- 2 immagini Qwen: ponte di forme morbide su acqua pastel; onde che si posano.

**`approfondimenti/saggezza-contemplativa.html`** — Attaccamento e saggezza contemplativa
- H2 per concetto, ognuno: definizione accurata (2-3 righe) → ponte con
  l'attaccamento → micro "nota che…" (la voce "In pratica" del sito):
  - **Dukkha** → l'insoddisfazione di fondo dell'ansioso; "la domanda che non
    si esaurisce".
  - **Anicca** → le onde emotive passano; aggancio diretto a "Quando ricadi".
  - **Anatta** → il ponte più forte: i Modelli Operativi Interni sono una storia
    su di sé a cui ci si aggrappa; "il modello non sei tu" (de-fusione, senza
    banalizzare: anatta ≠ non valere nulla).
  - **Tathatā** → il "così com'è" che collide con la reattività; collegato al
    "paradosso della consapevolezza" di crescita.html.
  - **Satori** → gli "aha moment" del percorso (Fase 2 – sperimentazione).
- Box finale "Curiosità: il non forzare dei taoisti" (wu wei implicito, §2).
- Box "Attenzione al bypass spirituale" (vedi §4, è un guardrail di accuratezza).
- Link: `focusing.html` (gemello), `profili/secure-alto.html` (L'Illuminato),
  `esercizi.html`.
- 2 immagini Qwen: cerchio aperto su campo pastello; foglie/luce che attraversa.
- Schema: `Article` + `FAQPage` ("Il buddhismo dice di non attaccarsi?").

## 4. Touchpoint leggeri (nessuna riscrittura)

| File | Innesto |
|---|---|
| `approfondimenti/lavoro.html` | h2 "Reciprocità: donatori, prenditori, matcher" (→ give-and-take) + h3 nel blocco evitante "Introversione o isolamento?" (→ quiet) |
| `approfondimenti/amicizie.html` | box "Chi dà e chi riceve?" (→ give-and-take) |
| `profili/evitante-alto.html` | box "Solo per temperamento o per difesa?" (→ quiet) |
| `libri.html` (hub) | +2 card, stesso markup `.book-card` |
| `approfondimenti.html` (hub) | +2 card (Fase 2) |
| `approfondimenti/focusing.html` | paragrafo "radici contemplative del lavoro sul corpo" + link (Fase 2) |
| `dinamiche-coppia.html`, `come-supportare-partner.html` | riga-box "Quando la parola ferisce" (→ comunicazione-consapevole, Fase 2) |
| `profili/secure-alto.html` | box "Impermanenza e suchness" (→ saggezza-contemplativa) |
| `risorse.html` | +10 termini di glossario (Fase 1: 4; Fase 2: 6) |
| `esercizi.html` | box "3 pause per comunicare meglio" (Fase 2, solo se tempo) |
| `llms.txt` | righe nuove nelle sezioni Risorse + terminologia contemplativa (Fase 2) |

## 5. Cosa altro si può integrare (proposte per il futuro)

**Libri candidati (cluster `libri/`):**
- *Nonviolent Communication* — Rosenberg. **Priorità alta**: l'insegnamento 2 del
  video è NVC (osservazione vs giudizio, linguaggio dell'io, bisogno).
- *Radical Acceptance* — Tara Brach: RAIN (Recognize-Allow-Investigate-Nurture) =
  ponte diretto col Focusing del sito.
- *When Things Fall Apart* — Pema Chödrön: groundlessness per separazione/tradimento.
- *The Book of Joy* — Dalai Lama/Tutu: gioia come pratica, eco di satori/secure-alto.
- *Solitude* — Anthony Storr: compagna colta di Quiet (la solitudine che crea).
- *Think Again* / *Originals* — Grant, se si apre un cluster autore.
- *The Drama of the Gifted Child* — Miller: il compiacimento come adattamento
  infantile (già nel DNA del sito con gli archetipi).

**Concetti (estensioni coerenti di saggezza-contemplativa):**
- **La seconda freccia** (Sallatha Sutta): il dolore arriva, la reazione raddoppia
  — mapping perfetto col protest behavior ansioso. Da aggiungere come h2.
- **Upādāna vs attaccamento**: chiarire che in buddhismo "attaccamento" è il
  clinging mentale, in psicologia è il bisogno biologico di legame — disambigua
  la query GEO "buddhismo e attaccamento".
- **I 4 brahmavihāra** × 4 stili: mettā (all'auto-critica dell'ansioso),
  karuṇā, muditā (antidoto al confronto), upekkhā (equanimità ≠ indifferenza).
- **Spiritual bypassing** (Welwood): usare la spiritosità per evitare i bisogni
  di attaccamento ("non ho bisogno di nessuno" = disattivazione evitante
  travestita). **Da includere come sezione difensiva in saggezza-contemplativa**:
  protegge l'accuratezza del sito.

**Pratiche da aggiungere ad esercizi (con le nuove pagine):**
- Filtro delle 3 porte applicato alle critiche ricevute.
- Pausa 90 secondi (l'onda che si posa) per il protest behavior.
- «Come posso dirlo così che tu ti senta visto?» prima delle conversazioni difficili.

**Fonti da citare in fase di scrittura:** TED "The power of introverts" (Cain),
talk TEDx di Grant sul dare, studi su mindfulness e attaccamento adulto (verificarli
alla stesura — non inventare riferimenti), canone Pali per i termini.

**Anti-pattern da NON integrare (fuori tono o non accurati):** legge di
attrazione/manifesting, "narcisista" in chiave pop, astrologia, i 5 linguaggi
d'amore senza caveat scientifici, promesse di illuminazione-guarigione.

## 6. Guardrail di accuratezza

- Il video **non contiene** la parabola del dono rifiutato: non attribuargliela.
- Termini Pali/Sanskriti traslitterati correttamente (sammā vācā, musāvāda
  veramaṇī, tathatā) con nota su lingua d'origine; wuwei/satori sono rispettivamente
  taoista/zen.
- Rielaborazione autonoma dei contenuti: la pagina non riassume il video, lo cita
  come fonte di ispirazione con link e timestamp dei singoli insegnamenti.
- Buddhismo presentato come lente di consapevolezza, mai tecnica terapeutica o
  sostituto della terapia (coerente con "quando cercare aiuto").
- Quiet: introdurre come **differenza**, non come sovrapposizione — l'errore
  comune è scambiare temperamento per pattern di attaccamento.
- Give and Take: Grant è psicologia organizzativa, complementare lessico; l'attaccamento
  spiega il perché, Grant il comportamento.

## 7. Sequenza operativa (da eseguire solo dopo via libera)

**Fase 1 (libri):**
1. `scripts/prompts.json`: chiavi `libri/give-and-take.html` e `libri/quiet.html`
   (2 prompt ciascuna: posizione, alt, figcaption in italiano).
2. `node scripts/generate-images.js --page=libri/give-and-take.html` (+ quiet).
3. Scrivere le 2 pagine sul template libri esistente (Article/Book, breadcrumb
   come sorelle, 2 `<figure class="wiki-image">`).
4. Touchpoint: hub `libri.html` (+2 card), `lavoro.html`, `amicizie.html`,
   `evitante-alto.html`, glossario (4 termini), blocchi "Altri libri".
5. `npm run seo` (sitemap +2 URL) → `npm run perf` (bundle + inject-shell +
   pagefind) → `npm run inject-a11y` → `npm run test:validation`.
6. Verifica manuale: mobile, contrasti, nav attiva, search Pagefind.

**Fase 2 (contemplativo):** stessa sequenza per `comunicazione-consapevole.html`
e `saggezza-contemplativa.html` + touchpoint focusing, dinamiche-coppia,
come-supportare-partner, secure-alto, hub approfondimenti, llms.txt, +6 glossario.

**Fase 3 (opzionale):** NVC, Radical Acceptance, RAIN/adattamenti, seconda freccia.

## 8. Note SEO/GEO (skill seozoom-stiliattaccamento)

- Cluster nuovi nel sottile "consapevolezza" (già presidio): query long-tail
  "buddhismo e attaccamento", "come rispondere a un attacco verbale",
  "introversione o ansia sociale", "adam grant give and take significato".
- FAQPage su entrambe le nuove approfondimenti (GEO-ready, pattern hub money).
- Anchor interne con keyword verso le nuove pagine dai touchpoint (non solo
  "Leggi l'articolo").
- Nessun cambio a `public/_headers`, cache-version solo se bundle modificati.
- Rientra nella strategia llms.txt: aggiornare sezione Pagine principali/Risorse.

---

*Documento generato dalla sessione di analisi 2026-12-03. Riferimenti: transcript
STT in `/tmp/yt-stt/trascrizione.txt` (temporaneo, non nel repo).*
