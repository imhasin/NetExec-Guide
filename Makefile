# Test and benchmark targets. PY defaults to the local venv when it exists.
PY ?= $(if $(wildcard .venv/bin/python),.venv/bin/python,python3)
NXC_COMMIT ?= 3999b0ab
WIKI_COMMIT ?= 403b4c09ea790e2eba99ac3b09af72f5cc6ee65d
WORK = $(CURDIR)/.bench

.PHONY: test coverage golden site integration benchmark

test:
	$(PY) -m pytest -q tests

coverage:
	$(PY) -m pytest -q tests --cov=build_site --cov=reference_coverage --cov-report=term-missing --cov-fail-under=95

# regenerate docs/ and fail if anything changed (the golden test does the same in-process)
golden:
	$(PY) tools/build_site.py
	git diff --exit-code -- docs nav_snippet.yml
	test -z "$$(git status --porcelain -- docs)"

site:
	NO_MKDOCS_2_WARNING=1 $(PY) -m mkdocs build --strict

# Re-introspect the pinned NetExec build and require a byte-identical nxc.json.
integration:
	$(PY) -m venv $(WORK)/nxcenv
	$(WORK)/nxcenv/bin/pip install -q "git+https://github.com/Pennyw0rth/NetExec@$(NXC_COMMIT)"
	HOME=$(WORK)/home $(WORK)/nxcenv/bin/python tools/introspect.py $(WORK)/nxc.json
	cmp $(WORK)/nxc.json data/generated/nxc.json

# Reference-completeness benchmark against the official wiki at a pinned commit.
benchmark:
	test -d $(WORK)/NetExec-Wiki || git clone -q https://github.com/Pennyw0rth/NetExec-Wiki $(WORK)/NetExec-Wiki
	git -C $(WORK)/NetExec-Wiki -c advice.detachedHead=false checkout -q $(WIKI_COMMIT)
	$(PY) bench/reference_coverage.py --wiki $(WORK)/NetExec-Wiki --json bench/results.json
