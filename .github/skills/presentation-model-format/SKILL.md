---
name: presentation-model-format
description: Format presentation_model.py with Black after every modification to the presentation model.
---

# Presentation model formatting

Use this skill whenever `presentation_model.py` is created or modified.

## Workflow

1. After each modification to `presentation_model.py`, run `python -m black presentation_model.py` before making another model edit.
2. Before finishing, run `python -m black --check presentation_model.py`, `python -m py_compile presentation_model.py`, and `_validate_model(PRESENTATION_MODEL)` from `render_library`.
3. If Black is unavailable, install it with `python -m pip install black`; do not add it to runtime requirements solely for formatting.
4. Formatting must not change slide content or structure. Do not regenerate the PowerPoint for formatting-only changes. If the edit also changes rendered content, follow the normal rendering and inspection steps in `.github/copilot-instructions.md`.
