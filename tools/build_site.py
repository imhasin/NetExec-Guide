#!/usr/bin/env python3
"""Render data/generated/nxc.json + data/curated/*.yml into docs/ for MkDocs Material.

Everything under docs/ is generated. Do not hand-edit it — change this script or the
curated data in data/curated/ and re-run:

    python tools/build_site.py
"""
import html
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


_MD_ESCAPES = str.maketrans({"[": "\\[", "]": "\\]", "|": "\\|", "`": "\\`"})
# Names become file names, link targets, code spans and CSS-free badge labels. NetExec's
# own names fit this easily; anything else is refused instead of being rendered.
_NAME_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.+ -]{0,63}$")


def _md_safe(s):
    """Upstream NetExec text is rendered as Markdown, which passes raw HTML through.
    Escape < > & so a description can never inject markup/script, escape [ ] so it
    cannot become a link (e.g. javascript: URLs), escape | and ` so it cannot break
    out of a table cell or code span, and fold newlines so it stays on one line
    (a blockquote, table row or card)."""
    if not isinstance(s, str):
        return s
    s = " ".join(s.split())
    return html.escape(s, quote=False).translate(_MD_ESCAPES)


def _check_name(kind, name):
    if not isinstance(name, str) or not _NAME_RE.match(name):
        raise ValueError(f"refusing to render {kind} with unexpected name: {name!r}")
    return name


def _neutralise_upstream(data):
    for n, m in data.get("modules", {}).items():
        _check_name("module", n)
        for p in m.get("protocols") or []:
            _check_name("protocol", p)
        m["description"] = _md_safe(m.get("description") or "")
        _check_name("category", m.get("category") or "none")
    for pname, pdata in data.get("protocols", {}).items():
        _check_name("protocol", pname)
        pdata["help"] = _md_safe(pdata.get("help") or "")
        # group titles become headings/admonition titles, flags go into code spans
        pdata["groups"] = {_md_safe(g): acts for g, acts in (pdata.get("groups") or {}).items()}
        for acts in pdata["groups"].values():
            for a in acts:
                a["flags"] = [_md_safe(f) for f in a.get("flags") or []]
                a["help"] = _md_safe(a.get("help") or "")
                if a.get("choices"):
                    a["choices"] = [_md_safe(str(c)) for c in a["choices"]]
                if "default" in a:
                    a["default"] = _md_safe(str(a["default"]))
    return data


_neutralise_upstream(DATA)

# --------------------------------------------------------------------------- #
# Vocabulary
# --------------------------------------------------------------------------- #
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
PHASE_SHORT = {
    "discovery": "Discovery",
    "vulnerability-check": "Vuln check",
    "enumeration": "Enumeration",
    "credential-access": "Cred access",
    "privilege-escalation": "Privesc",
    "execution": "Execution",
    "persistence": "Persistence",
    "exfiltration": "Exfiltration",
}
PHASE_ICON = {
    "discovery": ":material-radar:",
    "vulnerability-check": ":material-bug-check:",
    "enumeration": ":material-format-list-bulleted:",
    "credential-access": ":material-key-variant:",
    "privilege-escalation": ":material-arrow-up-bold-box:",
    "execution": ":material-flash:",
    "persistence": ":material-pin:",
    "exfiltration": ":material-export:",
}

TIER_ORDER = ["none", "cred", "admin"]
TIER_LABEL = {
    "none": "You have no credential yet",
    "cred": "You have a valid credential (domain or local, non-admin)",
    "admin": "You have admin-level access",
}
TIER_SHORT = {"none": "No cred", "cred": "Any cred", "admin": "Admin"}
TIER_CLASS = {"none": "nb-none", "cred": "nb-cred", "admin": "nb-admin"}
TIER_ICON = {"none": ":material-lock-open-variant:", "cred": ":material-account-key:",
             "admin": ":material-shield-crown:"}
