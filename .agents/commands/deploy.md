# Deploy su Cloudflare Pages

Esegui il deploy del sito statico: build completa, commit degli artefatti in `public/`, push su `origin`.

## Passi

1. Verifica di essere sul branch corretto (di solito `main`) e che non ci siano segreti da committare (`.env` escluso).
2. Se hai modificato CSS/JS bundle, incrementa `CSS_VERSION` / `JS_VERSION` in `scripts/lib/asset-version.js` **prima** del deploy.
3. Se hai modificato `public/sw.js`, bump `CACHE_NAME` (e `SW_CACHE_NAME` in `scripts/lib/asset-version.js`).
4. Esegui:

```bash
npm run deploy
```

Per build + commit senza push:

```bash
npm run deploy -- --no-push
```

## Cosa fa `npm run deploy`

- `npm run perf` (CSS/JS, inject shell/analytics/wiki-tabs/performance/search, minify HTML, indice Pagefind)
- `git add -u public/` + `public/pagefind/`
- commit automatico se ci sono artefatti da salvare (`chore: aggiorna artefatti build pre-deploy`)
- `git push -u origin <branch corrente>`

## Checklist opzionale pre-deploy

Se hai toccato SEO, contenuti o test:

```bash
npm run seo          # se meta/sitemap cambiati
npm run inject-a11y  # se markup/accessibilità cambiati
npm run test:unit    # smoke test rapido
```

## Note

- Il **pre-push hook non esegue più** `npm run perf`: il deploy è esplicito via `/deploy` o `npm run deploy`.
- Il **pre-commit** resta attivo: se committi `public/`, `scripts/` o `package.json`, rigenera gli artefatti in `public/`.
- Cloudflare Pages deploya automaticamente da `main` dopo il push.

Non usare `--no-verify` sui commit salvo richiesta esplicita dell'utente.
