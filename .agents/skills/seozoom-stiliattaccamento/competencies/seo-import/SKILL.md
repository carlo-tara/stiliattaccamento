---
name: seo-import
kind: competency-override
version: 1.0.0
extends-version: 1.10.13
description: >-
  Delta L2 seo-import Stili di Attaccamento: wrapper accesso diretto per
  SEOZOOM_PROJECT_ID (195573, progetto fuori dashboard), per-URL non-fatali,
  esiti attesi keyword_all 204 e managed batch usabile.
---

# seo-import — delta L2 (Stili di Attaccamento)

Eredita L1 `a-seozoom` → `competencies/seo-import`. Solo **delta**.

## Wrapper progetto (progetto fuori dashboard)

Dal 2026-12 il progetto **non compare più nella lista dashboard** di SeoZoom
(6 progetti listati, nessuno stiliattaccamento) → `seo_import_all.py` fallisce con
`Project not found: StilidiAttaccamento`. Il progetto **esiste ed è accessibile**:
id **195573**, `mainDomain = stiliattaccamento.com`.

Export SeoZoom con il wrapper locale (non chiamare `seozoom_export.py` diretto):

```bash
python3 .agents/skills/seozoom-stiliattaccamento/competencies/seo-import/seozoom_export_id.py \
  --project-root /var/www/stiliattaccamento --force
```

Il wrapper: risolve il progetto per id (`SEOZOOM_PROJECT_ID` in `.env`, default
195573), chiude il modal `#popChose` ("login da altro dispositivo"), rende
**non-fatale** la fase per-URL. Per le fonti analytics lanciare poi
`seo_import_all.py --skip-seozoom` (o i singoli export: il batch `seo/261204/`
le ha già complete).

## Esiti attesi (non bloccare l'analisi su questi)

| Fonte | Esito tipico | Azione |
|-------|--------------|--------|
| globals (ContentGap/_AI, OnPageSEO, competitor) | OK | procedi |
| dashboard (`*_metriche.json` + trend) | OK (≈14 file) | procedi |
| `keyword_all` / per-URL | 204 / `KeyError` → **per-URL = 0** | batch **FAILED (usable)** (contratto L1 § FAILED ma usabile) |
| `monitored` (`getmonitoredkeyfull`) | 401 saltuario | riprova l'export; se manca riusa l'ultimo batch con monitored (260716: 128 righe) |
| GTM | soft-fail `accessNotConfigured` | non blocca (marcatore nel report) |
| GSC/GA4 | 0–2 righe | non è un errore export: traffico reale minimo |

## Lettura valori

Sia 260716 che 261204: `metriche.json` ZA/ZO=0, keyword=0, tutte le monitorate
`POS=51` / `P.M.=101` → sentinelle "mai in SERP / scan non attivo", coerenti con
il progetto fuori dashboard (scansioni ferme). **Non** interpretare 51 come
posizione reale.

## Guardrail

- Il wrapper riusa lo stesso `SEOZOOM_USER` di `.env`; non tocca il canone.
- Non committare `.seozoom/`, `seo/`, log.
- Se il progetto ricomparirà in dashboard, il wrapper resta compatibile (id
  diretto stabile).