TIER_BLURB = {
    "none": "Nothing authenticated yet. These either need no credential at all, or only check for a "
            "vulnerability/misconfiguration pre-auth. Run these first on any new target — some of them "
            "(`gpp_password`, `timeroast`, `zerologon`) can hand you a credential outright.",
    "cred": "Any domain or local account, no admin rights. Most of what you can do here is read-only "
            "recon and looting of secrets that were left somewhere a regular user can reach. A few modules "
            "need something more specific on top of a credential (a writable share, a SQL login, a coercion "
            "listener) — that extra requirement is called out on each one.",
    "admin": "Local admin on the target, admin on a DC, SQL sysadmin, or Backup Operator membership. This "
             "is where lsass/NTDS dumping, service exec and most privilege-abuse modules live. Prefer the "
             "quieter options (`masky`, `dpapi_hash`) over the loud ones (`procdump`, `nanodump`) when opsec "
             "matters — `enum_av` tells you what's watching before you choose.",
}
ADMIN_REQS = {"admin-cred", "admin-cred-dc", "sql-sysadmin", "backup-operator-member"}
NONE_REQS = {"none", ""}
# requirement tags that mean "needs something extra beyond the tier baseline"
EXTRA_REQ_LABEL = {
    "share-write": "write access to a share",
    "sql-login": "a SQL login",
    "linked-server": "a linked SQL server",
    "listener": "a listener you control (for coercion)",
    "second-account": "a second account to test with",
    "group-write-rights": "write rights on a group",
    "machine-account-quota": "available Machine Account Quota",
    "laps-read-rights": "read rights on LAPS attributes",
    "write-msds-keycredentiallink": "write rights on msDS-KeyCredentialLink",
    "domain-admin-child": "admin on a child domain",
    "bloodhound-data": "a BloodHound dataset already collected",
    "keepass-running": "KeePass running on the target",
    "adcs-template": "a usable ADCS enrollment template",
    "metasploit-listener": "a Metasploit handler", "metasploit-handler": "a Metasploit handler",
    "empire-listener": "an Empire listener",
    "admin-cred-dc": "admin specifically on a DC",
}
REQ_LABEL = {
    "valid-cred": "any valid credential",
    "admin-cred": "admin on the target",
    "none": "none (pre-auth)",
}
REQ_LABEL.update(EXTRA_REQ_LABEL)

# "produces" tags that are high-value loot — highlighted red
HOT_PRODUCES = {"cleartext-creds", "hashes", "ntds", "shell", "tickets", "ntlm-auth-capture"}
PRODUCES_LABEL = {
    "cleartext-creds": "cleartext creds", "ntlm-auth-capture": "NTLM capture",
    "host-info": "host info", "domain-info": "domain info", "vuln-status": "vuln status",
    "config-change": "config change",
}

# opsec footprint classification (picks the admonition colour only — text is curated as-is)
LOUD_RE = re.compile(
    r"nois|loud|EDR|\bAV\b|flag|signatur|intrusive|detectab|heavily monitor|likely to (?:trigger|flag)|"
    r"writes? a|drops? and runs?|process injection|on disk|many admin logon|heavy on",
    re.I)
QUIET_RE = re.compile(
    r"read-only|low footprint|no admin|no credential|quiet|LDAP read|anonymous|metadata|"
    r"RPC .{0,80}?call|single query|WMI query",
    re.I)


# --------------------------------------------------------------------------- #
# Helpers
# --------------------------------------------------------------------------- #
def slug(s):
    # "+" is spelled out so notepad++ does not collide with notepad (both -> notepad.md)
    s = s.lower().replace("+", "-plus")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def check_unique_slugs(names):
    """Two modules rendering to the same page means one silently overwrites the other."""
    seen = {}
    for n in names:
        k = slug(n)
        if k in seen:
            raise ValueError(f"modules {seen[k]!r} and {n!r} both render to {k}.md")
        seen[k] = n


def mod_sort_key(n):
    return n.lower()


def clip(s, n=80):
    """Truncate on a word boundary with an ellipsis."""
    s = (s or "").strip()
    if len(s) <= n:
        return s
    return s[:n].rsplit(" ", 1)[0] + "…"


def clean_help(pdata):
    h = (pdata.get("help") or "").strip()
    if not h or h.lower().startswith("own stuff using"):
        return ""
    return h


def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.rstrip() + "\n", encoding="utf-8")


def badge(label, cls):
    return f'<span class="nxc-badge {html.escape(cls)}">{html.escape(label, quote=False)}</span>'


def fence(text, lang="text"):
    """A fenced block that the text cannot close early: the fence is longer than any
    backtick run inside it."""
    runs = [len(r) for r in re.findall(r"`+", text)]
    tick = "`" * max(3, max(runs, default=0) + 1)
    return [f"{tick}{lang}", text, tick]


