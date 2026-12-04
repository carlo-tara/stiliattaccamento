#!/usr/bin/env python3
"""Confronto batch SeoZoom — L2 Stili di Attaccamento (contratto metriche-analisi L1).

Uso:
    python3 seo_compare_batches.py --root /var/www/stiliattaccamento \
        --from 260716 --to 261204

Artefatti:
    seo/{TO}/comparison-{FROM}-{TO}.json
    seo/{TO}/comparison-{FROM}-{TO}.md   (non sovrascrive un MD con marker «scorecard»)

Chiave keyword: (keyword, url). Fonti per batch, in ordine di preferenza:
    seozoom/https___{domain}_monitored.csv  →  seozoom/{domain_underscore}_OnPageSEO.csv
Nota sito: POS=51 / P.M.=101 = sentinelle "mai in SERP / scan fermo", non posizioni.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
from pathlib import Path

DOMAIN = "stiliattaccamento.com"


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.is_file():
        return []
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def metriche(batch: Path) -> dict:
    p = batch / "seozoom" / "dashboard" / f"{DOMAIN}_metriche.json"
    if not p.is_file():
        return {}
    d = json.loads(p.read_text())
    keys = (
        "ZA",
        "ZT",
        "ZS",
        "ZO",
        "traffico",
        "var_traffico",
        "keyword",
        "p1",
        "p2",
        "p3",
        "pos_1_3",
        "pos_4_6",
        "pos_7_10",
    )
    out = {k: d.get(k) for k in keys}
    ex = d.get("extras", {}).get("keywordsstats", {})
    out["keyword_monitorate"] = ex.get("keyword_monitorate")
    out["globalstatic"] = ex.get("globalstatic")
    return out


def positions(batch: Path) -> dict[tuple[str, str], dict]:
    """(keyword, url) -> {pos, volume, source}. monitored优先, fallback OnPageSEO."""
    out: dict[tuple[str, str], dict] = {}
    mon = batch / "seozoom" / f"https___{DOMAIN}_monitored.csv"
    for r in read_csv(mon):
        kw = (r.get("Keyword") or "").strip().lower()
        if not kw:
            continue
        try:
            pos = int(float(r.get("POS") or ""))
        except ValueError:
            pos = None
        try:
            vol = int(float(r.get("Vol.") or 0))
        except ValueError:
            vol = 0
        out[(kw, "")] = {"pos": pos, "volume": vol, "source": "monitored"}
    if out:
        return out
    for r in read_csv(batch / "seozoom" / f"{DOMAIN.replace('.', '_')}_OnPageSEO.csv"):
        kw = (r.get("Keyword") or "").strip().lower()
        if not kw:
            continue
        try:
            pos = int(float(r.get("Pos") or ""))
        except ValueError:
            pos = None
        try:
            vol = int(float(r.get("Volume ricerca") or 0))
        except ValueError:
            vol = 0
        out[(kw, (r.get("URL") or "").strip())] = {
            "pos": pos,
            "volume": vol,
            "source": "onpage",
        }
    return out


def gsc(batch: Path) -> dict:
    out: dict[str, dict] = {}
    gdir = batch / "google"
    if not gdir.is_dir():
        return out
    for kind in ("queries", "pages"):
        files = sorted(gdir.glob(f"gsc_{kind}_*.csv"))
        if not files:
            continue
        rows = read_csv(files[-1])
        m = re.search(r"(\d{4}-\d{2}-\d{2}_\d{4}-\d{2}-\d{2})", files[-1].name)
        top = sorted(rows, key=lambda r: -int(r.get("impressions") or 0))[:10]
        out[kind] = {"window": m.group(1) if m else None, "rows": len(rows), "top": top}
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, default=Path.cwd())
    ap.add_argument("--from", dest="src", required=True)
    ap.add_argument("--to", dest="dst", required=True)
    args = ap.parse_args()

    b_from = args.root / "seo" / args.src
    b_to = args.root / "seo" / args.dst
    if not b_from.is_dir() or not b_to.is_dir():
        raise SystemExit(f"Batch mancante: {b_from} o {b_to}")

    p_from, p_to = positions(b_from), positions(b_to)
    keys = sorted(set(p_from) | set(p_to))

    rows = []
    multi: dict[str, set] = {}
    for key in keys:
        kw, url = key
        multi.setdefault(kw, set()).add(url)
        a, b = p_from.get(key), p_to.get(key)
        fa = a["pos"] if a else None
        fb = b["pos"] if b else None
        ref = b if b is not None else a
        rows.append(
            {
                "keyword": kw,
                "url": url,
                "volume": ref["volume"] if ref else 0,
                "pos_from": fa,
                "pos_to": fb,
                "delta": (fb - fa)
                if isinstance(fa, int) and isinstance(fb, int)
                else None,
                "source_from": a["source"] if a else None,
                "source_to": b["source"] if b else None,
            }
        )
    rows.sort(key=lambda r: (-r["volume"], r["keyword"]))

    def in_serp(pos):
        return pos is not None and 0 < pos <= 100 and pos != 51  # 51 = sentinella sito

    def real(pos):
        return pos is not None and 0 < pos <= 100 and pos != 51

    cmp = {
        "from_batch": args.src,
        "to_batch": args.dst,
        "note": "POS=51/P.M.=101 e Pos=101 = sentinelle 'mai in SERP/scan fermo' (progetto fuori dashboard)",
        "metriche": {"from": metriche(b_from), "to": metriche(b_to)},
        "keywords": {
            "total": len(rows),
            "in_serp_from": sum(1 for r in rows if in_serp(r["pos_from"])),
            "in_serp_to": sum(1 for r in rows if in_serp(r["pos_to"])),
            "striking_distance_to": sum(
                1
                for r in rows
                if r["pos_to"] and 4 <= r["pos_to"] <= 20 and r["pos_to"] != 51
            ),
            "moved": sum(
                1
                for r in rows
                if r["delta"] and real(r["pos_from"]) and real(r["pos_to"])
            ),
            "multi_url_keywords": sorted(
                k for k, v in multi.items() if len({u for u in v if u}) > 1
            ),
            "top_by_volume": rows[:40],
            "movers": sorted((r for r in rows if r["delta"]), key=lambda r: r["delta"])[
                :30
            ],
        },
        "gsc": {"from": gsc(b_from), "to": gsc(b_to)},
    }

    json_path = b_to / f"comparison-{args.src}-{args.dst}.json"
    json_path.write_text(
        json.dumps(cmp, ensure_ascii=False, indent=1), encoding="utf-8"
    )

    md_path = b_to / f"comparison-{args.src}-{args.dst}.md"
    if md_path.is_file() and "scorecard" in md_path.read_text(encoding="utf-8").lower():
        print(f"MD non toccato (scorecard esistente): {md_path}")
    else:
        m1, m2 = cmp["metriche"]["from"], cmp["metriche"]["to"]
        lines = [
            f"# Confronto batch SeoZoom {args.src} → {args.dst}",
            "",
            f"> {cmp['note']}",
            "",
            "| Metrica | " + args.src + " | " + args.dst + " | Δ |",
            "|---|---:|---:|---:|",
        ]
        for k in (
            "ZA",
            "ZT",
            "ZS",
            "ZO",
            "traffico",
            "keyword",
            "keyword_monitorate",
            "p1",
        ):
            v1, v2 = m1.get(k), m2.get(k)
            delta = (
                f"{v2 - v1:+g}"
                if isinstance(v1, (int, float)) and isinstance(v2, (int, float))
                else "—"
            )
            lines.append(f"| {k} | {v1} | {v2} | {delta} |")
        kw = cmp["keywords"]
        g = cmp["gsc"]
        lines += [
            "",
            (
                f"- Keyword joinate: **{kw['total']}** — in SERP reale: {kw['in_serp_from']} → "
                f"**{kw['in_serp_to']}** (51/101 esclusi come sentinelle) — striking distance 4-20: "
                f"**{kw['striking_distance_to']}**"
            ),
            f"- Δ keyword con variazione misurata: {kw['moved']}",
            "",
            "## GSC",
            "",
            "| batch | window | query | impressions top | posizione top |",
            "|---|---|---:|---|---|",
        ]
        for label in (args.src, args.dst):
            q = (
                g.get(label, {}).get("queries", {})
                if isinstance(g.get(label), dict)
                else {}
            )
        for label, side in ((args.src, g["from"]), (args.dst, g["to"])):
            q = side.get("queries", {})
            tops = ", ".join(
                f"{r['query']}@{r['position']}" for r in q.get("top", [])[:3]
            )
            lines.append(
                f"| {label} | {q.get('window')} | {q.get('rows', 0)} | {tops} | |"
            )
        lines += [
            "",
            "## Top keyword per volume (batch " + args.dst + ")",
            "",
            f"| keyword | vol | pos {args.src} | pos {args.dst} |",
            "|---|---:|---:|---:|",
        ]
        for r in cmp["keywords"]["top_by_volume"][:20]:
            lines.append(
                f"| {r['keyword'][:40]} | {r['volume']} | {r['pos_from']} | {r['pos_to']} |"
            )
        lines.append("")
        md_path.write_text("\n".join(lines), encoding="utf-8")

    print(f"scritti: {json_path}")
    print(f"scritti: {md_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
