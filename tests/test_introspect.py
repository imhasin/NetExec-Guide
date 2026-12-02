"""introspect.module_static is pure AST work on a module file: it must not execute it and
must survive odd or hostile module source."""
import pytest

import introspect


def write(tmp_path, src):
    p = tmp_path / "m.py"
    p.write_text(src)
    return p


def test_extracts_hooks_attrs_and_imports(tmp_path):
    p = write(tmp_path, '''
import os
from impacket.dcerpc import x
class NXCModule:
    """Doc."""
    name = "m"
    description = "d"
    supported_protocols = ["smb"]
    opsec_safe = True
    multiple_hosts = False
    def options(self, context, module_options): pass
    def on_login(self, context, connection): pass
    def on_admin_login(self, context, connection): pass
''')
    st = introspect.module_static(p)
    assert st["hooks"] == ["on_login", "on_admin_login"]
    assert st["class_doc"] == "Doc."
    assert st["extra_attrs"] == {"opsec_safe": True, "multiple_hosts": False}
    assert st["imports"] == ["impacket", "os"]


def test_does_not_execute_module(tmp_path):
    marker = tmp_path / "ran"
    p = write(tmp_path, f'''
open({str(marker)!r}, "w").write("x")
class NXCModule:
    name = __import__("os").system("touch {marker}")
''')
    introspect.module_static(p)
    assert not marker.exists()


def test_non_literal_and_huge_attrs_are_bounded(tmp_path):
    p = write(tmp_path, "class NXCModule:\n    big = " + repr(list(range(5000))) + "\n    dyn = f()\n")
    st = introspect.module_static(p)
    assert "dyn" not in st["extra_attrs"]
    assert len(st["extra_attrs"]["big"]) <= 200


def test_last_class_wins(tmp_path):
    p = write(tmp_path, "class NXCModule:\n    def on_login(s): pass\nclass NXCModule:\n    def on_admin_login(s): pass\n")
    assert introspect.module_static(p)["hooks"] == ["on_admin_login"]


@pytest.mark.parametrize("src", ["x = 1\n", "class Other:\n    pass\n"])
def test_missing_class_raises_clear_error(tmp_path, src):
    with pytest.raises(ValueError, match="NXCModule"):
        introspect.module_static(write(tmp_path, src))


def test_syntax_error_raises(tmp_path):
    with pytest.raises(SyntaxError):
        introspect.module_static(write(tmp_path, "class NXCModule(:\n"))


def test_undecodable_bytes_are_replaced(tmp_path):
    p = tmp_path / "m.py"
    p.write_bytes(b"# \xff\xfe\nclass NXCModule:\n    pass\n")
    assert introspect.module_static(p)["hooks"] == []