def tier_of(m, curated):
    """Admin tier from either the module flag or curated requirements."""
    reqs = set((curated or {}).get("req", []))
    if m["requires_admin"] or (reqs & ADMIN_REQS):
        return "admin"
    if reqs and reqs <= NONE_REQS:
        return "none"
    if not reqs:
        return "admin" if m["requires_admin"] else "cred"
    return "cred"


def tier_for(req):
    reqs = set(req)
    if reqs & ADMIN_REQS:
        return "admin"
    if reqs <= NONE_REQS:
        return "none"
    return "cred"


def tier_badge(tier):
    return badge(TIER_SHORT[tier], TIER_CLASS[tier])


def phase_badge(ph):
    return badge(PHASE_SHORT.get(ph, ph.title()), f"nb-ph-{ph}")


def proto_badges(protos):
    return " ".join(badge(p, "nb-proto") for p in protos)


def produces_badges(prod):
    if not prod:
        return badge("—", "nb-prod")
    out = []
    for p in prod:
        cls = "nb-prod-hot" if p in HOT_PRODUCES else "nb-prod"
        out.append(badge(PRODUCES_LABEL.get(p, p), cls))
    return " ".join(out)


def opsec_admonition(opsec):
    if not opsec or opsec == "_not documented_":
        return ["!!! note \"Opsec / footprint\"", "", "    _not documented_", ""]
    loud = bool(LOUD_RE.search(opsec))
    quiet = bool(QUIET_RE.search(opsec)) and not loud
    kind, title = ("danger", "Opsec — loud") if loud else \
                  ("success", "Opsec — quiet") if quiet else \
                  ("note", "Opsec / footprint")
    return [f'!!! {kind} "{title}"', "", f"    {opsec}", ""]


def options_table(options_doc):
    """Parse 'NAME    description' lines into a table; fall back to a code block."""
    rows = []
    ok = True
    for line in options_doc.splitlines():
        if not line.strip():
            continue
        m = re.match(r"^([A-Za-z0-9_.-]{1,64})\s{2,}(.+)$", line)
        if m:
            rows.append((m.group(1), _md_safe(m.group(2))))
        else:
            ok = False
            break
    if ok and rows:
        out = ["| Option | Description |", "|---|---|"]
        for k, v in rows:
            out.append(f"| `{k}` | {v} |")
        return out, [r[0] for r in rows]
    return fence(options_doc), []


# --------------------------------------------------------------------------- #
# Module page
# --------------------------------------------------------------------------- #
def module_md(name, m, curated):
    tier = tier_of(m, curated)
    c = curated or {}
    lines = [f"# `{name}`", ""]

    # lead description as a blockquote
    lines += [f"> {m['description']}", ""]

    if m["removed"]:
        lines += ['!!! warning "Removed from current NetExec"',
                  "", "    Kept here for historical reference only — not shipped in the documented build.", ""]

    # badge row
    badges = [tier_badge(tier)]
    if c.get("ph"):
        badges.append(phase_badge(c["ph"]))
    badges.append(badge(m["category"].replace("_", " ").title(), "nb-cat"))
    badges += [badge(p, "nb-proto") for p in m["protocols"]]
    lines += ['<p class="nxc-badges">' + " ".join(badges) + "</p>", ""]

    # at-a-glance table
    req = c.get("req", [])
    req_str = ", ".join(f"`{r}`" for r in req) if req else "`none`"
    lines += ["| | |", "|---|---|"]
    lines += [f"| **Access tier** | {TIER_LABEL[tier]} |"]
    if c.get("ph"):
        lines += [f"| **Phase** | {PHASE_ICON.get(c['ph'],'')} {PHASE_LABEL.get(c['ph'], c['ph'])} |"]
    lines += [f"| **Protocols** | {', '.join('`'+p+'`' for p in m['protocols'])} |"]
    lines += [f"| **Requires** | {req_str} |"]
    lines += [f"| **Produces** | {produces_badges(c.get('prod', []))} |"]
    lines += [""]

    # extra prerequisite callout
    extras = [EXTRA_REQ_LABEL[r] for r in req if r in EXTRA_REQ_LABEL]
    if extras:
        lines += ['!!! warning "Extra prerequisite"',
                  "", f"    On top of the access tier above, this needs **{', '.join(extras)}**.", ""]

    # when to use it
    note = c.get("note")
    if note and note != "_not documented_":
        lines += ['!!! tip "When to use it"', "", f"    {note}", ""]

    # opsec
    lines += opsec_admonition(c.get("opsec"))

    # module options
    opt_keys = []
    if m["options_doc"]:
        body, opt_keys = options_table(m["options_doc"])
        lines += ['??? note "Module options (`-o KEY=value`)"', ""]
        # indent every physical line: a multi-line options doc must stay inside both the
        # collapsible block and its code fence
        lines += [("    " + l).rstrip() for l in "\n".join(body).splitlines()]
        lines += [""]

    # usage — content tabs per protocol
    lines += ["## Usage", ""]
    protos = m["protocols"] or ["smb"]
    opt_hint = (" " + " ".join(f"-o {k}=<value>" for k in opt_keys[:1])) if opt_keys else ""
    if len(protos) == 1:
        p = protos[0]
        lines += ["```bash", f"nxc {p} <target> -u <user> -p <pass> -M {name}{opt_hint}", "```", ""]
    else:
        for p in protos:
            lines += [f'=== "{p}"', "", "    ```bash",
                      f"    nxc {p} <target> -u <user> -p <pass> -M {name}{opt_hint}", "    ```", ""]
    if opt_keys:
        lines += [f"Options: {', '.join('`'+k+'`' for k in opt_keys)} — pass with `-o KEY=value`.", ""]

    # cross-links
    see = [f"[`{p}` protocol](../protocols/{p}.md)" for p in m["protocols"]]
    see.append("[Methodology / kill-chain](../methodology/index.md)")
    lines += ["## See also", "", " · ".join(see), ""]

    lines += ["---", "", f"<small>Source: `{m['file']}` ({m['loc']} lines)</small>"]
    return "\n".join(lines)


