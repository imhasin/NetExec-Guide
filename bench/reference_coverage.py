#!/usr/bin/env python3
"""Reference-completeness benchmark: how much of NetExec's shipped surface a reference covers.

Ground truth is data/generated/nxc.json (introspected from the pinned NetExec build). Each
reference is scored on:

  modules   recall    = shipped (live) modules the reference documents / shipped modules
            precision = module names the reference documents that really exist live /
                        module names it documents (stale or misspelt names count against it)
  flags     recall    = protocol flags the reference shows / protocol flags in the parser
  curated   share of live modules with phase, prerequisites, output, opsec and usage notes

References:
  guide     the rendered docs/ tree of this repo
  wiki      a checkout of the official NetExec wiki (Markdown source), if --wiki is given

Usage:
    python bench/reference_coverage.py [--wiki PATH] [--json OUT]

Read-only: it reads Markdown/JSON/YAML and prints a table; it never executes the inputs.
"""
import argparse
import json
import re
import sys
import time
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
MAX_FILE_BYTES = 4 * 1024 * 1024  # a single wiki/doc page bigger than this is skipped
CURATED_FIELDS = ("ph", "req", "prod", "opsec", "note")


def load_truth(nxc_json):
    data = json.loads(Path(nxc_json).read_text(encoding="utf-8"))
    mods = data["modules"]
    live = {n for n, m in mods.items() if not m.get("removed") and n != "example module"}
    removed = {n for n, m in mods.items() if m.get("removed")}
    flags = set()
    for pdata in data["protocols"].values():
        for acts in (pdata.get("groups") or {}).values():
            for a in acts:
                for f in a.get("flags", []):
                    if f.startswith("--"):  # long flags only: short ones (-u, -p) are too ambiguous to grep
                        flags.add(f)
    return live, removed, flags


def read_tree(root):
    """Concatenate every .md under root, de-escaped (GitBook writes gpp\\_password)."""
    parts = []
    for p in sorted(Path(root).rglob("*.md")):
        if not p.is_file() or p.is_symlink() or p.stat().st_size > MAX_FILE_BYTES:
            continue
        parts.append(p.read_text(encoding="utf-8", errors="replace"))
    return "\n".join(parts).replace("\\", "")


_NAME = r"[A-Za-z0-9_+.-]{1,64}"


def _prf(tp, fp, fn):
    p = tp / (tp + fp) if tp + fp else 0.0
    r = tp / (tp + fn) if tp + fn else 0.0
    f = 2 * p * r / (p + r) if p + r else 0.0
    return round(p, 3), round(r, 3), round(f, 3)


def score_modules(documented, live, removed):
    """documented: set of module names the reference shows as usable modules."""
    tp = len(documented & live)
    stale = sorted(documented - live)
    p, r, f = _prf(tp, len(stale), len(live - documented))
    return {"documented": len(documented), "true_positive": tp, "stale_or_unknown": stale,
            "missing": sorted(live - documented), "precision": p, "recall": r, "f1": f,
            "stale_that_are_removed_upstream": sorted(set(stale) & removed)}


def score_flags(text, flags):
    shown = {f for f in flags if re.search(r"(?<![\w-])" + re.escape(f) + r"(?![\w-])", text)}
    return {"flags_total": len(flags), "flags_shown": len(shown),
            "recall": round(len(shown) / len(flags), 3) if flags else 0.0,
            "missing_sample": sorted(flags - shown)[:15]}


def guide_modules(docs):
    """A module counts as documented by the guide when it has its own page that is
    not marked removed. The page title carries the exact module name."""
    out = set()
    for p in (Path(docs) / "modules").glob("*.md"):
        if p.name == "index.md":
            continue
        head = p.read_text(encoding="utf-8", errors="replace")[:4096]
        m = re.match(r"# `(" + _NAME + r")`", head)
        if m and "Removed from current NetExec" not in head:
            out.add(m.group(1))
    return out


def wiki_modules(text, strict=True):
    """strict: the wiki shows a runnable `-M <name>` example. Loose is reported separately."""
    return set(re.findall(r"-M\s+[\"']?(" + _NAME + r")", text)) if strict else None


def curated_completeness(live, curated_dir):
    cur = {}
    for f in sorted(Path(curated_dir).glob("modules_*.yml")):
        cur.update(yaml.safe_load(f.read_text(encoding="utf-8")) or {})
    full = [n for n in live if all(cur.get(n, {}).get(k) not in (None, "", [], "_not documented_")
                                   for k in CURATED_FIELDS if k != "prod")]
    return {"live": len(live), "fully_curated": len(full), "share": round(len(full) / len(live), 3)}


def run(wiki=None, nxc_json=ROOT / "data/generated/nxc.json", docs=ROOT / "docs",
        curated=ROOT / "data/curated"):
    t0 = time.perf_counter()
    live, removed, flags = load_truth(nxc_json)
    res = {"truth": {"live_modules": len(live), "removed_modules": len(removed), "long_flags": len(flags)}}

    gtext = read_tree(docs)
    res["guide"] = {"modules": score_modules(guide_modules(docs), live, removed),
                    "flags": score_flags(gtext, flags),
                    "curated": curated_completeness(live, curated)}
    if wiki:
        wtext = read_tree(wiki)
        strict = wiki_modules(wtext)
        loose = {n for n in live if re.search(r"(?<![\w-])" + re.escape(n) + r"(?![\w+-])", wtext, re.I)}
        res["wiki"] = {"modules": score_modules(strict, live, removed),
                       "modules_mentioned_anywhere": len(loose),
                       "flags": score_flags(wtext, flags)}
    res["runtime_s"] = round(time.perf_counter() - t0, 3)
    return res


def table(res):
    rows = [("Reference", "Module P", "Module R", "Module F1", "Stale names", "Flag recall")]
    for k in ("guide", "wiki"):
        if k in res:
            m, f = res[k]["modules"], res[k]["flags"]
            rows.append((k, m["precision"], m["recall"], m["f1"], len(m["stale_or_unknown"]), f["recall"]))
    w = [max(len(str(r[i])) for r in rows) for i in range(len(rows[0]))]
    return "\n".join("  ".join(str(c).ljust(w[i]) for i, c in enumerate(r)) for r in rows)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--wiki", help="path to a NetExec-Wiki checkout")
    ap.add_argument("--json", help="write full results here")
    a = ap.parse_args(argv)
    res = run(wiki=a.wiki)
    print(table(res))
    if a.json:
        Path(a.json).write_text(json.dumps(res, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
