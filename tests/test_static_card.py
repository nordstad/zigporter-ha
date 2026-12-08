"""The card must load entirely from Home Assistant, without third-party CDNs."""

import re
from pathlib import Path

CARD = (
    Path(__file__).resolve().parents[1]
    / "custom_components"
    / "zigporter"
    / "static"
    / "zigporter-network-map-card.js"
)
IMPORT_RE = re.compile(r"""^\s*(?:import|export)\b[^;]*?\bfrom\s+["']([^"']+)["']""", re.M | re.S)


def test_card_imports_are_local_files():
    specifiers = IMPORT_RE.findall(CARD.read_text())

    assert specifiers
    for spec in specifiers:
        assert spec.startswith("./"), f"non-local import: {spec}"
        assert (CARD.parent / spec).is_file(), f"missing import target: {spec}"