# --------------------------------------------------------------------------- #
# Protocol page
# --------------------------------------------------------------------------- #
def arg_table(groups, collapse_secondary=True):
    """Render argparse groups. Common groups stay open; the rest collapse."""
    primary = {"Authentication", "Command Execution", "Modules"}
    out = []
    for gname, acts in groups.items():
        rows = ["| Flag | Help | Default / choices |", "|---|---|---|"]
        for a in acts:
            flags = ", ".join(f"`{f}`" for f in a["flags"])
            help_ = a["help"]
            extra = []
            if a.get("choices") and len(a["choices"]) > 20:
                # -M lists every module: point at the module index instead of a wall of names
                extra.append(f"{len(a['choices'])} choices, see the [module index](../modules/index.md)")
            elif a.get("choices"):
                extra.append("choices: " + ", ".join(a["choices"]))
            if "default" in a:
                extra.append(f"default: `{a['default']}`")
            rows.append(f"| {flags} | {help_} | {'; '.join(extra)} |")
        if collapse_secondary and gname not in primary:
            out.append(f'??? info "{gname}"')
            out.append("")
            out += ["    " + r for r in rows]
            out.append("")
        else:
            out.append(f"### {gname}")
            out.append("")
            out += rows
            out.append("")
    return "\n".join(out)


def protocol_md(name, pdata, meta, modules_for_proto):
    lines = [f"# {name.upper()} protocol", ""]
    if meta:
        lines += [f'!!! abstract "Role in an engagement"', "", f"    {meta['phase_role']}", ""]
        help_txt = clean_help(pdata)
        if help_txt:
            lines += [f"_{help_txt}_", ""]
        if meta.get("first_touch"):
            lines += ['<div class="grid cards" markdown>', ""]
            for mod in meta["first_touch"]:
                md = DATA["modules"].get(mod, {})
                desc = clip(md.get("description", ""), 90) if md else ""
                lines += [f"-   __[`{mod}`](../modules/{slug(mod)}.md)__", ""]
                if desc:
                    lines += [f"    {desc}", ""]
            lines += ["</div>", ""]
        if meta.get("notes"):
            lines += [f'!!! tip "Notes"', "", f"    {meta['notes']}", ""]
    else:
        help_txt = clean_help(pdata)
        if help_txt:
            lines += [f"_{help_txt}_", ""]

    # modules first — that's what people scan for
    live = [n for n in modules_for_proto if not DATA["modules"][n]["removed"]]
    if live:
        lines += ["## Modules on this protocol", "",
                  f"{len(live)} module(s). Click a column header to sort.", "",
                  "| Module | Tier | Phase | Produces | Description |",
                  "|---|---|---|---|---|"]
        def _k(n):
            c = CURATED.get(n, {})
            return (PHASE_ORDER.index(c["ph"]) if c.get("ph") in PHASE_ORDER else 99, n.lower())
        for n in sorted(live, key=_k):
            m = DATA["modules"][n]
            c = CURATED.get(n, {})
            tier = tier_of(m, c)
            ph = phase_badge(c["ph"]) if c.get("ph") else ""
            prod = produces_badges(c.get("prod", [])) if c.get("prod") else ""
            lines.append(f"| [`{n}`](../modules/{slug(n)}.md) | {tier_badge(tier)} | {ph} | {prod} | "
                         f"{clip(m['description'], 80)} |")
        lines.append("")

    lines += ["## Command-line options", "",
              "Common groups are shown inline; the rest are collapsed — expand as needed.", ""]
    lines += [arg_table(pdata["groups"])]
    return "\n".join(lines)


