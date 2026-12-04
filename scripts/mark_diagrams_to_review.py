"""Mark successfully regenerated diagram assets as to_review."""

from __future__ import annotations

import argparse
import importlib
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
MODEL_PATH = ROOT / "presentation_model.py"
SUPPORTED_SVG_ELEMENTS = {"rect", "circle", "line", "text"}


def validate_svg(asset: str) -> None:
    asset_path = (ROOT / asset).resolve()
    try:
        asset_path.relative_to(ROOT)
    except ValueError as exc:
        raise ValueError(f"Le diagramme doit etre dans le depot: {asset}") from exc
    if not asset_path.is_file():
        raise FileNotFoundError(f"Fichier SVG introuvable: {asset_path}")

    root = ET.parse(asset_path).getroot()
    if root.attrib.get("viewBox") != "0 0 640 420":
        raise ValueError(f"{asset}: viewBox attendu 0 0 640 420")

    namespace = "{http://www.w3.org/2000/svg}"
    for element in root:
        tag = element.tag.removeprefix(namespace)
        if tag not in SUPPORTED_SVG_ELEMENTS | {"title", "desc"}:
            raise ValueError(f"{asset}: element SVG non pris en charge <{tag}>")


def mark_asset(source: str, asset: str) -> str:
    if asset not in source:
        raise ValueError(f"Le modele ne contient pas l'asset {asset}")

    asset_marker = repr(asset)
    if asset_marker not in source:
        asset_marker = f'"{asset}"'
    asset_index = source.find(asset_marker)
    if asset_index < 0:
        raise ValueError(f"Le modele ne contient pas l'asset {asset}")

    next_asset_index = source.find("'asset':", asset_index + len(asset_marker))
    if next_asset_index < 0:
        next_asset_index = len(source)

    block = source[asset_index:next_asset_index]
    state_markers = (
        ("'state': 'to_update'", "'state': 'to_review'"),
        ('"state": "to_update"', '"state": "to_review"'),
    )
    marker_pair = next(
        ((queued_marker, review_marker) for queued_marker, review_marker in state_markers if queued_marker in block),
        None,
    )
    if marker_pair is None:
        if any(review_marker in block for _, review_marker in state_markers):
            raise ValueError(f"{asset}: déjà à l'état to_review")
        raise ValueError(f"{asset}: aucun état to_update trouvé")

    queued_marker, review_marker = marker_pair
    absolute_marker = source.find(queued_marker, asset_index)
    return (
        source[:absolute_marker]
        + review_marker
        + source[absolute_marker + len(queued_marker):]
    )


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Passe des diagrammes regeneres de to_update a to_review."
    )
    parser.add_argument(
        "assets",
        nargs="+",
        help="Chemins relatifs des SVG a marquer.",
    )
    args = parser.parse_args()

    original = MODEL_PATH.read_text(encoding="utf-8")
    updated = original

    try:
        for asset in dict.fromkeys(args.assets):
            validate_svg(asset)
            updated = mark_asset(updated, asset)

        if updated != original:
            MODEL_PATH.write_text(updated, encoding="utf-8")

        importlib.invalidate_caches()
        model_module = importlib.import_module("presentation_model")
        importlib.reload(model_module)
        from render_library import _validate_model

        _validate_model(model_module.PRESENTATION_MODEL)
    except Exception as exc:
        if updated != original:
            MODEL_PATH.write_text(original, encoding="utf-8")
        print(f"Erreur: {exc}", file=sys.stderr)
        return 1

    marked = [asset for asset in dict.fromkeys(args.assets)]
    print(f"{len(marked)} schéma(s) passé(s) de to_update à to_review.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
