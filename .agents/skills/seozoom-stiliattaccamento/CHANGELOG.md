# Changelog

Tutte le modifiche rilevanti a **seozoom-stiliattaccamento** sono documentate in questo file.

Formato basato su [Keep a Changelog](https://keepachangelog.com/it/IT/1.1.0/) e [Semantic Versioning](https://semver.org/lang/it/).

## [1.1.3] - 2026-12-04

### Changed

- Sync selettivo [sync:safe]: re-pin `extends-version` 1.8.6→1.10.14 (delta del padre: solo re-pin cascata L0 1.17.3 o voci additive/safe nel range, body della L2 invariato — regola 4 di `agent-versioning.md`). Bump patch.

## [Unreleased]

## [1.2.0] - 2026-12-04

### Added

- Wrapper import `competencies/seo-import/seozoom_export_id.py`: accesso diretto per `SEOZOOM_PROJECT_ID=195573` (progetto fuori dashboard da 2026-12), modal `#popChose`, per-URL non-fatali
- Delta skill `competencies/seo-import/SKILL.md` e `competencies/metriche-analisi/SKILL.md` (soglie batch usabile, sentinelle POS=51/P.M.=101)
- Script confronto batch `competencies/metriche-analisi/seo_compare_batches.py` → `comparison-{FROM}-{TO}.{json,md}` (contratto L1)

### Fixed

- Path canone AgentFactory → `/var/www/hal_gateway/agents/a-seozoom/` (riga Credenziali, modalità Analisi, Comandi)

### Changed

- Limiti import: aggiunta nota progetto fuori dashboard + sentinelle monitorate

## [1.1.2] - 2026-09-15

### Changed

- Sync padre: extends-version a-seozoom 1.1.3 → 1.8.6; path L1 migrati competencies (3 file) [sync:breaking]

### Added

### Changed

### Fixed

### Removed

## [1.1.1] - 2026-07-16

### Changed

- Sync a-seozoom 1.1.3: `/sync`, Playwright-only SeoZoom, GMC/Ads, dashboard metriche [sync:safe]
- Allineata `version` frontmatter a CHANGELOG (era 1.0.0 vs 1.1.0 documentato)

## [1.1.0] - 2026-07-13

### Added

- Playbook L2 [pagefind-seo-geo.md](pagefind-seo-geo.md): architettura tre strati (L1), file/script repo, pipeline `perf`/`deploy`, hub money, roadmap mappa intent SeoZoom, troubleshooting
- Sezione «Ricerca interna (Pagefind)» in SKILL.md con link a canone L1 `ricerca-on-site-seo-geo.md`

### Changed

- Tabella deleghe: uiux-designer per componente search UI
- Comandi deploy documentati nel blocco workflow

## [1.0.0] - 2026-07-13

### Added

- Appreso da sessione: skill L2 SEO/GEO — dominio `.com` unico, hub money, quick win se non in SERP, limiti import SeoZoom, path AgentFactory [sync:safe]
