---
name: metriche-analisi
kind: competency-override
version: 1.0.0
extends-version: 1.10.13
description: >-
  Delta L2 metriche-analisi Stili di Attaccamento: script confronto batch,
  sentinel POS=51/P.M.=101, batch usabile con keyword_all assente, baseline
  scorecard seo/261204.
---

# metriche-analisi — delta L2 (Stili di Attaccamento)

Eredita L1 `a-seozoom` → `competencies/metriche-analisi`. Solo **delta**.

## Script confronto batch (per contratto L1)

```bash
python3 .agents/skills/seozoom-stiliattaccamento/competencies/metriche-analisi/seo_compare_batches.py \
  --root /var/www/stiliattaccamento --from 260716 --to 261204
```

Output: `seo/{TO}/comparison-{FROM}-{TO}.json` + `.md` (non sovrascrive un file
esistente con marker «scorecard»).

## Letture specifiche del sito

| Segnale | Dove | Come interpretarlo |
|---------|------|--------------------|
| `POS=51` / `P.M.=101` nelle monitorate | `{domain}_monitored.csv` | **sentinelle** SeoZoom (mai in SERP / scan fermo), NON posizioni reali |
| `metriche.json` ZA/ZO=0, keyword=0 | `dashboard/` | sito non in SERP; coerente con progetto fuori dashboard (2026-12) |
| OnPageSEO `Pos=101`, `SEO=N/A` | `seozoom/` | tutte le 128 kw fuori SERP in entrambi i batch |
| GSC `2 queries` + pos ~70 | `google/` | unica fonte con segnali positivi (head keyword a pos 70-73 vs 88-97 di luglio): **non** è errore export |

ZO non esiste finché non ci sono kw pos 4-20 → **quick win mode** (SKILL.md L2
§ Override): leva = title/meta/FAQPage + internal linking sulle hub money,
non striking distance.

## Batch 261204: usabile

`validate_export.py` segna `FAILED` (keyword_all + per-URL + monitored 401
mancanti), ma globals (ContentGap 8.095, ContentGap_AI 15.001, OnPageSEO 129,
competitor 12) + dashboard 14 file → **usabile** per trend, on-page e gap.
Per confronto keyword: July usa `monitored.csv` 260716; dic usa OnPageSEO
(Pos 101 per tutte → Δ nullo; il delta reale è solo GSC/ContentGap).

## Anti-pattern

- Non citare ZA/ZT/ZS/ZO diversi dai file del batch (anche se 0/null).
- Non trattare ContentGap (pos 101, volume competitor) come ZO rapido.
- Non confrontare i CSV `*_competitor.csv` come «progetto competitor»: qui non
  esiste `seozoom-competitor/` (nessun `SEOZOOM_PROJECT_COMPETITOR`).
