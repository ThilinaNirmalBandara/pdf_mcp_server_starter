from pathlib import Path

import pytest
from tools.shared import WORKSPACE, _ensure_pdf, _safe_path

def test_allows_file_inside_workspace():
    assert _safe_path(WORKSPACE / "test.txt") == WORKSPACE / "test.txt"

def test_rejects_file_outside_workspace():
    with pytest.raises(ValueError):
        _safe_path("/outside/workspace.txt")
        
def test_blocks_sibling_folder():
    with pytest.raises(ValueError):
        _safe_path("../workspace_private/secret.pdf")


def test_blocks_parent_traversal():
    with pytest.raises(ValueError):
        _safe_path("../../etc/passwd.pdf")


def test_ensure_pdf_rejects_non_pdf():
    with pytest.raises(ValueError):
        _ensure_pdf(Path("notes.txt"))