# --------------------------------------------------------------------------- #
# Methodology page
# --------------------------------------------------------------------------- #
def legend_block():
    phases = " ".join(phase_badge(p) for p in PHASE_ORDER
                      if p in ("discovery", "vulnerability-check", "enumeration",
                               "credential-access", "privilege-escalation", "execution"))
    return [
        '??? abstract "Badge legend"', "",
        "    **Access tier** — what you must already hold:", "",
        f"    - {tier_badge('none')} no credential needed (pre-auth)",
        f"    - {tier_badge('cred')} any valid account, non-admin",
        f"    - {tier_badge('admin')} admin-level access (local admin / DC admin / SQL sysadmin / Backup Operator)", "",
        f"    **Phase** — where it sits in the kill chain: {phases}", "",
        "    **Produces** — red pills are high-value loot "
        f"({produces_badges(['cleartext-creds','hashes','shell'])}) vs informational "
        f"({produces_badges(['host-info','domain-info'])}).", "",
    ]


def methodology_md():
    buckets = defaultdict(lambda: defaultdict(list))  # tier -> phase -> [names]
    for n, m in DATA["modules"].items():
        if m["removed"] or n not in CURATED:
            continue
        c = CURATED[n]
        buckets[tier_for(c.get("req", []))][c["ph"]].append(n)

    walkthrough = (ROOT / "data/curated/walkthrough.md").read_text()

    lines = [
        "# Methodology / kill-chain view",
        "",
        '!!! abstract "How to read this page"', "",
        "    Two layers. First, a [full engagement walkthrough](#full-engagement-walkthrough-start-to-finish) "
        "that runs start-to-finish through a real AD test across four common starting scenarios. Second, the "
        "complete module set reorganised as a quick-reference lookup — **what do I already have, and what does "
        "that let me run next?** — split by situation, then by phase, with the reasoning for each module "
        "spelled out instead of just its name.", "",
    ]
    lines += legend_block()

    # scenario quick-jump cards
    lines += ['## Pick your starting point', "",
              '<div class="grid cards" markdown>', "",
              "-   :material-lan-disconnect: __[No AD account](#scenario-1-network-access-no-ad-account)__", "",
              "    On the network, no credential. Goal: turn access into one valid credential.", "",
              "-   :material-account-key: __[One low-priv credential](#scenario-2-assumed-breach-one-low-privilege-credential)__", "",
              "    Assumed breach. Goal: map the domain and find a path up.", "",
              "-   :material-shield-account: __[Local admin on a host](#scenario-3-local-admin-on-at-least-one-host)__", "",
              "    Dump credentials and spread laterally.", "",
              "-   :material-crown: __[Domain Admin reached](#scenario-4-domain-admin-reached-dominance-and-write-up)__", "",
              "    Prove impact and document the chain.", "",
              "</div>", ""]

    lines += [walkthrough, ""]

    lines += ["## Module quick reference, by situation", "",
              "Start from what you already hold and read down.", ""]
    for tier in TIER_ORDER:
        if buckets.get(tier):
            lines.append(f"- {TIER_ICON[tier]} [{TIER_LABEL[tier]}](#{slug(TIER_LABEL[tier])})")
    lines.append("")

    for tier in TIER_ORDER:
        phases = buckets.get(tier, {})
        if not phases:
            continue
        lines.append(f"## {TIER_LABEL[tier]}")
        lines.append("")
        lines.append(f'<p class="nxc-badges">{tier_badge(tier)}</p>')
        lines.append("")
        lines.append(TIER_BLURB[tier])
        lines.append("")
        for ph in PHASE_ORDER:
            mods = sorted(phases.get(ph, []), key=mod_sort_key)
            if not mods:
                continue
            lines.append(f"### {PHASE_ICON.get(ph,'')} {PHASE_LABEL.get(ph, ph.title())}")
            lines.append("")
            for n in mods:
                m = DATA["modules"][n]
                c = CURATED[n]
                extras = [EXTRA_REQ_LABEL[r] for r in c.get("req", []) if r in EXTRA_REQ_LABEL]
                extra_str = f" — needs **{', '.join(extras)}** on top of this" if extras else ""
                protos = proto_badges(m["protocols"])
                prod = produces_badges(c.get("prod", []))
                lines.append(f"**[`{n}`](../modules/{slug(n)}.md)** {protos}{extra_str}")
                lines.append("")
                lines.append(f"> {c.get('note', m['description'])}")
                lines.append("")
                lines.append(f"<p class=\"nxc-badges\">produces: {prod}</p>")
                lines.append("")
        lines.append("")
    return "\n".join(lines)


