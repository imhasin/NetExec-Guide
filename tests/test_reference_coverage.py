"""The benchmark scorer itself, on a tiny labelled fixture."""
import json

import reference_coverage as rc


def test_prf_edges():
    assert rc._prf(0, 0, 0) == (0.0, 0.0, 0.0)
    assert rc._prf(2, 0, 2) == (1.0, 0.5, 0.667)


def test_score_modules_counts_stale_names():
    s = rc.score_modules({"a", "b", "gone", "typo"}, live={"a", "b", "c"}, removed={"gone"})
    assert (s["true_positive"], s["missing"], s["stale_or_unknown"]) == (2, ["c"], ["gone", "typo"])
    assert s["stale_that_are_removed_upstream"] == ["gone"]
    assert (s["precision"], s["recall"]) == (0.5, 0.667)


def test_flag_match_is_whole_flag():
    s = rc.score_flags("use --pass-pol here, not --users-export", {"--pass-pol", "--users", "--shares"})
    assert s["flags_shown"] == 1


def test_wiki_scoring_on_fixture(tmp_path):
    nxc = {"modules": {"laps": {"removed": False}, "gpp_password": {"removed": False},
                       "mimikatz": {"removed": True}},
           "protocols": {"smb": {"groups": {"g": [{"flags": ["-u", "--shares"]}]}}}}
    (tmp_path / "nxc.json").write_text(json.dumps(nxc))
    docs = tmp_path / "docs" / "modules"
    docs.mkdir(parents=True)
    (docs / "laps.md").write_text("# `laps`\n")
    (docs / "gpp-password.md").write_text("# `gpp_password`\n")
    (docs / "mimikatz.md").write_text("# `mimikatz`\n\n!!! warning \"Removed from current NetExec\"\n")
    (tmp_path / "docs" / "p.md").write_text("`--shares`")
    wiki = tmp_path / "wiki"
    wiki.mkdir()
    (wiki / "a.md").write_text("nxc smb x -M laps\nnxc smb x -M mimikatz\ngpp\\_password\n")
    cur = tmp_path / "cur"
    cur.mkdir()
    (cur / "modules_a.yml").write_text("laps: {ph: enumeration, req: [valid-cred], prod: [], opsec: q, note: n}\n")
    r = rc.run(wiki=wiki, nxc_json=tmp_path / "nxc.json", docs=tmp_path / "docs", curated=cur)
    assert r["guide"]["modules"]["recall"] == 1.0 and r["guide"]["modules"]["precision"] == 1.0
    assert r["guide"]["flags"]["recall"] == 1.0
    assert r["guide"]["curated"]["fully_curated"] == 1
    assert r["wiki"]["modules"]["true_positive"] == 1
    assert r["wiki"]["modules"]["stale_or_unknown"] == ["mimikatz"]
    assert r["wiki"]["modules_mentioned_anywhere"] == 2  # gpp\_password de-escaped
    assert r["wiki"]["flags"]["recall"] == 0.0


def test_oversized_and_symlinked_pages_skipped(tmp_path):
    (tmp_path / "big.md").write_bytes(b"x" * (rc.MAX_FILE_BYTES + 1))
    (tmp_path / "link.md").symlink_to("/etc/hostname")
    (tmp_path / "ok.md").write_text("ok")
    assert rc.read_tree(tmp_path) == "ok"


def test_cli_writes_json_and_table(tmp_path, capsys):
    out = tmp_path / "r.json"
    assert rc.main(["--json", str(out)]) == 0
    res = json.loads(out.read_text())
    assert res["guide"]["modules"]["recall"] == 1.0
    assert res["guide"]["flags"]["recall"] == 1.0
    assert "guide" in capsys.readouterr().out
