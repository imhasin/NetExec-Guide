"""The curated layer stays consistent with the introspected data and with the renderer's
vocabulary. A typo in a curated tag would otherwise silently change a module's tier/phase."""
import json
from pathlib import Path

import pytest
import yaml

import build_site as bs

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "data/generated/nxc.json").read_text())
CURATED = {}
for f in sorted((ROOT / "data/curated").glob("modules_*.yml")):
    part = yaml.safe_load(f.read_text())
    dup = set(part) & set(CURATED)
    assert not dup, f"module curated twice: {dup}"
    CURATED.update(part)
PROTO = yaml.safe_load((ROOT / "data/curated/protocols.yml").read_text())
LIVE = sorted(n for n, m in DATA["modules"].items() if not m["removed"] and n != "example module")
# deliberate: the VNC page points at the SMB-side vnc module that recovers saved VNC
# passwords to spray here (protocols.yml says so in its notes)
CROSS_PROTOCOL_OK = {("vnc", "vnc")}
KNOWN_REQ = set(bs.REQ_LABEL) | bs.ADMIN_REQS | bs.NONE_REQS | {"valid-cred"}


def test_every_live_module_is_curated():
    assert [n for n in LIVE if n not in CURATED] == []


def test_no_curated_entry_for_unknown_module():
    assert [n for n in CURATED if n not in DATA["modules"]] == []


@pytest.mark.parametrize("name", LIVE)
def test_curated_entry_is_complete(name):
    c = CURATED[name]
    assert c.get("ph") in bs.PHASE_ORDER, f"{name}: unknown phase {c.get('ph')!r}"
    assert isinstance(c.get("req"), list) and c["req"], f"{name}: req must be a non-empty list"
    assert set(c["req"]) <= KNOWN_REQ, f"{name}: unknown req tag {set(c['req']) - KNOWN_REQ}"
    assert isinstance(c.get("prod"), list)
    for k in ("opsec", "note"):
        assert isinstance(c.get(k), str) and c[k].strip() and c[k] != "_not documented_", f"{name}: {k}"


def test_every_protocol_has_curated_meta():
    assert sorted(DATA["protocols"]) == sorted(PROTO)
    for p, meta in PROTO.items():
        assert meta.get("phase_role"), p
        for mod in meta.get("first_touch", []):
            assert mod in LIVE, f"{p}: first_touch {mod!r} is not a live module"
            if (p, mod) in CROSS_PROTOCOL_OK:
                continue
            assert p in DATA["modules"][mod]["protocols"], f"{p}: {mod!r} does not run on {p}"


def test_module_protocols_exist():
    for n, m in DATA["modules"].items():
        assert set(m["protocols"]) <= set(DATA["protocols"]), n


def test_slugs_unique():
    bs.check_unique_slugs(n for n in DATA["modules"] if n != "example module")


def test_every_flag_is_rendered():
    """Flag fidelity: every long flag the parser defines appears on its protocol page."""
    for p, pdata in DATA["protocols"].items():
        page = (ROOT / f"docs/protocols/{p}.md").read_text()
        for acts in pdata["groups"].values():
            for a in acts:
                for f in a["flags"]:
                    assert f"`{f}`" in page, f"{p}: {f} missing from docs/protocols/{p}.md"


def test_walkthrough_links_point_at_real_pages():
    import re
    text = (ROOT / "data/curated/walkthrough.md").read_text()
    for target in re.findall(r"\]\(\.\./modules/([^)#]+)\.md", text):
        assert (ROOT / f"docs/modules/{target}.md").exists(), target


def test_module_counts_in_protocol_notes_are_current():
    """Notes like "30 modules" drift when NetExec adds modules: keep them true."""
    import re
    for p, meta in PROTO.items():
        live = sum(1 for n in LIVE if p in DATA["modules"][n]["protocols"])
        for n in re.findall(r"\b(\d+) (?:shared |dedicated )?modules?\b", meta.get("notes", "")):
            assert int(n) == live, f"{p}: notes say {n} modules, data has {live}"
