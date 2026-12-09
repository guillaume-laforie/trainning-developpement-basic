# Copilot project instructions

This repository contains a French-language, three-hour software-development training presentation for Product Owners in a software editor for medical laboratories.

## Project structure

- `presentation_model.py` is the source of truth for slide content, notes, diagram references, and regeneration prompts.
- `render_library.py` validates the model and renders the deck with `Ascentry_template.pptx`.
- `resources/diagrams/*.svg` contains the editable vector diagrams referenced by the model.
- `PO_Comprendre_le_developpement_Lab_Middleware_Ascentry.pptx` is the generated presentation. Do not edit it manually; regenerate it after changes to rendered content or SVG assets.

## Model and diagram conventions

- After every modification to `presentation_model.py`, immediately apply `.github/skills/presentation-model-format/SKILL.md` before editing the model again.
- `PRESENTATION_MODEL["slides"]` is an ordered list containing content slides, `section_divider` records, and `interlude` records; its order is authoritative, so do not store slide numbers in the model. The renderer numbers content slides by their order and section dividers sequentially from `01`.
- The table of contents shows each section's duration in smaller parenthetical text, calculated by summing the `minutes` of slides after its divider and before the next divider; this includes interludes.
- `render_library.py` accepts `--date` (`DD/MM/YYYY`) and `--start-time` (`HH:MM`); omitted values use the current local date and time. `regenerate_presentation.bat` supplies the planned session date and start time explicitly; update these parameters when the schedule changes. Each section divider's speaker notes show its scheduled start time, calculated from cumulative slide durations, including slides before the first section and interludes.
- Content slides may use exactly one of `points` (bullets), `content` (plain text, with lines beginning `-` rendered as bullets), or `code` (syntax-highlighted source).
- An `interlude` record has a one-word `content` label and positive numeric `minutes`; the renderer displays the label in large type and the duration in parentheses. `speaker_notes` is optional.
- In `content`, `<pause>` separates reveal segments within the existing body placeholder; the initial segment appears automatically, the first non-empty paragraph after each marker starts on click, and subsequent paragraphs trigger with it. Reveal pictures after the text and the message last, without animating the text-frame background or adding text shapes.
- Use `demande` rather than `ordre`, and `analyse` rather than `examen`, for learner-facing medical-laboratory content. Preserve technical identifiers and API routes where they are part of an interface contract.
- Shared diagram prompt context belongs in the model's `diagram_prompt_defaults` (`audience` and `rendering_instructions`). Each content slide's optional `diagram` object has `asset`, `alt`, `state`, and a slide-specific `prompt` fragment.
- Valid diagram states are `reviewed`, `to_update`, and `to_review`. Diagrams currently start as `to_review`.
- Preserve diagrams marked `reviewed`; do not change their assets or slide-specific prompts during terminology updates unless explicitly requested.
- Build the complete regeneration prompt with `compose_diagram_prompt(PRESENTATION_MODEL, slide_model)`. Keep each diagram's `prompt` focused on its meaning, context, and labels; do not duplicate shared audience or rendering instructions there.
- Keep prompts focused on meaning and relationships; avoid fixed coordinates or pixel-level layout so regenerated diagrams can be rearranged.
- `to_update` is a regeneration queue, not an instruction to regenerate automatically. Only regenerate queued diagrams when the user explicitly requests it. Follow `.github/skills/diagram-regeneration/SKILL.md`.
- The renderer turns supported SVG elements into editable PowerPoint shapes. Use direct child elements `rect`, `circle`, `line`, and `text`; avoid groups, paths, raster images, and external resources.
- Keep diagrams legible in the right-hand content area, preserve their accessible `alt` text, and avoid changing unrelated slides, notes, or animations.

## Validation

- Run `_validate_model(PRESENTATION_MODEL)` after model changes.
- Run `python render_library.py` when slide content or an SVG asset changes. Changes only to a diagram's state or prompt do not require regenerating the deck.
- Inspect the resulting PowerPoint structure when rendering changes, including slide order, section numbering, notes, diagram placement, and message animations.
