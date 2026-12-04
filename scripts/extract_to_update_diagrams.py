"""Export diagrams queued for regeneration from the presentation model."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import presentation_model
import render_library


def get_queued_diagrams(asset_filters: list[str] | None = None):
    render_library._validate_model(presentation_model.PRESENTATION_MODEL)
    filters = set(asset_filters or [])
    queued = []

    for slide_number, slide in enumerate(presentation_model.PRESENTATION_MODEL["slides"], start=1):
        diagram = slide.get("diagram")
        if not isinstance(diagram, dict) or diagram.get("state") != "to_update":
            continue

        asset = diagram["asset"]
        if filters and asset not in filters:
            continue

        asset_path = ROOT / asset
        if not asset_path.is_file():
            raise FileNotFoundError(f"Diagram asset not found: {asset_path}")

        queued.append(
            {
                "slide_number": slide_number,
                "slide_title": slide["title"],
                "asset": asset,
                "asset_absolute_path": str(asset_path),
                "alt": diagram["alt"],
                "prompt": render_library.compose_diagram_prompt(
                    presentation_model.PRESENTATION_MODEL, slide
                ),
                "svg": asset_path.read_text(encoding="utf-8"),
            }
        )

    return queued


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Export all or selected to_update diagrams as JSON."
    )
    parser.add_argument(
        "assets",
        nargs="*",
        help="Optional relative asset paths, for example resources/diagrams/computer.svg",
    )
    parser.add_argument(
        "--output",
        type=Path,
        help="Write the JSON export to this file instead of only stdout.",
    )
    args = parser.parse_args()

    try:
        queued = get_queued_diagrams(args.assets)
    except Exception as exc:
        print(f"Erreur: {exc}", file=sys.stderr)
        return 1

    payload = {
        "count": len(queued),
        "diagrams": queued,
    }
    rendered = json.dumps(payload, ensure_ascii=False, indent=2)

    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered + "\n", encoding="utf-8")
        print(f"{len(queued)} schéma(s) exporté(s) vers {args.output}")
    else:
        print(rendered)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
