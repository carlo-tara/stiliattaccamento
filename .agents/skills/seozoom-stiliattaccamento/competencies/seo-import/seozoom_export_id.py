#!/usr/bin/env python3
# pyright: reportMissingImports=false
"""Export SeoZoom Stili di Attaccamento via accesso diretto al progetto per id.

Progetto `StilidiAttaccamento` (id 195573) dal 2026-12 non compare più nella
dashboard account: `seo_import_all.py` / `seozoom_export.py` falliscono con
"Project not found". Questo wrapper bypassa la risoluzione nome→id della UI e
rende non-fatale la fase per-URL (storico crash `build_idurl_map -> keyword_all
KeyError`, limite documentato L2: keyword_all risponde 204).

Uso:
    python3 seozoom_export_id.py [--project-root .] [--date YYMMDD] [--force]
                                 [--skip-per-url] [--skip-dashboard] [--headed]

Richiede in .env: SEOZOOM_USER, SEOZOOM_PASSWORD, SEOZOOM_PROJECT,
SEOZOOM_PROJECT_ID (default 195573 se assente).
"""
from __future__ import annotations

import sys
from pathlib import Path

CANON = Path("/var/www/hal_gateway/agents/a-seozoom/scripts")
if not CANON.is_dir():
    raise SystemExit(f"Canone non trovato: {CANON}")
sys.path.insert(0, str(CANON))

import seozoom_export as sx
from seozoom_lib import BASE_URL, load_dotenv, project_env_path


def build_fake_select(project_root: Path):
    env = load_dotenv(project_env_path(project_root))
    pid = env.get("SEOZOOM_PROJECT_ID", "195573").strip()

    def fake_select(page, project_name):
        # accesso diretto per id: la UI dashboard non lista più il progetto
        page.goto(
            f"{BASE_URL}/project/view/{pid}",
            wait_until="domcontentloaded",
            timeout=90000,
        )
        # modal "login da altro dispositivo" che intercetta i click
        modal = page.locator("#popChose:visible")
        if modal.count():
            btn = modal.get_by_text("PRENDI", exact=False)
            if btn.count():
                btn.first.click(force=True)
                page.wait_for_timeout(1500)
        return pid

    return fake_select


def main() -> int:
    root = Path.cwd()
    args = sys.argv[1:]
    for i, a in enumerate(args):
        if a == "--project-root" and i + 1 < len(args):
            root = Path(args[i + 1])
        elif a.startswith("--project-root="):
            root = Path(a.split("=", 1)[1])

    sx.select_project = build_fake_select(root)

    if "--skip-per-url" not in args:
        original_per_url = sx.export_per_url

        def safe_per_url(client, out_dir, urls, throttle=1.0):
            """keyword_all 204/KeyError è un limite noto L2: non far morire il batch."""
            try:
                return original_per_url(client, out_dir, urls, throttle)
            except Exception as exc:  # noqa: BLE001
                print(
                    f"[per-url] saltato: {exc.__class__.__name__}: {exc}",
                    file=sys.stderr,
                )
                return {}

        sx.export_per_url = safe_per_url

    return sx.main()


if __name__ == "__main__":
    raise SystemExit(main())
