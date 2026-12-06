"""Hostile upstream text: NetExec module authors control descriptions, option docs, help
strings, choices and defaults. None of it may become live markup, a link, or break the
page structure (blockquote, table row, code fence)."""
import copy
import re

import markdown
import pytest

import build_site as bs

EXTS = ["abbr", "admonition", "attr_list", "def_list", "footnotes", "md_in_html", "tables",
        "pymdownx.details", "pymdownx.superfences", "pymdownx.tabbed", "pymdownx.inlinehilite"]

HOSTILE = [
    "<script>alert(1)</script>",
    "<img src=x onerror=alert(1)>",
    "[click](javascript:alert(1))",
    "![x](javascript:alert(1))",
    "<a href='javascript:alert(1)'>x</a>",
    "col | injected | cells",
    "line one\n\n<script>alert(2)</script>\nline three",
    "`code` ``` fence ``` <b>",
    "&lt;script&gt; double-encoded",
    "<javascript:alert(1)>",
]


def render(md_text):
    return markdown.markdown(md_text, extensions=EXTS)


def assert_inert(html_out):
    low = html_out.lower()
    assert "<script" not in low
    assert "<img" not in low
    assert not re.search(r"""<a\s[^>]*href\s*=\s*["']?\s*javascript:""", low)
    assert not re.search(r"<[a-z][^>]*\son\w+\s*=", low)  # no live event-handler attribute


def hostile_module(desc, opts=""):
    return {"description": desc, "removed": False, "protocols": ["smb"], "category": "ENUMERATION",
            "requires_admin": False, "options_doc": opts, "file": "nxc/modules/x.py", "loc": 1}


@pytest.mark.parametrize("payload", HOSTILE)
def test_module_page_is_inert(payload, monkeypatch):
    data = {"modules": {"evil": hostile_module(payload, f"OPT   {payload}\n{payload}")},
            "protocols": {"smb": {"help": payload, "groups": {}}}}
    bs._neutralise_upstream(data)
    page = bs.module_md("evil", data["modules"]["evil"], None)
    # the description stays a single blockquote line
    quote = [l for l in page.splitlines() if l.startswith("> ")]
    assert len(quote) == 1
    assert_inert(render(page))


@pytest.mark.parametrize("payload", HOSTILE)
def test_option_doc_fallback_cannot_escape_fence(payload):
    body, _ = bs.options_table(f"not a table ```\n```\n{payload}")
    out = render("\n".join(body))
    assert out.count("<pre") == 1 and "<script" not in out.lower()


@pytest.mark.parametrize("payload", HOSTILE)
def test_protocol_tables_keep_their_shape(payload, monkeypatch):
    data = {
        "modules": {"evil": hostile_module(payload)},
        "protocols": {"smb": {"help": payload, "groups": {
            "Authentication": [{"flags": ["--x"], "help": payload, "choices": [payload, "b"],
                                "default": payload}]}}},
    }
    bs._neutralise_upstream(data)
    monkeypatch.setattr(bs, "DATA", data)
    monkeypatch.setattr(bs, "CURATED", {})
    page = bs.protocol_md("smb", data["protocols"]["smb"], {}, ["evil"])
    out = render(page)
    assert_inert(out)
    # every table row still has exactly the header's column count
    for table in re.findall(r"<table>.*?</table>", out, re.S):
        head = len(re.findall(r"<th[ >]", table.split("</thead>")[0]))
        for row in re.findall(r"<tr>(.*?)</tr>", table.split("</thead>")[1], re.S):
            assert len(re.findall(r"<td[ >]", row)) == head


@pytest.mark.parametrize("bad", ["../../etc/passwd", "a/b", "x`y", "<b>", "", "a" * 65, "evil\nname"])
def test_unexpected_names_are_refused(bad):
    m = hostile_module("d")
    m["category"] = bad
    if bad:  # an empty category is allowed (rendered as "none")
        with pytest.raises(ValueError):
            bs._neutralise_upstream({"modules": {"ok": m}, "protocols": {}})
    with pytest.raises(ValueError):
        bs._neutralise_upstream({"modules": {bad: hostile_module("d")}, "protocols": {}})
    with pytest.raises(ValueError):
        bs._neutralise_upstream({"modules": {}, "protocols": {bad: {"help": "", "groups": {}}}})


def test_huge_description_is_linear():
    import time
    data = {"modules": {"big": hostile_module("[|<" * 200_000)}, "protocols": {}}
    t = time.perf_counter()
    bs._neutralise_upstream(data)
    bs.module_md("big", data["modules"]["big"], None)
    assert time.perf_counter() - t < 2


def test_opsec_regex_is_not_quadratic():
    import time
    t = time.perf_counter()
    bs.opsec_admonition("RPC " * 50_000)  # QUIET_RE has "RPC .*call"
    assert time.perf_counter() - t < 2


def test_neutralise_does_not_touch_real_data_shape():
    data = copy.deepcopy(bs.DATA)  # already neutralised at import: idempotent on names
    for n in data["modules"]:
        bs._check_name("module", n)


@pytest.mark.parametrize("payload", HOSTILE)
def test_group_titles_and_flags_are_inert(payload):
    act = {"flags": [f"--x{payload}"], "dest": "x", "help": "h", "action": "store"}
    data = {"modules": {}, "protocols": {"smb": {"help": "", "groups": {payload: [act]}}}}
    bs._neutralise_upstream(data)
    for collapse in (True, False):
        assert_inert(render(bs.arg_table(data["protocols"]["smb"]["groups"], collapse_secondary=collapse)))
