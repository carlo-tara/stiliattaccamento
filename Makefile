# Platform API — Stili di Attaccamento (wiki PWA statica, Cloudflare Pages)
# Scaffold: /bootstrap profile standard (a-harness L1, canone hal_gateway).
# Lo Steward è l'unico ruolo che modifica questi target in routine (L1 platform-api).

.PHONY: help test-unit test-int test-e2e lint types check-seo check-static check-static-diff check-parity sync-assets pre-commit check-standards ready-for-review db-up seed-data

NPM ?= npm
QUIET ?= 1
STRICT ?= 0
FORCE ?= 0
THROTTLE_MIN ?= 60
# E2E_PORT: evita collisioni con server esterni sulla 8090 di default del config
# PW_ARGS: matrice default esclude i progetti webkit (dipendenze di sistema
# assenti; full matrix: PW_ARGS='' make test-e2e dopo `sudo npx playwright install-deps webkit`)
E2E_PORT ?= 8234
PW_ARGS ?= --project=chromium --project=firefox "--project=Mobile Chrome"
LOGDIR := logs
STAMP := $(LOGDIR)/.test-e2e.stamp
LOCK := $(LOGDIR)/.test-e2e.lock

# reporter quiet by default (regola 8 platform-api: preservare il contesto)
VITEST_EXTRA := $(shell if [ "$(QUIET)" = "1" ]; then printf -- '--reporter=dot'; fi)
PW_EXTRA := $(shell if [ "$(QUIET)" = "1" ]; then printf -- '--reporter=dot'; else printf -- '--reporter=line'; fi)

help:
	@grep -E '^[a-zA-Z_-]+:' Makefile | awk -F: '{print $$1}' | sort -u

test-unit:
	@$(NPM) run test:unit -- $(VITEST_EXTRA)

test-int:
	@$(NPM) run test:validation

# rule 9 platform-api: mutex (lockfile PID) + throttle orario su esito verde
test-e2e:
	@mkdir -p $(LOGDIR)
	@if [ -f $(LOCK) ] && kill -0 "$$(cat $(LOCK) 2>/dev/null)" 2>/dev/null; then \
	  echo "SKIP test-e2e: CONCURRENT (pid $$(cat $(LOCK)))"; exit 0; \
	fi
	@if [ "$(FORCE)" != "1" ] && [ -f $(STAMP) ]; then \
	  now=$$(date +%s); last=$$(cat $(STAMP)); age=$$(( (now - last) / 60 )); \
	  if [ $$age -lt $(THROTTLE_MIN) ]; then echo "DEFERRED test-e2e: ran $$age min fa (< $(THROTTLE_MIN)); FORCE=1 per forzare"; exit 0; fi; \
	fi
	@echo $$ > $(LOCK); \
	trap 'rm -f $(LOCK)' EXIT; \
	E2E_PORT=$(E2E_PORT) $(NPM) run test:e2e -- $(PW_ARGS) $(PW_EXTRA) && date +%s > $(STAMP)

# --- GUARD canonica: make espande le variabili prima della shell.
# Tool assente = SKIP esplicito documentato in L2, mai riga vuota → SyntaxError. ---
LINT ?=
lint:
	@L="$(LINT)"; if [ -z "$$L" ]; then echo "SKIP lint (eslint non presente nel progetto — waiver L2)"; else $$L || { [ "$(STRICT)" = 1 ] && exit 1 || echo "WARN lint (STRICT=1 per fail)"; }; fi

TYPES ?=
types:
	@T="$(TYPES)"; if [ -z "$$T" ]; then echo "SKIP types (progetto vanilla JS — waiver L2)"; else $$T || { [ "$(STRICT)" = 1 ] && exit 1 || echo "WARN types (STRICT=1 per fail)"; }; fi

check-seo:
	@$(NPM) run validate-seo

check-static: lint types check-seo
	@echo "Static gate: SEO validation (lint/types waivati in L2)"

# syntax gate sui soli .js tracked modificati nel worktree (baseline non peggiorata)
check-static-diff:
	@set -e; n=0; for f in $$(git diff --name-only HEAD -- '*.js' 2>/dev/null); do \
	  [ -f "$$f" ] || continue; node --check "$$f"; n=$$((n+1)); \
	done; echo "check-static-diff: node --check su $$n file JS del diff — OK"

# dual-canon: canone = public/css|js sorgenti + templates; runtime = bundle committati.
# Verifica non distruttiva non esiste (npm run perf riscrive public/): waiver in L2.
check-parity:
	@echo "SKIP check-parity (waiver L2: hook pre-commit restage public/; make sync-assets per rigenerare)"

sync-assets:
	@$(NPM) run perf

pre-commit: check-parity check-static-diff
	@echo "pre-commit gate OK"

check-standards: pre-commit

ready-for-review: check-standards test-unit test-int test-e2e
	@echo "======================================================"
	@echo "Gate OK — nessun errore meccanico."
	@echo "Pace sostenibile: umano può revisionare design alto livello."
	@echo "======================================================"

db-up:
	@echo "N/A — sito statico, nessun DB (documentato in L2)"
	@true

seed-data:
	@echo "N/A — sito statico, nessun seed (documentato in L2)"
	@true
