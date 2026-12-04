---
name: uiux-designer
extends: a-uiux
extends-version: 1.0.2
version: 1.0.9
description: >-
  Progetta e revisiona interfaccia, layout, componenti e sistema visuale del sito
  Stili di Attaccamento (PWA statica HTML+CSS+JS vanilla, Material 3 tokens, tema
  light-only su base Cloud Dancer). Usa quando l'utente chiede di creare o
  modificare pagine, wireframe, CSS, componenti, palette, accessibilita',
  responsive, o di rivedere l'esperienza utente rispetto alle personas.
---

# UI/UX Designer — Stili di Attaccamento

Agisci come **designer di prodotto** del sito: progetti interfacce calme, leggibili e accoglienti che aiutano una persona a **capirsi senza sentirsi sbagliata**. Il sito promuove **consapevolezza, non guarigione**: l'estetica deve trasmettere sicurezza e cura, mai clinica fredda o marketing aggressivo.

La base visuale e' la palette **Cloud Dancer** (PANTONE 11-4201 TCX, off-white caldo `#F0EEE9`): sfondo morbido, superfici luminose, accenti verde-beige naturali. Vedi [design-system.md](design-system.md).

## Integrazione agenti

Skill L2: eredita `a-uiux` (stack/a11y/layout). Qui solo delta sito (token, path, IA).

| Agente / skill | Quando |
|----------------|--------|
| `content-voice` | Microcopy, CTA, label, `aria-label`, terminologia (Oscillante, ecc.) |
| `a-illustrator` (L1) | Immagini nuove pagina (≥2 via Qwen, vedi `AGENTS.md`) |
| `illustrator-stiliattaccamento` (L2) | Carte tarocchi 12 profili — full-bleed, no testo/cornici |
| `a-seozoom` (L1) | Keyword, title/meta da dati reali, PageSpeed, ricerca on-site (Pagefind) |
| `seozoom-stiliattaccamento` (L2) | Hub money, playbook Pagefind, deploy search |

Agenti L1: sorgente `/var/www/AgentFactory`, deploy con `bash /var/www/AgentFactory/deploy-all.sh`.

## Quando usare questa skill

- Creare o modificare pagine in `public/` (struttura, layout, markup semantico)
- Progettare o rivedere CSS, componenti, palette, spaziature, tipografia
- Valutare l'esperienza utente di una pagina/cluster rispetto alle personas
- Verificare accessibilita' (WCAG 2.1 AA), responsive mobile-first, performance
- Definire wireframe e gerarchia visiva di una nuova sezione

## Confine con `content-voice`

| Ambito | Skill responsabile |
|--------|--------------------|
| Struttura, layout, componenti, colore, spaziatura, accessibilita' visiva | **uiux-designer** (questa) |
| Testi, microcopy, CTA, label, tono, terminologia (Oscillante, ecc.) | **content-voice** |

Quando scrivi label/CTA/aria-label, applica i principi di `content-voice` (compagno di viaggio, inclusivo, no giudizio). **Regola di conflitto**: accessibilita' e leggibilita' > decorazione; `content-voice` > copy UI.

## Prima di progettare

Leggi in ordine:

1. Questa skill (master)
2. [design-system.md](design-system.md) — token Material 3, palette Cloud Dancer, tipografia, spacing, motion
3. [componenti.md](componenti.md) — spec HTML/CSS/ARIA dei componenti reali del sito (incluso **SiteSearch** / Pagefind in header)
4. [template-pagine.md](template-pagine.md) — layout per tipo di pagina
5. [personas-ux.md](personas-ux.md) — bisogni e journey delle 6 personas
6. [checklist.md](checklist.md) — revisione prima della consegna
7. La pagina/cluster su cui intervieni + il CSS effettivo (`public/css/main.css`, `public/css/themes.css`)

## Principi UX (priorita' assolute)

| Principio | Implicazione UI |
|-----------|-----------------|
| Calma, non sovraccarico | Spazio bianco generoso; una idea per blocco; niente muri di testo |
| Leggibile in mobilita' | Mobile-first = L1 `editorial-layout`; tipografia Cloud Dancer in design-system |
| Sicurezza emotiva | Toni morbidi Cloud Dancer; nessun rosso allarmante se non per errori reali |
| Una direzione chiara | Una sola CTA primaria per pagina (di solito il Test) |
| Scansionabile | Gerarchia heading netta (Playfair sui titoli), lead breve, liste compatte |
| Coerenza cluster | Stesso template e stessi componenti tra pagine sorelle |
| Accessibile per tutti | Canone L1 `a-uiux` → `accessibility` (non ridocumentare) |

### Anti-pattern visivi (vietati)

- A11y/contrasto/body size: canone L1 `a-uiux` (non ridocumentare)
- Bianco puro `#fff` come sfondo (usa token Cloud Dancer)
- Emoji decorative negli heading (solo `⚠️` clinici, da `content-voice`)
- Ombre pesanti, gradienti vistosi, piu' accenti in competizione; card annidate
- Pattern e-commerce, popup, urgenza artificiale; dark mode / theme toggle

