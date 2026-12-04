---
name: illustrator-stiliattaccamento
extends: a-illustrator
version: 1.0.2
extends-version: 1.5.4
description: >-
  Illustrazioni per Stili di Attaccamento — eredita a-illustrator; carte tarocchi
  full-bleed, style file locale, pipeline generate-images.js.
---

# Illustratore — Stili di Attaccamento (L2)

Skill figlia. Eredita `a-agentzero` → `a-illustrator` → **questo file**.

## Progetto

| Campo | Valore |
|-------|--------|
| Nome | stiliattaccamento |
| Working directory | `/var/www/stiliattaccamento` |

## Stile

| File | Path |
|------|------|
| Style file (tarocchi) | `.agents/illustration-styles/stiliattaccamento-tarocchi.md` |
| Brand | `.agents/brands/stiliattaccamento.md` |
| Prompt operativi | `scripts/prompts.json` |

### Delta progetto (solo tarocchi profili)

- **12 asset:** `public/images/profili-{stile}-{livello}-tarocchi.webp` (600×800 webp). Fuori scope: `archetipi-jung-tarocchi.webp`.
- **Vincolo assoluto:** nessun testo, numeri, cornici o layout «carta fisica» nell'immagine. Titoli arcana solo in HTML (`figcaption`, UI mazzo).
- **Anti-pattern prompt:** non usare «tarot card», «Marseille style», «card layout» — usare «full-bleed vertical mystical illustration inspired by [archetype]».
- **Palette dominante** per stile: ansioso `#e88a96`, evitante `#9d8bc4`, sicuro `#7fb89a`, oscillante `#ffc085`.
- **Stile visivo:** surrealista painterly junghiano, non minimalista line-art (sorgente canonica: style file).

## Path e generazione

| Output | Path |
|--------|------|
| Anteprime | `public/images/.previews/` |
| Finali | `public/images/` |
| Raw API | `docs/image-generated/` |

### Comandi

```bash
# Una carta tarocchi
node scripts/generate-images.js --page=profili/ansioso-alto.html --position=tarocchi --force

# Tutte le 12 carte (loop sulle pagine profilo con entry tarocchi in prompts.json)
```

Per `position: tarocchi`, lo script applica automaticamente style anchor, `negative_prompt`, API `928*1664`, output `600*800`, `prompt_extend: false`, `watermark: false`.

## QA post-generazione (obbligatoria)

Dopo ogni render tarocchi, verificare:

- [ ] Nessun testo leggibile o gibberish
- [ ] Nessuna cornice/bordo tipo carta (bianco, oro, lilla)
- [ ] Nessun watermark o firma
- [ ] Composizione full-bleed verticale
- [ ] Archetipo riconoscibile; palette coerente con stile attaccamento

Se bordi sottili persistono: rigenerare con `--force` (max 2 retry). Non ritoccare in post se introduce artefatti.

## Deleghe

| Agente | Quando |
|--------|--------|
| `uiux-designer` | Layout card in `mazzo-tarocchi.html`, aspect-ratio CSS |
| `content-voice` | Alt text e figcaption in italiano |

## Versionamento

CHANGELOG: `.agents/skills/illustrator-stiliattaccamento/CHANGELOG.md`
