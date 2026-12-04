# Changelog

Tutte le modifiche rilevanti a **content-voice** sono documentate in questo file.

Formato basato su [Keep a Changelog](https://keepachangelog.com/it/IT/1.1.0/) e [Semantic Versioning](https://semver.org/lang/it/).

## [1.0.8] - 2026-12-04

### Changed

- Sync selettivo [sync:safe]: re-pin `extends-version` 1.5.2→1.7.12 (delta del padre: solo re-pin cascata L0 1.17.3 o voci additive/safe nel range, body della L2 invariato — regola 4 di `agent-versioning.md`). Bump patch.

## [Unreleased]
## [1.0.7] - 2026-09-15

### Changed
- DUP cut: sezione humanizer → rimando L1; resta delta reference/validator [sync:safe]

## [1.0.6] - 2026-09-15

### Changed
- Sync padre: extends-version a-copywriter 1.0.2 → 1.5.2 — pending L1 [sync:review] ereditati, no delta body L2 [sync:safe]


### Added
### Changed
### Fixed
### Removed

## [1.0.5] - 2026-07-16

### Changed
- Sync a-copywriter 1.0.2: skill `/sync` (deploy + report versioni) [sync:safe]

## [1.0.4] - 2026-07-13

### Added
- Appreso da sessione: pagine legali — contatti canonici in Privacy Policy, no placeholder, date Schema.org; path e checklist §13 [sync:safe]

## [1.0.3] - 2026-07-13

### Added
- Appreso da sessione: FAQPage + FAQ HTML allineate (GEO); dominio `.com` unico; sinonimo disorganizzato in SEO/GEO [sync:safe]
- Delega a skill L2 `seozoom-stiliattaccamento` [sync:safe]

## [1.0.2] - 2026-07-13

### Added
- Appreso da sessione: link canonico a `docs/design/tone-of-voice.md`; validator pass ≠ ToV allineato; delega cluster `a-copywriter` [sync:safe]
- Appreso da sessione: scope rewrite HTML, em dash, titoli storie `Nome: profilo` in `reference.md` e checklist [sync:safe]

## [1.0.1] - 2026-07-13

### Added
- Appreso da sessione: sezione Agenti AgentFactory (sorgente, deploy, verifica catena) [sync:safe]

## [1.0.0] - 2026-07-13

### Added
- Baseline L2: `extends: a-copywriter`, `extends-version: 1.0.1`
- Brand brief `.agents/brands/stiliattaccamento.md`
- Sezioni progetto, path, override workflow e deleghe verso agenti L1

### Changed
- Anti-pattern IA: delega workflow Humanizer a a-copywriter L1
