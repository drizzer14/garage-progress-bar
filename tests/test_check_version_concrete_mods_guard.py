# -*- coding: utf-8 -*-
"""Pin check_version's concrete mods-folder guard (concrete mods/N.N.N.N/ in player docs)."""
import importlib.util
import os
import sys

import pytest

_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(_ROOT, "build"))
_spec = importlib.util.spec_from_file_location(
    "check_version_concrete", os.path.join(_ROOT, "build", "check_version.py"))
_cv = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cv)

DOCS = ("README.md", "INSTALL.md", "dist/INSTALL.txt", "installer/readme.txt",
        "installer/readme_other.txt")


def _hits(root):
    return sorted({(r[0], r[1]) for r in _cv._check_generic_mods_path(root=str(root))})


def _write(root, rel, text):
    p = root / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")


@pytest.mark.parametrize("doc", DOCS)
@pytest.mark.parametrize("path", [r"mods\2.4.2.0\x","mods/2.4.2.0/x"])
def test_flags_both_slash_forms_in_every_doc(tmp_path, doc, path):
    _write(tmp_path, doc, "Copy into " + path + "\n")
    assert _hits(tmp_path) == [(doc, 1)]


def test_placeholder_not_flagged(tmp_path):
    for doc in DOCS:
        _write(tmp_path, doc, r"Copy into mods\x.x.x.x\ or mods/x.x.x.x/" + "\n")
    assert _hits(tmp_path) == []


def test_release_notes_section_exempt(tmp_path):
    _write(tmp_path, "README.md", "## Release notes\n\n- moved to mods/2.4.2.0/\n")
    assert _hits(tmp_path) == []


def test_releases_and_install_heading_not_exempt(tmp_path):
    _write(tmp_path, "README.md", "## Releases & install\n\nmods/2.4.2.0/\n")
    assert _hits(tmp_path) == [("README.md", 3)]


def test_fenced_release_heading_does_not_exempt(tmp_path):
    _write(tmp_path, "README.md", "```\n# release\n```\nmods/2.4.2.0/\n")
    assert _hits(tmp_path) == [("README.md", 4)]