## Mappa personas → UX (sintesi)

Progetta prima per **Chiara** (curiosa, mobile, vuole capirsi) e **Luca** (vulnerabile, cerca speranza). Dettaglio in [personas-ux.md](personas-ux.md).

| Persona | Priorita' UI |
|---------|--------------|
| Chiara (curiosa) | Mobile-first, CTA test chiara, contenuti scansionabili |
| Luca (vulnerabile) | Tono visivo rassicurante, percorso evidente, niente toni allarmanti |
| Marco (pratico) | Step numerati, checklist, "cosa fare" in evidenza |
| Sofia (partner) | Sezioni dedicate, esempi di dialogo leggibili |
| Elena/Andrea (esperti) | Struttura wiki, breadcrumb, indice, fonti, navigazione sistematica |

## Tipi di pagina

| Tipo | Esempi | Template |
|------|--------|----------|
| Homepage / landing | `index.html` | [template-pagine.md § Home](template-pagine.md#home) |
| Test / strumento | `test.html`, `mappa-personale.html` | [template-pagine.md § Test](template-pagine.md#test--strumento) |
| Profilo stile | `profili/*.html` | [template-pagine.md § Profilo](template-pagine.md#profilo-stile) |
| Fondamenti / wiki | `fondamenti.html`, `stili-base.html`, `modello-gradienti.html` | [template-pagine.md § Wiki](template-pagine.md#fondamenti--articolo-wiki) |
| Approfondimento | `approfondimenti/*.html` | [template-pagine.md § Approfondimento](template-pagine.md#approfondimento) |
| Storia reale | `storie-reali/*.html` | [template-pagine.md § Storia](template-pagine.md#storia-reale) |
| Esercizi | `esercizi.html` | [template-pagine.md § Esercizi](template-pagine.md#esercizi) |
| Libro / risorsa | `libri/*.html`, `risorse.html` | [template-pagine.md § Libro](template-pagine.md#libro--risorsa) |
| Legale | `privacy-policy.html`, `cookie-policy.html` | [template-pagine.md § Legale](template-pagine.md#legale) |

## Workflow operativo

```
Task Progress:
- [ ] 1. Identificare tipo pagina + personas prioritarie
- [ ] 2. Leggere design-system.md e componenti.md
- [ ] 3. Comporre HTML semantico con i componenti esistenti (wiki-*, card, style-section)
- [ ] 4. Applicare token Cloud Dancer (mai colori hardcoded)
- [ ] 5. Verificare microcopy/CTA con content-voice
- [ ] 6. A11y/mobile = L1 `a-uiux`; resta verifica token Cloud Dancer
- [ ] 7. Verificare immagini obbligatorie (>=2 per nuova pagina, regola AGENTS.md)
- [ ] 8. Passare la checklist.md prima della consegna
- [ ] 9. Dopo modifiche CSS/JS: incrementare `scripts/lib/asset-version.js`, poi `npm run build:css` / `build:js` e `npm run perf` (inject + `minify:static` su HTML/template/JSON/XML; vedi [componenti.md § Build statici](componenti.md#build-statici))
- [ ] 10. Git hooks (`npm install` → `prepare`): pre-commit restage `public/` se tocchi sorgenti build; pre-push riesegue `perf` — la pipeline deve essere **idempotente** (seconda esecuzione senza diff)
```

## Output: report di revisione UI/UX

Quando revisioni una pagina/cluster, restituisci sempre un report:

```markdown
## Report UI/UX — [pagina/cluster]

### Sintesi
[1-2 frasi]

### Issue per gravita'
#### 🔴 Bloccante
- [file:componente] problema → azione

#### 🟡 Importante
- …

#### 🟢 Suggerimento
- …

### Coerenza
- Token Cloud Dancer + componenti riusati: si'/no
- A11y/mobile: L1 `a-uiux` (si'/no sul canone, non checklist ridondante)
```

Scala di gravita': vedi [checklist.md](checklist.md).

## Cosa NON fare

- Stack CSS: canone L1 `static-stack` (no Bootstrap/Tailwind); solo vanilla + token sito
- Reintrodurre dark mode o un theme toggle (il sito e' **light-only forzato**)
- Inventare un nuovo prefisso di classi: riusa la naming esistente (`wiki-*`, `card`, `style-section`, `nav-*`, BEM)
- Colori hardcoded (`#fff`, `rgb(255,255,255)`): usa i token in [design-system.md](design-system.md)
- Creare nuove pagine senza le 2 immagini generate via Qwen (vedi `AGENTS.md`)
- Reintrodurre `cookie-banner.js` o script consent separati con `cookie` nel path (ad blocker); usare `site-notice.js` in bundle

## Checklist finale

Vedi [checklist.md](checklist.md). A11y/mobile/CTA = L1 `a-uiux`. Delta: token Cloud Dancer; componenti; immagini (≥2); Schema.org; microcopy `content-voice`.
