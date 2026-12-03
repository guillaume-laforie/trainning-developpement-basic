"""Reusable PowerPoint renderer for the Ascentry presentation model."""

import argparse
from pathlib import Path

from pptx import Presentation


ROOT = Path(__file__).resolve().parent
DEFAULT_TEMPLATE = ROOT / "Ascentry_template.pptx"
DEFAULT_OUTPUT = ROOT / "PO_Comprendre_le_developpement_Lab_Middleware_Ascentry.pptx"


def _layout_by_name(presentation, name):
    for layout in presentation.slide_layouts:
        if layout.name.lower() == name.lower():
            return layout
    raise ValueError(f"Template layout not found: {name}")


def _set_placeholder(slide, index, text):
    slide.placeholders[index].text = str(text)
    return slide.placeholders[index]


def _set_notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text.strip()


def _validate_model(model):
    required = {"title", "subtitle", "cover_lines", "toc", "slides", "section_dividers"}
    missing = required.difference(model)
    if missing:
        raise ValueError(f"Presentation model is missing fields: {', '.join(sorted(missing))}")
    if len(model["toc"]) > 6:
        raise ValueError("The Ascentry table-of-contents layout supports up to six entries.")
    numbers = [slide["number"] for slide in model["slides"]]
    if numbers != list(range(1, len(numbers) + 1)):
        raise ValueError("Slide numbers must be sequential and start at 1.")
    for slide in model["slides"]:
        for field in ("title", "message", "points", "speaker_notes", "minutes"):
            if field not in slide:
                raise ValueError(f"Slide {slide['number']} is missing field: {field}")
        if any("label" not in point or "detail" not in point for point in slide["points"]):
            raise ValueError(f"Slide {slide['number']} contains a malformed content point.")


def _content_bullets(slide_model):
    bullets = [f"À retenir : {slide_model['message']}"]
    for point in slide_model["points"]:
        label = str(point["label"]).strip()
        detail = str(point["detail"]).strip()
        if label and detail:
            bullets.append(f"{label} : {detail}")
        elif label:
            bullets.append(label)
        elif detail:
            bullets.append(detail)
    return bullets


def _add_content_slide(presentation, layouts, slide_model):
    bullets = _content_bullets(slide_model)
    layout_name = "content2" if len(bullets) <= 4 else "content1"
    slide = presentation.slides.add_slide(layouts[layout_name])
    _set_placeholder(slide, 10, slide_model["title"])
    body = _set_placeholder(slide, 12, "\n".join(bullets))
    for paragraph in body.text_frame.paragraphs:
        paragraph.level = 0

    duration = slide_model["minutes"]
    minute_label = "minute" if duration == 1 else "minutes"
    _set_notes(
        slide,
        f"{slide_model['speaker_notes'].strip()}\n\n"
        f"Temps suggéré : {duration} {minute_label}.",
    )


def render_presentation(model, template_path=DEFAULT_TEMPLATE, output_path=DEFAULT_OUTPUT):
    """Render a presentation model with the title, toc, part-title and content layouts."""
    _validate_model(model)
    template_path = Path(template_path)
    output_path = Path(output_path)
    if not template_path.is_file():
        raise FileNotFoundError(f"PowerPoint template not found: {template_path}")

    presentation = Presentation(str(template_path))
    if len(presentation.slides) != 1 or presentation.slides[0].slide_layout.name.lower() != "title":
        raise ValueError("The Ascentry template must contain one initial slide using the title layout.")

    layouts = {
        name: _layout_by_name(presentation, name)
        for name in ("title", "toc", "part title", "content1", "content2")
    }

    cover = presentation.slides[0]
    _set_placeholder(cover, 10, model["title"])
    _set_placeholder(cover, 11, model["subtitle"])
    _set_placeholder(cover, 12, model.get("date", ""))
    _set_placeholder(cover, 13, "\n".join(model["cover_lines"]))
    _set_notes(cover, model["slides"][0]["speaker_notes"])

    toc = presentation.slides.add_slide(layouts["toc"])
    for index, title in enumerate(model["toc"]):
        _set_placeholder(toc, 10 + index, f"{index + 1:02}")
        _set_placeholder(toc, 16 + index, title)
    _set_notes(toc, model.get("toc_speaker_notes", "Table des matières de la formation."))

    section_dividers = model["section_dividers"]
    for slide_model in model["slides"][1:]:
        slide_number = slide_model["number"]
        section = section_dividers.get(slide_number)
        if section:
            divider = presentation.slides.add_slide(layouts["part title"])
            _set_placeholder(divider, 10, section["title"])
            _set_placeholder(divider, 11, section["number"])
            _set_notes(divider, f"Transition vers la partie : {section['title']}.")
        _add_content_slide(presentation, layouts, slide_model)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    presentation.save(str(output_path))
    return output_path


def main():
    from presentation_model import PRESENTATION_MODEL

    parser = argparse.ArgumentParser(description="Render the Product Owner training presentation.")
    parser.add_argument("--template", type=Path, default=DEFAULT_TEMPLATE)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    print(render_presentation(PRESENTATION_MODEL, args.template, args.output))


if __name__ == "__main__":
    main()
