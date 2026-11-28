#!/usr/bin/env python3
"""Render data/generated/nxc.json + data/curated/*.yml into docs/ for MkDocs Material.

Usage: python tools/build_site.py
"""
import json
import re
import yaml
from pathlib import Path
from collections import defaultdict

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "data/generated/nxc.json").read_text())
CURATED = {}
for f in (ROOT / "data/curated").glob("modules_*.yml"):
    CURATED.update(yaml.safe_load(f.read_text()))
PROTO_META = yaml.safe_load((ROOT / "data/curated/protocols.yml").read_text())
DOCS = ROOT / "docs"

PHASE_ORDER = [
    "discovery", "vulnerability-check", "enumeration", "credential-access",
    "privilege-escalation", "execution", "persistence", "exfiltration",
]
PHASE_LABEL = {
    "discovery": "Discovery (no credential yet)",
    "vulnerability-check": "Vulnerability checks",
    "enumeration": "Enumeration (have a valid credential)",
    "credential-access": "Credential access / looting",
    "privilege-escalation": "Privilege escalation / abuse",
    "execution": "Execution / shells",
    "persistence": "Persistence",
    "exfiltration": "Exfiltration",
}


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def admin_badge(m):
    return "Admin-tier" if m["requires_admin"] else "Low-priv"


def mod_sort_key(n):
    return n.lower()


def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content)


def module_md(name, m, curated):
    lines = [f"# {name}", ""]
    badges = f"`{admin_badge(m)}` · protocols: {', '.join('`'+p+'`' for p in m['protocols'])} · category: {m['category'].replace('_',' ').title()}"
    lines += [badges, ""]
    if m["removed"]:
        lines += ["> **Removed from current NetExec** — kept here for historical reference only.", ""]
    lines += [m["description"], ""]
    if curated:
        lines += [f"- **Phase:** `{curated.get('ph','?')}`"]
        lines += [f"- **Requires:** {', '.join(curated.get('req',[])) or 'none'}"]
        lines += [f"- **Produces:** {', '.join(curated.get('prod',[])) or '-'}"]
        lines += [""]
        lines += ["## Opsec", "", curated.get("opsec", "_not documented_"), ""]
        lines += ["## Notes", "", curated.get("note", "_not documented_"), ""]
    if m["options_doc"]:
        lines += ["## Module options", "", "```text", m["options_doc"], "```", ""]
    proto = m["protocols"][0] if m["protocols"] else "smb"
    lines += ["## Example", "", "```bash", f"nxc {proto} <target> -u user -p pass -M {name}", "```", ""]
    lines += [f"Source: `{m['file']}` ({m['loc']} lines)"]
    return "\n".join(lines)


def arg_table(groups):
    out = []
    for gname, acts in groups.items():
        if gname in ("Modules",):
            continue
        out.append(f"### {gname}\n")
        out.append("| Flag | Help | Default/Choices |")
        out.append("|---|---|---|")
        for a in acts:
            flags = ", ".join(f"`{f}`" for f in a["flags"])
            help_ = a["help"].replace("|", "\\|")
            extra = []
            if a.get("choices"):
                extra.append("choices: " + ", ".join(a["choices"]))
            if "default" in a:
                extra.append(f"default: `{a['default']}`")
            out.append(f"| {flags} | {help_} | {'; '.join(extra)} |")
        out.append("")
    return "\n".join(out)


def protocol_md(name, pdata, meta, modules_for_proto):
    lines = [f"# {name.upper()} protocol", ""]
    if meta:
        lines += [f"**Role in a methodology:** {meta['phase_role']}", ""]
        if meta.get("first_touch"):
            lines += ["**Good first modules:** " + ", ".join(f"[`{m}`](../modules/{slug(m)}.md)" for m in meta["first_touch"]), ""]
        if meta.get("notes"):
            lines += [meta["notes"], ""]
    lines += [f"_{pdata.get('help','')}_", ""]
    lines += ["## Command-line options", ""]
    lines += [arg_table(pdata["groups"])]
    if modules_for_proto:
        lines += ["## Modules for this protocol", ""]
        lines += ["| Module | Tier | Category | Description |", "|---|---|---|---|"]
        for n in sorted(modules_for_proto, key=mod_sort_key):
            m = DATA["modules"][n]
            if m["removed"]:
                continue
            lines.append(f"| [`{n}`](../modules/{slug(n)}.md) | {admin_badge(m)} | {m['category'].title()} | {m['description'][:90]} |")
        lines.append("")
    return "\n".join(lines)


