"""Table-driven unit tests for the renderer's helpers, with labelled cases."""
import pytest

import build_site as bs


@pytest.mark.parametrize("name,expected", [
    ("notepad", "notepad"),
    ("notepad++", "notepad-plus-plus"),      # regression: used to collide with notepad
    ("coerce_plus", "coerce-plus"),
    ("ms17-010", "ms17-010"),
    ("get-userPassword", "get-userpassword"),
    ("example module", "example-module"),
    ("../../etc/passwd", "etc-passwd"),      # never a path
])
def test_slug(name, expected):
    assert bs.slug(name) == expected


def test_slug_collision_is_refused():
    with pytest.raises(ValueError, match="both render"):
        bs.check_unique_slugs(["enum_dns", "enum-dns"])
    bs.check_unique_slugs(["notepad", "notepad++"])  # no collision any more


@pytest.mark.parametrize("text,n,expected", [
    ("short", 80, "short"),
    ("", 80, ""),
    (None, 80, ""),
    ("one two three four", 10, "one two…"),
    ("x" * 20, 10, "x" * 10 + "…"),           # no space to cut on
])
def test_clip(text, n, expected):
    assert bs.clip(text, n) == expected


# label: (curated req, requires_admin flag) -> tier
@pytest.mark.parametrize("req,admin_flag,tier", [
    ([], False, "cred"),
    ([], True, "admin"),
    (["none"], False, "none"),
    (["valid-cred"], False, "cred"),
    (["admin-cred"], False, "admin"),
    (["valid-cred", "sql-sysadmin"], False, "admin"),
    (["backup-operator-member"], False, "admin"),
    (["none", "listener"], False, "cred"),     # extra prerequisite lifts it out of pre-auth
    (["valid-cred"], True, "admin"),           # on_admin_login hook wins
])
def test_tier_of(req, admin_flag, tier):
    assert bs.tier_of({"requires_admin": admin_flag}, {"req": req}) == tier


@pytest.mark.parametrize("req,tier", [
    ([], "none"), (["none"], "none"), (["valid-cred"], "cred"),
    (["admin-cred-dc"], "admin"), (["sql-login"], "cred"),
])
def test_tier_for(req, tier):
    assert bs.tier_for(req) == tier


# labelled opsec texts -> admonition kind (danger = loud, success = quiet, note = neutral)
@pytest.mark.parametrize("opsec,kind", [
    ("Noisy: spawns a service on the target", "danger"),
    ("Writes a binary to disk and runs it; EDR will flag it", "danger"),
    ("Read-only LDAP query", "success"),
    ("Anonymous bind, no credential", "success"),
    ("Single query over RPC, but drops and runs a payload", "danger"),  # loud wins over quiet
    ("Depends on configuration", "note"),
    ("_not documented_", "note"),
    ("", "note"),
    (None, "note"),
])
def test_opsec_classification(opsec, kind):
    assert bs.opsec_admonition(opsec)[0].startswith(f"!!! {kind}")


def test_options_table_parses_name_description_lines():
    body, keys = bs.options_table("ACTION   what to do\nTARGET   the | target")
    assert keys == ["ACTION", "TARGET"]
    assert body[0] == "| Option | Description |"
    assert body[-1] == "| `TARGET` | the \\| target |"


def test_options_table_falls_back_to_code_block():
    body, keys = bs.options_table("free-form text that is not a table")
    assert keys == [] and body[0] == "```text" and body[-1] == "```"


def test_badge_escapes_label():
    assert bs.badge("<b>x</b>", "nb-proto") == '<span class="nxc-badge nb-proto">&lt;b&gt;x&lt;/b&gt;</span>'


@pytest.mark.parametrize("text,ticks", [("plain", 3), ("has ``` inside", 4), ("````` five", 6)])
def test_fence_cannot_be_closed_by_content(text, ticks):
    body = bs.fence(text)
    assert body[0] == "`" * ticks + "text" and body[-1] == "`" * ticks


def test_md_safe():
    assert bs._md_safe("a <b> & [c](javascript:x) | `d`\n e") == \
        "a &lt;b&gt; &amp; \\[c\\](javascript:x) \\| \\`d\\` e"
    assert bs._md_safe(None) is None