# --------------------------------------------------------------------------- #
# Index pages
# --------------------------------------------------------------------------- #
def index_md():
    n_mods = sum(1 for m in DATA["modules"].values() if not m["removed"])
    n_removed = sum(1 for m in DATA["modules"].values() if m["removed"])
    return f"""# NetExec Reference

Operator-first, generated-from-source documentation of
[NetExec](https://github.com/Pennyw0rth/NetExec) (nxc), built against **v1.5.1**
("Yippie-Ki-Yay", commit `3999b0ab`).

<div class="grid cards" markdown>

-   :material-sitemap: __Methodology / kill-chain__

    ---

    The fastest way in. Four engagement scenarios start-to-finish, then every module
    grouped by *what you already hold* → *what you can run next*.

    [:octicons-arrow-right-24: Open the kill-chain view](methodology/index.md)

-   :material-console-network: __Protocols__

    ---

    Per-protocol reference: every command-line flag, plus the modules that ride each
    protocol with their phase and loot at a glance.

    [:octicons-arrow-right-24: Browse {len(DATA['protocols'])} protocols](protocols/index.md)

-   :material-view-grid-plus: __All modules__

    ---

    {n_mods} active modules ({n_removed} more tracked as removed), each tagged with
    access tier, phase, prerequisites and output. Grouped by phase, sortable.

    [:octicons-arrow-right-24: Module index](modules/index.md)

-   :material-source-branch: __How it's built__

    ---

    Flags and docstrings are introspected from source; phase/requires/produces/opsec
    are curated on top. Nothing is transcribed from `--help`.

    [:octicons-arrow-right-24: How it works and regenerating against a newer nxc](about/how-it-works.md)

</div>

## First three commands on any engagement

```bash
nxc smb <range> --generate-hosts-file hosts.txt    # sweep: who's domain-joined, who's standalone
nxc smb <dc> -u '' -p '' --pass-pol                 # lockout policy before you spray anything
nxc ldap <dc> -u '' -p ''                           # confirm the domain name, try an anon bind
```

!!! tip "Start from what you hold"
    If you already have a credential, skip straight to the
    [module quick reference by situation](methodology/index.md#module-quick-reference-by-situation) —
    it's organised around exactly that question.

## Where to go next

- [How it works and why it exists](about/how-it-works.md)
- [Testing and benchmark](about/benchmark.md)
- [Development](about/development.md)
- [Changelog](https://github.com/imhasin/NetExec-Guide/blob/main/CHANGELOG.md)
"""


def proto_index_md(mods_by_proto):
    lines = ["# Protocol reference", "",
             "Each protocol page lists its command-line flags and the modules that run on it. "
             "Click a column header to sort.", "",
             "| Protocol | Modules | Role in an engagement |", "|---|---|---|"]
    for p in sorted(DATA["protocols"]):
        meta = PROTO_META.get(p, {})
        live = sum(1 for n in mods_by_proto.get(p, []) if not DATA["modules"][n]["removed"])
        lines.append(f"| [`{p}`]({p}.md) | {live} | {clip(meta.get('phase_role',''), 90)} |")
    return "\n".join(lines) + "\n"


