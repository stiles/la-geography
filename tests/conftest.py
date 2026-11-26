"""Shared pytest setup for data-dependent layer tests.

These tests read processed layers from data/standard/, which is gitignored.
Populate it first with `make s3-download` (or `make fetch standardize`).
"""

import os
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).parent.parent
DATA_DIR = REPO_ROOT / "data" / "standard"


def pytest_collection_modifyitems(config, items):
    if DATA_DIR.is_dir() and any(DATA_DIR.glob("*.geojson")):
        return
    skip = pytest.mark.skip(reason="data/standard/ is empty; run `make s3-download` first")
    for item in items:
        item.add_marker(skip)


@pytest.fixture(autouse=True)
def _run_from_repo_root(monkeypatch):
    """Tests use paths relative to the repo root."""
    monkeypatch.chdir(REPO_ROOT)
