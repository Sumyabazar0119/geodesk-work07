"""Docs-as-code checks for the Diátaxis pages (W07).

* every public symbol is listed in the reference page and its signature matches the code;
* every ```python block in the tutorial and how-to pages runs and prints exactly
  the ```text block that follows it (Bhatti p. 94 "Trustworthy");
* the tutorial has at most 10 numbered steps (Bhatti Ch. 2, pp. 31-32).
"""
import inspect
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

import geodesk

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs" / "source"
PAGES = ["howto/interval.md", "howto/nodata.md", "howto/size.md", "tutorial.md"]


def fenced_blocks(text):
    return re.findall(r"```(\w+)\n(.*?)```", text, re.S)


def test_every_public_symbol_is_in_the_reference_page():
    reference = (DOCS / "reference_symbols.md").read_text(encoding="utf-8")
    for name in geodesk.__all__:
        assert f"`{name}" in reference, f"{name} missing from reference_symbols.md"


def test_documented_signatures_match_the_code():
    reference = (DOCS / "reference_symbols.md").read_text(encoding="utf-8")
    generator = inspect.signature(geodesk.ContourGenerator).parameters
    assert generator["max_size_mb"].default == 200.0 and "max_size_mb=200.0" in reference
    assert generator["max_nodata_ratio"].default == 0.2 and "max_nodata_ratio=0.2" in reference
    generate = inspect.signature(geodesk.ContourGenerator.generate).parameters
    assert generate["output_layer_id"].default == "layer_contour_9a21"
    assert 'output_layer_id="layer_contour_9a21"' in reference


def test_tutorial_has_at_most_ten_steps():
    text = (DOCS / "tutorial.md").read_text(encoding="utf-8")
    steps = re.findall(r"^### (\d+)\. ", text, re.M)
    assert 1 <= len(steps) <= 10


@pytest.mark.parametrize("page", PAGES)
def test_page_code_blocks_print_the_documented_output(page, tmp_path):
    blocks = fenced_blocks((DOCS / page).read_text(encoding="utf-8"))
    env = {**os.environ, "PYTHONPATH": str(ROOT / "src")}
    checked = 0
    for position, (language, code) in enumerate(blocks):
        if language != "python":
            continue
        expected = next((c for lang, c in blocks[position + 1:] if lang == "text"), None)
        result = subprocess.run([sys.executable, "-c", code], capture_output=True,
                                text=True, cwd=tmp_path, env=env)
        assert result.returncode == 0, result.stderr
        assert result.stdout.strip() == expected.strip()
        checked += 1
    assert checked >= 1