def modules_index_md():
    live = [n for n in DATA["modules"] if n != "example module" and not DATA["modules"][n]["removed"]]
    removed = [n for n in DATA["modules"] if n != "example module" and DATA["modules"][n]["removed"]]

    lines = ["# All modules", "",
             f"{len(live)} active modules, grouped by kill-chain phase. "
             "Jump to the [full sortable table](#full-index) to look one up by name.", ""]
    lines += legend_block()

    # by phase
    by_phase = defaultdict(list)
    for n in live:
        c = CURATED.get(n, {})
        by_phase[c.get("ph", "enumeration")].append(n)

    lines += ["## By phase", ""]
    for ph in PHASE_ORDER:
        mods = sorted(by_phase.get(ph, []), key=mod_sort_key)
        if not mods:
            continue
        lines += [f"### {PHASE_ICON.get(ph,'')} {PHASE_LABEL.get(ph, ph.title())}", "",
                  "| Module | Tier | Protocols | Produces | Description |", "|---|---|---|---|---|"]
        for n in mods:
            m = DATA["modules"][n]
            c = CURATED.get(n, {})
            tier = tier_of(m, c)
            lines.append(f"| [`{n}`]({slug(n)}.md) | {tier_badge(tier)} | "
                         f"{', '.join('`'+p+'`' for p in m['protocols'])} | "
                         f"{produces_badges(c.get('prod', []))} | {clip(m['description'], 70)} |")
        lines.append("")

    # full sortable table
    lines += ["## Full index", "",
              "Every module A–Z (click a header to sort).", "",
              "| Module | Tier | Phase | Protocols | Category |", "|---|---|---|---|---|"]
    for n in sorted(live, key=mod_sort_key):
        m = DATA["modules"][n]
        c = CURATED.get(n, {})
        tier = tier_of(m, c)
        ph = PHASE_SHORT.get(c.get("ph"), "") if c.get("ph") else ""
        lines.append(f"| [`{n}`]({slug(n)}.md) | {tier_badge(tier)} | {ph} | "
                     f"{', '.join(m['protocols'])} | {m['category'].replace('_',' ').title()} |")
    lines.append("")

    if removed:
        lines += ['## Removed / historical', "",
                  "Tracked for reference; not in the current NetExec build.", "",
                  "| Module | Protocols | Category |", "|---|---|---|"]
        for n in sorted(removed, key=mod_sort_key):
            m = DATA["modules"][n]
            lines.append(f"| [`{n}`]({slug(n)}.md) | {', '.join(m['protocols'])} | "
                         f"{m['category'].replace('_',' ').title()} |")
        lines.append("")
    return "\n".join(lines)


# --------------------------------------------------------------------------- #
def main(docs=DOCS, nav_path=ROOT / "nav_snippet.yml"):
    check_unique_slugs(n for n in DATA["modules"] if n != "example module")
    write(docs / "index.md", index_md())

    mods_by_proto = defaultdict(list)
    for n, m in DATA["modules"].items():
        for p in m["protocols"]:
            mods_by_proto[p].append(n)
    for p in sorted(DATA["protocols"]):
        meta = PROTO_META.get(p, {})
        write(docs / f"protocols/{p}.md", protocol_md(p, DATA["protocols"][p], meta, mods_by_proto.get(p, [])))
    write(docs / "protocols/index.md", proto_index_md(mods_by_proto))

    for n, m in DATA["modules"].items():
        if n == "example module":
            continue
        write(docs / f"modules/{slug(n)}.md", module_md(n, m, CURATED.get(n)))
    write(docs / "modules/index.md", modules_index_md())

    write(docs / "methodology/index.md", methodology_md())

    # nav snippet (kept in sync with mkdocs.yml by hand)
    nav_lines = ["nav:", "  - Home: index.md",
                 "  - Methodology:",
                 "    - Kill-chain view: methodology/index.md",
                 "  - Protocols:",
                 "    - Overview: protocols/index.md"]
    for p in sorted(DATA["protocols"]):
        nav_lines.append(f"    - {p.upper()}: protocols/{p}.md")
    nav_lines += ["  - Modules:", "    - All modules: modules/index.md"]
    nav_path.write_text("\n".join(nav_lines) + "\n", encoding="utf-8")
    print(f"Wrote {len(DATA['protocols'])} protocol pages, "
          f"{sum(1 for n in DATA['modules'] if n != 'example module')} module pages.")


if __name__ == "__main__":
    main()
