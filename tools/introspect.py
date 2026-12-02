#!/usr/bin/env python3
"""Introspect an installed NetExec and dump protocols/args/modules to JSON.

Usage (inside a venv with NetExec installed):
    python tools/introspect.py data/generated/nxc.json

Mechanical facts only (names, options, hooks, descriptions). Human fields live in data/curated/.
"""
import argparse
import ast
import inspect
import json
import sys
from pathlib import Path

# NetExec itself is imported inside main(): module_static() is pure AST work and is
# unit-tested without NetExec installed.


class _Stop(Exception):
    def __init__(self, parser):
        self.parser = parser


def get_root_parser():
    from nxc import cli
    orig = argparse.ArgumentParser.parse_args
    def fake(self, *a, **k):
        raise _Stop(self)
    argparse.ArgumentParser.parse_args = fake
    sys.argv = ["nxc", "smb", "x"]
    try:
        cli.gen_cli_args()
    except _Stop as s:
        return s.parser
    finally:
        argparse.ArgumentParser.parse_args = orig
    raise RuntimeError("no parser captured")


def action_info(a):
    kind = type(a).__name__.replace("_", "").replace("Action", "") or "store"
    d = {
        "flags": list(a.option_strings),
        "dest": a.dest,
        "help": (a.help or "").strip() if a.help != argparse.SUPPRESS else "",
        "action": kind,
    }
    if a.metavar is not None:
        d["metavar"] = a.metavar if isinstance(a.metavar, str) else list(a.metavar)
    if a.choices:
        d["choices"] = sorted(map(str, a.choices))
    if a.nargs is not None:
        d["nargs"] = str(a.nargs)
    if a.default not in (None, argparse.SUPPRESS, [], False):
        d["default"] = a.default if isinstance(a.default, (str, int, float, bool)) else str(a.default)
    if a.const not in (None, False, True):
        d["const"] = str(a.const)
    if a.type is not None:
        d["type"] = getattr(a.type, "__name__", str(a.type))
    return d


def protocol_args(sub):
    groups = {}
    mutex = {}
    for ag in sub._action_groups:
        acts = [action_info(a) for a in ag._group_actions if a.option_strings and a.help != argparse.SUPPRESS]
        if acts:
            groups[ag.title] = acts
    for mg in sub._mutually_exclusive_groups:
        mutex_flags = [a.option_strings[0] for a in mg._group_actions if a.option_strings]
        if mutex_flags:
            mutex.setdefault("groups", []).append(mutex_flags)
    pos = [a.dest for a in sub._actions if not a.option_strings and a.dest != "help"]
    return {"groups": groups, "mutually_exclusive": mutex.get("groups", []), "positionals": pos}


def module_static(path):
    src = Path(path).read_text(encoding="utf-8", errors="replace")
    tree = ast.parse(src)
    classes = [n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == "NXCModule"]
    if not classes:
        raise ValueError(f"{path}: no top-level NXCModule class")
    cls = classes[-1]
    hooks = [n.name for n in cls.body if isinstance(n, ast.FunctionDef) and n.name.startswith("on_")]
    attrs = {}
    for n in cls.body:
        if isinstance(n, ast.Assign):
            for t in n.targets:
                if isinstance(t, ast.Name):
                    try:
                        attrs[t.id] = ast.literal_eval(n.value)
                    except Exception:
                        pass
    return {
        "class_doc": ast.get_docstring(cls) or "",
        "hooks": hooks,
        "extra_attrs": {k: (v if isinstance(v, (str, int, float, bool, type(None))) else repr(v)[:200]) for k, v in attrs.items() if k not in ("name", "description", "supported_protocols")},
        "imports": sorted({(n.module if isinstance(n, ast.ImportFrom) else a.name).split(".")[0]
                           for n in ast.walk(tree) if isinstance(n, (ast.Import, ast.ImportFrom))
                           for a in (n.names if isinstance(n, ast.Import) else [None]) if (isinstance(n, ast.ImportFrom) and n.module) or isinstance(n, ast.Import)}),
        "loc": len(src.splitlines()),
    }


def main(out):
    import nxc
    from nxc.helpers.misc import CATEGORY
    # A fresh NetExec install has no ~/.nxc yet (nxc creates it on first run), and building
    # the parser lists ~/.nxc/modules for custom modules: create the empty dir so CI works.
    (Path.home() / ".nxc" / "modules").mkdir(parents=True, exist_ok=True)
    root = get_root_parser()
    sub_action = [a for a in root._actions if isinstance(a, argparse._SubParsersAction)][0]
    protocols = {}
    for name, sp in sub_action.choices.items():
        protocols[name] = {"help": next((c.help for c in sub_action._choices_actions if c.dest == name), ""), **protocol_args(sp)}
    generic = protocol_args(root)

    from nxc.loaders.moduleloader import ModuleLoader
    import logging
    modules_dir = Path(nxc.__file__).parent / "modules"
    from nxc.loaders.moduleloader import ModuleLoader as ML
    loader = ML.__new__(ML)
    loader.logger = __import__("nxc.logger", fromlist=["nxc_logger"]).nxc_logger
    mods = {}
    for p in sorted(modules_dir.glob("*.py")):
        if p.name == "__init__.py":
            continue
        try:
            spec = ML.load_module_file(str(p)).NXCModule
            st = module_static(p)
        except Exception as e:  # noqa
            print("skip", p, e, file=sys.stderr)
            continue
        desc = spec.description
        info = {
            "name": spec.name,
            "file": f"nxc/modules/{p.name}",
            "description": desc,
            "removed": desc.strip().upper().startswith("[REMOVED]"),
            "protocols": list(spec.supported_protocols),
            "category": spec.category.name if isinstance(spec.category, CATEGORY) else str(spec.category),
            "requires_admin": hasattr(spec, "on_admin_login"),
            # cleandoc: Python 3.13+ dedents docstrings at compile time, older versions do not;
            # normalise so the output is the same on every Python version
            "options_doc": inspect.cleandoc(spec.options.__doc__ or "").strip(),
            "opsec_safe": getattr(spec, "opsec_safe", None),
            "multiple_hosts": getattr(spec, "multiple_hosts", None),
            **st,
        }
        mods[spec.name] = info
    out_data = {
        "nxc_version": nxc.__version__ if hasattr(nxc, "__version__") else None,
        "generic_options": generic,
        "protocols": protocols,
        "modules": mods,
    }
    Path(out).write_text(json.dumps(out_data, indent=1, sort_keys=True))
    print(f"{len(protocols)} protocols, {len(mods)} modules -> {out}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "nxc.json")
