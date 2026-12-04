---
name: diagram-regeneration
description: Regenerate presentation diagrams explicitly queued with state to_update, using each diagram's prompt and the editable SVG renderer constraints.
---

# Diagram regeneration

Use this skill when the user explicitly asks to regenerate presentation diagrams queued with `state: "to_update"` (for example, “Régénère les schémas marqués to_update à partir de leurs prompts et mets à jour le PowerPoint.”).

## Eligibility

- Read `presentation_model.py` and select only diagram references whose state is `to_update` and that are within the user's requested scope.
- Never regenerate `to_review` or `updated` diagrams just because they exist. A queued diagram is not permission to regenerate until the user asks.
- If no requested diagram is queued, do not edit assets; report that none are eligible.
- Treat `diagram_prompt_defaults` as the shared audience and rendering brief, and the diagram's `prompt` as its slide-specific brief. Combine them with `compose_diagram_prompt(PRESENTATION_MODEL, slide_model)` before generation; do not repeat shared instructions in each diagram's prompt.
- The slide title, `alt`, existing SVG, and neighboring slide content provide context, but do not silently override the composed prompt.

## Regeneration procedure

1. Read the shared defaults, selected slide-specific prompt, and current SVG. Use the composed prompt. Preserve the asset path and `alt` text. Do not change unrelated diagrams, slide content, notes, or animations.
2. Regenerate only the selected SVGs. Keep the output editable as vector shapes and preserve the prompt's exact visible labels and intended meaning. Choose a clear, flexible layout; do not treat the current positions as fixed or trace the SVG pixel by pixel.
3. Use a standalone SVG with a `640 × 420` viewBox and direct child elements supported by `render_library.py`: `rect`, `circle`, `line`, and `text`. `title` and `desc` metadata are allowed. Do not use raster images, groups, paths, polygons, filters, gradients, external fonts, or external resources.
4. Validate that each SVG parses, contains only supported elements, and that `_validate_model(PRESENTATION_MODEL)` succeeds.
5. Render the PowerPoint with `python render_library.py`. Verify slide count/order, changed diagram rendering, speaker notes, and preserved click animations.
6. After successful regeneration, set the diagram state to `to_review`, so the user can inspect the new result. If generation or validation fails, keep it `to_update` and report the failure.
7. Change a diagram to `updated` only after the user explicitly accepts or approves the regenerated result.

Report the slides and assets regenerated, the state transitions, and the validation performed. If rendering or inspection is incomplete, say so plainly.
