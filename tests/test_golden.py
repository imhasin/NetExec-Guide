"""Golden files: the committed docs/ and nav_snippet.yml are exactly what the generator
produces from the committed data. Hand edits or a stale regeneration fail here."""
import filecmp
from pathlib import Path

import build_site as bs

ROOT = Path(__file__).resolve().parent.parent
GENERATED = ["index.md", "protocols", "modules", "methodology"]


def _files(base):
    out = {}
    for g in GENERATED:
        p = base / g
        for f in ([p] if p.is_file() else sorted(p.rglob("*.md"))):
            out[str(f.relative_to(base))] = f
    return out


def test_docs_match_generator(tmp_path):
    nav = tmp_path / "nav_snippet.yml"
    bs.main(docs=tmp_path / "docs", nav_path=nav)
    fresh, committed = _files(tmp_path / "docs"), _files(ROOT / "docs")
    assert sorted(fresh) == sorted(committed), "page set differs: re-run tools/build_site.py"
    stale = [k for k in fresh if not filecmp.cmp(fresh[k], committed[k], shallow=False)]
    assert not stale, f"stale generated pages (re-run tools/build_site.py): {stale[:10]}"
    assert nav.read_text() == (ROOT / "nav_snippet.yml").read_text()


def test_generator_is_deterministic(tmp_path):
    bs.main(docs=tmp_path / "a", nav_path=tmp_path / "a.yml")
    bs.main(docs=tmp_path / "b", nav_path=tmp_path / "b.yml")
    a, b = _files(tmp_path / "a"), _files(tmp_path / "b")
    assert all(a[k].read_bytes() == b[k].read_bytes() for k in a)