def methodology_md():
    by_phase = defaultdict(list)
    for n, m in DATA["modules"].items():
        if m["removed"] or n not in CURATED:
            continue
        by_phase[CURATED[n]["ph"]].append(n)
    lines = ["# Methodology / kill-chain view", "",
             "Modules grouped by what you need before you can run them, and what stage of an engagement they fit. "
             "Within each phase, start from the top.", ""]
    for ph in PHASE_ORDER:
        mods = sorted(by_phase.get(ph, []), key=mod_sort_key)
        if not mods:
            continue
        lines.append(f"## {PHASE_LABEL.get(ph, ph.title())}")
        lines.append("")
        lines.append("| Module | Protocols | Requires | Produces |")
        lines.append("|---|---|---|---|")
        for n in mods:
            m = DATA["modules"][n]
            c = CURATED[n]
            lines.append(f"| [`{n}`](../modules/{slug(n)}.md) | {', '.join(m['protocols'])} | {', '.join(c.get('req',[])) or '-'} | {', '.join(c.get('prod',[])) or '-'} |")
        lines.append("")
    return "\n".join(lines)


def index_md():
    n_mods = sum(1 for m in DATA["modules"].values() if not m["removed"])
    n_removed = sum(1 for m in DATA["modules"].values() if m["removed"])
    return f"""# NetExec reference

Comprehensive, generated-from-source documentation of [NetExec](https://github.com/Pennyw0rth/NetExec) (nxc),
built against **v1.5.1** ("Yippie-Ki-Yay", commit `3999b0ab`).

- **{len(DATA['protocols'])}** protocols documented with every command-line flag.
- **{n_mods}** active modules documented (plus {n_removed} tracked as removed/historical), each tagged with
  phase, prerequisites, and output, including modules not listed on the official wiki (e.g. `slinky`).
- A [methodology view](methodology/index.md) groups every module by kill-chain phase instead of by protocol,
  so you can go from "what do I have" to "what can I run" directly.

## How this is built

All mechanical facts (flags, options, hooks, docstrings) are introspected directly from the NetExec source
with `tools/introspect.py` — nothing here is hand-transcribed from `--help` output. Phase/requires/produces/opsec
fields are curated by hand in `data/curated/` on top of that. See the repo README for how to regenerate against
a newer nxc release.

## Start here

- [Protocol reference](protocols/index.md) — classic per-protocol docs (flags + modules)
- [Methodology / kill-chain view](methodology/index.md) — modules grouped by attack phase
"""


def main():
    write(DOCS / "index.md", index_md())

    proto_index = ["# Protocol reference", "", "| Protocol | Modules | Role |", "|---|---|---|"]
    mods_by_proto = defaultdict(list)
    for n, m in DATA["modules"].items():
        for p in m["protocols"]:
            mods_by_proto[p].append(n)
    for p in sorted(DATA["protocols"]):
        meta = PROTO_META.get(p, {})
        write(DOCS / f"protocols/{p}.md", protocol_md(p, DATA["protocols"][p], meta, mods_by_proto.get(p, [])))
        proto_index.append(f"| [`{p}`]({p}.md) | {len(mods_by_proto.get(p, []))} | {meta.get('phase_role','')[:70]} |")
    write(DOCS / "protocols/index.md", "\n".join(proto_index) + "\n")

    for n, m in DATA["modules"].items():
        if n == "example module":
            continue
        write(DOCS / f"modules/{slug(n)}.md", module_md(n, m, CURATED.get(n)))
    mod_index = ["# All modules", "", "| Module | Tier | Protocols | Category |", "|---|---|---|---|"]
    for n in sorted(DATA["modules"], key=mod_sort_key):
        if n == "example module":
            continue
        m = DATA["modules"][n]
        tag = " (removed)" if m["removed"] else ""
        mod_index.append(f"| [`{n}`]({slug(n)}.md){tag} | {admin_badge(m)} | {', '.join(m['protocols'])} | {m['category'].title()} |")
    write(DOCS / "modules/index.md", "\n".join(mod_index) + "\n")

    write(DOCS / "methodology/index.md", methodology_md())

    # nav snippet
    nav_lines = ["nav:", "  - Home: index.md",
                 "  - Protocol reference:",
                 "    - Overview: protocols/index.md"]
    for p in sorted(DATA["protocols"]):
        nav_lines.append(f"    - {p.upper()}: protocols/{p}.md")
    nav_lines += ["  - Methodology: methodology/index.md",
                  "  - All modules: modules/index.md"]
    (ROOT / "nav_snippet.yml").write_text("\n".join(nav_lines) + "\n")
    print(f"Wrote {len(DATA['protocols'])} protocol pages, {len(DATA['modules'])-1} module pages.")


if __name__ == "__main__":
    main()
