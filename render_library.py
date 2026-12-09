"""Reusable PowerPoint renderer for the Ascentry presentation model."""

import argparse
import math
import re
import textwrap
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta
from decimal import Decimal
from pathlib import Path

from pygments import lex
from pygments.lexers import get_lexer_by_name
from pygments.token import Comment, Error, Keyword, Name, Number, Operator, String
from pygments.util import ClassNotFound
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.oxml.xmlchemy import OxmlElement
from pptx.util import Cm, Pt


ROOT = Path(__file__).resolve().parent
DEFAULT_TEMPLATE = ROOT / "Ascentry_template.pptx"
DEFAULT_OUTPUT = ROOT / "PO_Comprendre_le_developpement_Lab_Middleware_Ascentry.pptx"
DIAGRAM_STATES = frozenset({"reviewed", "to_update", "to_review"})


def _cm(value):
    return Cm(Decimal(str(value)))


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
    required = {"title", "subtitle", "diagram_prompt_defaults", "slides"}
    missing = required.difference(model)
    if missing:
        raise ValueError(f"Presentation model is missing fields: {', '.join(sorted(missing))}")

    prompt_defaults = model["diagram_prompt_defaults"]
    if not isinstance(prompt_defaults, dict):
        raise ValueError("Diagram prompt defaults must be an object.")
    for field in ("audience", "rendering_instructions"):
        if not isinstance(prompt_defaults.get(field), str) or not prompt_defaults[field].strip():
            raise ValueError(f"Diagram prompt defaults need a non-empty {field}.")

    content_number = 0
    section_count = 0
    for slide in model["slides"]:
        slide_type = slide.get("type", "content")
        if slide_type == "section_divider":
            if not slide.get("title"):
                raise ValueError("Section divider slides need a title.")
            section_count += 1
            continue
        if slide_type == "interlude":
            content_number += 1
            content = slide.get("content")
            if not isinstance(content, str) or len(content.strip().split()) != 1:
                raise ValueError(
                    f"Interlude slide {content_number} content must be exactly one word."
                )
            minutes = slide.get("minutes")
            if (
                isinstance(minutes, bool)
                or not isinstance(minutes, (int, float))
                or not math.isfinite(minutes)
                or minutes <= 0
            ):
                raise ValueError(
                    f"Interlude slide {content_number} minutes must be a positive number."
                )
            if "speaker_notes" in slide and not isinstance(
                slide["speaker_notes"], str
            ):
                raise ValueError(
                    f"Interlude slide {content_number} speaker_notes must be a string."
                )
            continue
        if slide_type not in {"cover", "content"}:
            raise ValueError(f"Unknown slide type: {slide_type}")
        content_number += 1
        for field in ("title", "speaker_notes", "minutes"):
            if field not in slide:
                raise ValueError(f"Slide {content_number} is missing field: {field}")
        content_modes = [
            field for field in ("points", "content", "code") if field in slide
        ]
        if len(content_modes) > 1:
            raise ValueError(
                f"Slide {content_number} must choose one content mode: "
                f"points, content, or code."
            )
        if "content" in slide and not isinstance(slide["content"], str):
            raise ValueError(f"Slide {content_number} content must be a string.")
        points = slide.get("points", [])
        if not isinstance(points, list):
            raise ValueError(f"Slide {content_number} points must be a list.")
        for point in points:
            if isinstance(point, str):
                continue
            if not isinstance(point, dict) or "detail" not in point:
                raise ValueError(
                    f"Slide {content_number} contains a malformed content point."
                )
        code = slide.get("code")
        if code is not None:
            if not isinstance(code, dict):
                raise ValueError(f"Slide {content_number} code must be an object.")
            if "points" in slide or "content" in slide:
                raise ValueError(
                    f"Slide {content_number} cannot combine code with points or content."
                )
            if slide.get("diagram") or slide.get("pictures"):
                raise ValueError(
                    f"Slide {content_number} cannot combine code with diagrams or pictures."
                )
            language = code.get("language")
            source = code.get("content")
            if not isinstance(language, str) or not language.strip():
                raise ValueError(f"Slide {content_number} code needs a language.")
            if not isinstance(source, str) or not source.strip():
                raise ValueError(f"Slide {content_number} code needs non-empty content.")
            try:
                get_lexer_by_name(language)
            except ClassNotFound as exc:
                raise ValueError(
                    f"Slide {content_number} uses an unsupported code language: {language}"
                ) from exc
        pictures = slide.get("pictures", [])
        if not isinstance(pictures, list) or any(
            not isinstance(picture, str) or not picture.strip()
            for picture in pictures
        ):
            raise ValueError(f"Slide {content_number} pictures must be a list of paths.")
        for picture in pictures:
            picture_path = (ROOT / picture).resolve()
            try:
                picture_path.relative_to(ROOT)
            except ValueError as exc:
                raise ValueError(
                    f"Slide {content_number} pictures must be inside the repository."
                ) from exc
            if not picture_path.is_file():
                raise FileNotFoundError(
                    f"Slide {content_number} picture not found: {picture_path}"
                )
        diagram = slide.get("diagram")
        if diagram is None:
            continue
        if not isinstance(diagram, dict):
            raise ValueError(f"Slide {content_number} diagram reference must be an object.")
        if not diagram.get("asset") or not diagram.get("alt"):
            raise ValueError(f"Slide {content_number} has an incomplete diagram reference.")
        state = diagram.get("state")
        if not isinstance(state, str) or state not in DIAGRAM_STATES:
            raise ValueError(f"Slide {content_number} has an invalid diagram state.")
        if not isinstance(diagram.get("prompt"), str) or not diagram["prompt"].strip():
            raise ValueError(f"Slide {content_number} has no diagram regeneration prompt.")
        asset_path = (ROOT / diagram["asset"]).resolve()
        try:
            asset_path.relative_to(ROOT)
        except ValueError as exc:
            raise ValueError(f"Slide {content_number} diagram must be inside the repository.") from exc
        if not asset_path.is_file():
            raise FileNotFoundError(f"Slide {content_number} diagram not found: {asset_path}")

    if not model["slides"] or model["slides"][0].get("type") != "cover":
        raise ValueError("The first slide must be the cover.")
    if any(slide.get("type") == "cover" for slide in model["slides"][1:]):
        raise ValueError("Only the first content slide may use the cover type.")
    if not section_count or section_count > 9:
        raise ValueError("The Ascentry table-of-contents layout supports one to nine sections.")


def compose_diagram_prompt(model, slide_model):
    diagram = slide_model.get("diagram")
    if (
        not isinstance(diagram, dict)
        or not isinstance(diagram.get("prompt"), str)
        or not diagram["prompt"].strip()
    ):
        raise ValueError("The slide needs a diagram with a prompt.")
    defaults = model["diagram_prompt_defaults"]
    return "\n\n".join(
        (
            f"Destinataire : {defaults['audience'].strip()}",
            defaults["rendering_instructions"].strip(),
            diagram["prompt"].strip(),
        )
    )


def _numbered_sections(model):
    sections = []
    current_section = None
    for slide in model["slides"]:
        if slide.get("type") == "section_divider":
            if current_section is not None:
                sections.append(current_section)
            current_section = {"title": slide["title"], "minutes": 0}
        elif current_section is not None:
            current_section["minutes"] += slide.get("minutes", 0)
    if current_section is not None:
        sections.append(current_section)
    return [
        {**section, "section_number": f"{number:02d}"}
        for number, section in enumerate(sections, start=1)
    ]


def _set_shape_geometry(shape, left, top, width, height):
    shape.left = left
    shape.top = top
    shape.width = width
    shape.height = height


def _style_toc_entry(shape, text, font_size, number=False):
    shape.text = text
    text_frame = shape.text_frame
    text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    text_frame.margin_left = 0
    text_frame.margin_right = 0
    text_frame.margin_top = 0
    text_frame.margin_bottom = 0
    paragraph = text_frame.paragraphs[0]
    paragraph.alignment = PP_ALIGN.LEFT
    for run in paragraph.runs:
        run.font.name = "Parabolica Text Regular"
        run.font.size = font_size
        run.font.bold = number
        run.font.color.rgb = RGBColor(170, 230, 120) if number else RGBColor(255, 255, 255)


def _append_toc_duration(shape, minutes):
    duration = shape.text_frame.paragraphs[0].add_run()
    duration.text = f" ({minutes:g} min)"
    duration.font.name = "Parabolica Text Regular"
    duration.font.size = Pt(13)
    duration.font.color.rgb = RGBColor(210, 210, 210)


def _add_toc_slide(presentation, toc_layout, sections, notes):
    toc = presentation.slides.add_slide(toc_layout)
    if len(sections) <= 6:
        for index, section in enumerate(sections):
            _set_placeholder(toc, 10 + index, section["section_number"])
            title_shape = _set_placeholder(
                toc, 16 + index, section["title"]
            )
            _append_toc_duration(title_shape, section["minutes"])
    else:
        number_layout = next(
            shape for shape in toc_layout.shapes
            if shape.is_placeholder and shape.placeholder_format.idx == 10
        )
        title_layout = next(
            shape for shape in toc_layout.shapes
            if shape.is_placeholder and shape.placeholder_format.idx == 16
        )
        row_top = _cm(6.096)
        row_step = _cm(1.0668)
        row_height = _cm(0.9652)
        font_size = Pt(18)
        for index, section in enumerate(sections):
            top = row_top + index * row_step
            if index < 6:
                number_shape = toc.placeholders[10 + index]
                title_shape = toc.placeholders[16 + index]
                _set_shape_geometry(
                    number_shape, number_layout.left, top, number_layout.width, row_height
                )
                _set_shape_geometry(
                    title_shape, title_layout.left, top, title_layout.width, row_height
                )
            else:
                number_shape = toc.shapes.add_textbox(
                    number_layout.left, top, number_layout.width, row_height
                )
                title_shape = toc.shapes.add_textbox(
                    title_layout.left, top, title_layout.width, row_height
                )
                number_shape.name = f"TOC section number {index + 1:02}"
                title_shape.name = f"TOC section title {index + 1:02}"
            _style_toc_entry(number_shape, section["section_number"], font_size, number=True)
            _style_toc_entry(title_shape, section["title"], font_size)
            _append_toc_duration(title_shape, section["minutes"])
    _set_notes(toc, notes)
    return toc


def _content_bullets(slide_model):
    bullets = []
    for point in slide_model.get("points", []):
        if isinstance(point, str):
            bullets.append(point.strip())
            continue
        label = None
        if "label" in point:
            label = str(point["label"]).strip()
        detail = str(point["detail"]).strip()
        if label and detail:
            bullets.append(f"{label} : {detail}")
        elif label:
            bullets.append(label)
        elif detail:
            bullets.append(detail)
    return bullets


def _code_token_color(token_type):
    if token_type in Error:
        return RGBColor(255, 135, 135)
    if token_type in Comment:
        return RGBColor(145, 177, 154)
    if token_type in Keyword:
        return RGBColor(116, 190, 255)
    if token_type in String:
        return RGBColor(174, 230, 152)
    if token_type in Number:
        return RGBColor(255, 190, 120)
    if token_type in Name.Function:
        return RGBColor(255, 220, 130)
    if token_type in Name.Builtin:
        return RGBColor(190, 210, 255)
    if token_type in Operator:
        return RGBColor(220, 190, 255)
    return RGBColor(235, 239, 245)


def _plain_content_lines(content):
    lines = []
    content = content.replace("\r\n", "\n").replace("\r", "\n")
    for line in content.split("\n"):
        match = re.match(r"^\s*-\s?(.*)$", line)
        lines.append((match.group(1) if match else line, match is not None))
    return lines


def _set_content_paragraphs(text_frame, lines, has_visuals=False):
    text_frame.clear()
    text_frame.word_wrap = True
    for index, (text, is_bullet) in enumerate(lines):
        paragraph = (
            text_frame.paragraphs[0]
            if index == 0
            else text_frame.add_paragraph()
        )
        paragraph.text = text
        paragraph.level = 0
        paragraph.space_after = Pt(5 if has_visuals else 0)
        properties = paragraph._p.get_or_add_pPr()
        if not is_bullet:
            properties.append(OxmlElement("a:buNone"))
        for run in paragraph.runs:
            run.font.size = Pt(18)


def _add_content_pause_animation(
    slide,
    body,
    content,
    has_visuals=False,
    following_groups=(),
):
    """Keep content in one placeholder and reveal later paragraph ranges on click."""
    segments = [segment.strip("\n") for segment in content.split("<pause>")]
    paragraphs = []
    animation_groups = []
    for segment_index, segment in enumerate(segments):
        if not segment.strip():
            continue
        start = len(paragraphs)
        segment_lines = _plain_content_lines(segment)
        paragraphs.extend(segment_lines)
        targets = [
            (body, start + line_index, start + line_index)
            for line_index, (text, is_bullet) in enumerate(segment_lines)
            if text.strip() or is_bullet
        ]
        if targets:
            animation_groups.append(
                {
                    "targets": targets,
                    "mode": "text_auto" if segment_index == 0 else "text_click",
                }
            )

    _set_content_paragraphs(body.text_frame, paragraphs, has_visuals)
    _add_click_appear_steps(slide, animation_groups + list(following_groups))


def _add_code_block(body, code):
    source = textwrap.dedent(code["content"]).replace("\r\n", "\n").replace("\r", "\n")
    source = source.strip("\n")
    if not source.strip():
        raise ValueError("Code content must not be empty.")

    lexer = get_lexer_by_name(code["language"], stripnl=False, ensurenl=False)
    text_frame = body.text_frame
    text_frame.clear()
    text_frame.vertical_anchor = MSO_ANCHOR.TOP
    text_frame.word_wrap = False
    text_frame.margin_left = 0
    text_frame.margin_right = 0
    text_frame.margin_top = 0
    text_frame.margin_bottom = 0

    paragraphs = [text_frame.paragraphs[0]]
    for _ in source.splitlines()[1:]:
        paragraphs.append(text_frame.add_paragraph())
    for paragraph in paragraphs:
        paragraph.level = 0
        paragraph.space_before = Pt(0)
        paragraph.space_after = Pt(0)
        paragraph.line_spacing = Pt(16)
        properties = paragraph._p.get_or_add_pPr()
        properties.append(OxmlElement("a:buNone"))

    line_index = 0
    for token_type, token_value in lex(source, lexer):
        for piece in token_value.splitlines(keepends=True):
            has_line_break = piece.endswith("\n")
            value = piece[:-1] if has_line_break else piece
            if value:
                run = paragraphs[line_index].add_run()
                run.text = value
                run.font.name = "Consolas"
                run.font.size = Pt(14)
                run.font.color.rgb = _code_token_color(token_type)
                run.font.bold = token_type in Keyword or token_type in Name.Function
            if has_line_break:
                line_index += 1


def _svg_color(value, default):
    if not value or value == "none":
        return None
    color = value.strip()
    if re.fullmatch(r"#[0-9a-fA-F]{3}", color):
        color = "#" + "".join(character * 2 for character in color[1:])
    if not re.fullmatch(r"#[0-9a-fA-F]{6}", color):
        return default
    return RGBColor.from_string(color[1:].upper())


def _svg_length(value, default=0):
    if value is None:
        return default
    match = re.fullmatch(
        r"\s*([+-]?(?:\d+(?:\.\d*)?|\.\d+))\s*(px|pt|pc|mm|cm|in|em|ex|%)?\s*",
        str(value),
        re.IGNORECASE,
    )
    if not match:
        return default
    number = float(match.group(1))
    unit = (match.group(2) or "px").lower()
    scale = {
        "px": 1,
        "pt": 96 / 72,
        "pc": 16,
        "mm": 96 / 25.4,
        "cm": 96 / 2.54,
        "in": 96,
        "em": 16,
        "ex": 8,
    }.get(unit)
    return number * scale if scale is not None else number


def _add_svg_diagram(slide, diagram, slide_number):
    asset_path = ROOT / diagram["asset"]
    svg_root = ET.parse(asset_path).getroot()
    view_box = [float(value) for value in svg_root.attrib["viewBox"].split()]
    origin_x, origin_y, view_width, view_height = view_box
    target_x, target_y = _cm(17.43), _cm(4.318)
    target_width = _cm(15.875)
    scale_x = target_width / view_width
    scale_y = scale_x
    xfrm = lambda value: int(value * scale_x)
    yfrm = lambda value: int(value * scale_y)
    drawing_ns = "{http://www.w3.org/2000/svg}"
    supported = {"rect", "circle", "line", "text"}
    shapes = []

    for index, element in enumerate(svg_root):
        tag = element.tag.rsplit("}", 1)[-1]
        if tag in {"defs", "title", "desc"} or element.tag == (
            "{http://sodipodi.sourceforge.net/DTD/sodipodi-0.dtd}namedview"
        ):
            continue
        if tag not in supported:
            raise ValueError(f"Unsupported SVG element <{tag}> in {asset_path}.")

        shape = None
        if tag == "rect":
            x = _svg_length(element.get("x", 0)) - origin_x
            y = _svg_length(element.get("y", 0)) - origin_y
            width = _svg_length(element.get("width", 0))
            height = _svg_length(element.get("height", 0))
            radius = _svg_length(element.get("rx", 0))
            shape = slide.shapes.add_shape(
                MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE,
                target_x + xfrm(x),
                target_y + yfrm(y),
                xfrm(width),
                yfrm(height),
            )
            fill = _svg_color(element.get("fill", "#000000"), RGBColor(0, 0, 0))
            if fill is None:
                shape.fill.background()
            else:
                shape.fill.solid()
                shape.fill.fore_color.rgb = fill
            stroke = _svg_color(element.get("stroke"), RGBColor(0, 0, 0))
            if stroke is None:
                shape.line.fill.background()
            else:
                shape.line.color.rgb = stroke
                shape.line.width = Pt(
                    _svg_length(element.get("stroke-width", 1)) * scale_x * 72 / 914400
                )
        elif tag == "circle":
            center_x = _svg_length(element.get("cx", 0)) - origin_x
            center_y = _svg_length(element.get("cy", 0)) - origin_y
            radius = _svg_length(element.get("r", 0))
            shape = slide.shapes.add_shape(
                MSO_SHAPE.OVAL,
                target_x + xfrm(center_x - radius),
                target_y + yfrm(center_y - radius),
                xfrm(radius * 2),
                yfrm(radius * 2),
            )
            fill = _svg_color(element.get("fill", "#000000"), RGBColor(0, 0, 0))
            if fill is None:
                shape.fill.background()
            else:
                shape.fill.solid()
                shape.fill.fore_color.rgb = fill
            stroke = _svg_color(element.get("stroke"), RGBColor(0, 0, 0))
            if stroke is None:
                shape.line.fill.background()
            else:
                shape.line.color.rgb = stroke
                shape.line.width = Pt(_svg_length(element.get("stroke-width", 1)) * scale_x * 72 / 914400)
        elif tag == "line":
            x1 = _svg_length(element.get("x1", 0)) - origin_x
            y1 = _svg_length(element.get("y1", 0)) - origin_y
            x2 = _svg_length(element.get("x2", 0)) - origin_x
            y2 = _svg_length(element.get("y2", 0)) - origin_y
            shape = slide.shapes.add_connector(
                MSO_CONNECTOR.STRAIGHT,
                target_x + xfrm(x1),
                target_y + yfrm(y1),
                target_x + xfrm(x2),
                target_y + yfrm(y2),
            )
            stroke = _svg_color(element.get("stroke", "#000000"), RGBColor(0, 0, 0))
            if stroke is not None:
                shape.line.color.rgb = stroke
            shape.line.width = Pt(_svg_length(element.get("stroke-width", 1)) * scale_x * 72 / 914400)
            if element.get("marker-end"):
                line_xml = shape._element.spPr.find(qn("a:ln"))
                arrow = OxmlElement("a:tailEnd")
                arrow.set("type", "triangle")
                line_xml.append(arrow)
        else:
            text = "".join(element.itertext())
            if not text:
                continue
            font_size = _svg_length(element.get("font-size", 16))
            anchor = element.get("text-anchor", "start")
            text_width = min(
                view_width,
                max(40, len(text) * font_size * 0.62),
            )
            x = _svg_length(element.get("x", 0)) - origin_x
            y = _svg_length(element.get("y", 0)) - origin_y
            if anchor == "middle":
                x -= text_width / 2
            elif anchor == "end":
                x -= text_width
            top = y - font_size * 0.85
            shape = slide.shapes.add_textbox(
                target_x + xfrm(x),
                target_y + yfrm(top),
                xfrm(text_width),
                yfrm(font_size * 1.5),
            )
            text_frame = shape.text_frame
            text_frame.clear()
            text_frame.word_wrap = False
            text_frame.margin_left = 0
            text_frame.margin_right = 0
            text_frame.margin_top = 0
            text_frame.margin_bottom = 0
            paragraph = text_frame.paragraphs[0]
            paragraph.alignment = {
                "start": PP_ALIGN.LEFT,
                "middle": PP_ALIGN.CENTER,
                "end": PP_ALIGN.RIGHT,
            }[anchor]
            run = paragraph.add_run()
            run.text = text
            run.font.name = element.get("font-family", "Arial")
            run.font.size = Pt(
                font_size * (target_width / 914400) * 72 / view_width
            )
            run.font.bold = element.get("font-weight") in {"bold", "700", "800", "900"}
            run.font.color.rgb = _svg_color(element.get("fill", "#000000"), RGBColor(0, 0, 0))

        shape.name = f"Schéma {slide_number} · {tag} {index + 1}"
        if index == 0:
            shape._element.nvSpPr.cNvPr.set("descr", diagram["alt"])
        shapes.append(shape)
    return shapes


def _add_picture(slide, asset, slide_number, picture_number):
    target_x, target_y = _cm(17.43), _cm(4.318)
    target_width = _cm(15.875)
    target_height = int(target_width * 420 / 640)

    background = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, target_x, target_y, target_width, target_height
    )
    background.fill.solid()
    background.fill.fore_color.rgb = RGBColor(255, 255, 255)
    background.line.fill.background()
    background.name = f"Diaporama {slide_number} · fond {picture_number}"

    picture = slide.shapes.add_picture(
        str(ROOT / asset), target_x, target_y, width=target_width
    )
    aspect_ratio = picture.width / picture.height
    if picture.height > target_height:
        picture.height = target_height
        picture.width = int(target_height * aspect_ratio)
    picture.left = target_x + int((target_width - picture.width) / 2)
    picture.top = target_y + int((target_height - picture.height) / 2)
    picture.name = f"Diaporama {slide_number} · image {picture_number}"
    return [background, picture]


def _add_click_appear(slide, shape):
    _add_click_appear_steps(slide, [[shape]])


def _append_visibility_set(parent, shape, animation_id, paragraph_range=None):
    set_visibility = OxmlElement("p:set")
    parent.append(set_visibility)
    set_behavior = OxmlElement("p:cBhvr")
    set_visibility.append(set_behavior)
    set_timing = OxmlElement("p:cTn")
    set_timing.set("id", str(animation_id))
    animation_id += 1
    set_timing.set("dur", "1")
    set_timing.set("fill", "hold")
    set_conditions = OxmlElement("p:stCondLst")
    set_timing.append(set_conditions)
    set_condition = OxmlElement("p:cond")
    set_condition.set("delay", "0")
    set_conditions.append(set_condition)
    set_behavior.append(set_timing)
    set_target = OxmlElement("p:tgtEl")
    set_behavior.append(set_target)
    set_shape = OxmlElement("p:spTgt")
    set_shape.set("spid", str(shape.shape_id))
    if paragraph_range is not None:
        text_element = OxmlElement("p:txEl")
        paragraph_range_element = OxmlElement("p:pRg")
        paragraph_range_element.set("st", str(paragraph_range[0]))
        paragraph_range_element.set("end", str(paragraph_range[1]))
        text_element.append(paragraph_range_element)
        set_shape.append(text_element)
    set_target.append(set_shape)
    set_attributes = OxmlElement("p:attrNameLst")
    set_behavior.append(set_attributes)
    visibility_attribute = OxmlElement("p:attrName")
    visibility_attribute.text = "style.visibility"
    set_attributes.append(visibility_attribute)
    visible_value = OxmlElement("p:to")
    set_visibility.append(visible_value)
    visible_string = OxmlElement("p:strVal")
    visible_string.set("val", "visible")
    visible_value.append(visible_string)
    return animation_id


def _append_text_paragraph_effect(parent, target, node_type, animation_id):
    shape, paragraph_start, paragraph_end = target
    effect = OxmlElement("p:par")
    parent.append(effect)
    preset_timing = OxmlElement("p:cTn")
    preset_timing.set("id", str(animation_id))
    animation_id += 1
    preset_timing.set("presetID", "1")
    preset_timing.set("presetClass", "entr")
    preset_timing.set("presetSubtype", "0")
    preset_timing.set("fill", "hold")
    preset_timing.set("grpId", "0")
    preset_timing.set("nodeType", node_type)
    effect.append(preset_timing)
    preset_conditions = OxmlElement("p:stCondLst")
    preset_timing.append(preset_conditions)
    preset_condition = OxmlElement("p:cond")
    preset_condition.set("delay", "0")
    preset_conditions.append(preset_condition)
    preset_children = OxmlElement("p:childTnLst")
    preset_timing.append(preset_children)
    animation_id = _append_visibility_set(
        preset_children,
        shape,
        animation_id,
        (paragraph_start, paragraph_end),
    )
    return animation_id


def _add_click_appear_steps(slide, shape_groups):
    """Reveal each group together, advancing to the next group on each click."""
    shape_groups = [
        group
        if isinstance(group, dict)
        else {"targets": group, "mode": "click"}
        for group in shape_groups
        if group
    ]
    if not shape_groups:
        return

    timing = OxmlElement("p:timing")
    time_node_list = OxmlElement("p:tnLst")
    timing.append(time_node_list)

    root = OxmlElement("p:par")
    time_node_list.append(root)
    root_node = OxmlElement("p:cTn")
    root_node.set("id", "1")
    root_node.set("dur", "indefinite")
    root_node.set("restart", "never")
    root_node.set("nodeType", "tmRoot")
    root.append(root_node)
    root_children = OxmlElement("p:childTnLst")
    root_node.append(root_children)

    sequence = OxmlElement("p:seq")
    sequence.set("concurrent", "1")
    sequence.set("nextAc", "seek")
    root_children.append(sequence)

    main_sequence = OxmlElement("p:cTn")
    main_sequence.set("id", "2")
    main_sequence.set("dur", "indefinite")
    main_sequence.set("nodeType", "mainSeq")
    sequence.append(main_sequence)
    main_children = OxmlElement("p:childTnLst")
    main_sequence.append(main_children)

    animation_id = 3
    text_shape_ids = set()
    animated_shapes = []
    for group in shape_groups:
        targets = group["targets"]
        mode = group["mode"]
        effect_group = OxmlElement("p:par")
        main_children.append(effect_group)
        effect_timing = OxmlElement("p:cTn")
        effect_timing.set("id", str(animation_id))
        animation_id += 1
        effect_timing.set("fill", "hold")
        effect_group.append(effect_timing)
        start_conditions = OxmlElement("p:stCondLst")
        effect_timing.append(start_conditions)
        start_condition = OxmlElement("p:cond")
        start_condition.set("delay", "indefinite")
        start_conditions.append(start_condition)
        if mode == "text_auto":
            begin_condition = OxmlElement("p:cond")
            begin_condition.set("evt", "onBegin")
            begin_condition.set("delay", "0")
            begin_timing = OxmlElement("p:tn")
            begin_timing.set("val", "2")
            begin_condition.append(begin_timing)
            start_conditions.append(begin_condition)
        effect_children = OxmlElement("p:childTnLst")
        effect_timing.append(effect_children)

        if mode in {"text_auto", "text_click"}:
            if mode == "text_auto":
                text_group = OxmlElement("p:par")
                effect_children.append(text_group)
                text_timing = OxmlElement("p:cTn")
                text_timing.set("id", str(animation_id))
                animation_id += 1
                text_timing.set("fill", "hold")
                text_group.append(text_timing)
                text_conditions = OxmlElement("p:stCondLst")
                text_timing.append(text_conditions)
                text_condition = OxmlElement("p:cond")
                text_condition.set("delay", "0")
                text_conditions.append(text_condition)
                text_children = OxmlElement("p:childTnLst")
                text_timing.append(text_children)
            else:
                click_group = OxmlElement("p:par")
                effect_children.append(click_group)
                click_timing = OxmlElement("p:cTn")
                click_timing.set("id", str(animation_id))
                animation_id += 1
                click_timing.set("fill", "hold")
                click_group.append(click_timing)
                click_conditions = OxmlElement("p:stCondLst")
                click_timing.append(click_conditions)
                click_condition = OxmlElement("p:cond")
                click_condition.set("delay", "0")
                click_conditions.append(click_condition)
                text_children = OxmlElement("p:childTnLst")
                click_timing.append(text_children)

            for target_index, target in enumerate(targets):
                node_type = (
                    "clickEffect"
                    if mode == "text_click" and target_index == 0
                    else "withEffect"
                )
                animation_id = _append_text_paragraph_effect(
                    text_children,
                    target,
                    node_type,
                    animation_id,
                )
                text_shape_ids.add(target[0].shape_id)
        else:
            click_group = OxmlElement("p:par")
            effect_children.append(click_group)
            click_timing = OxmlElement("p:cTn")
            click_timing.set("id", str(animation_id))
            animation_id += 1
            click_timing.set("fill", "hold")
            click_group.append(click_timing)
            click_conditions = OxmlElement("p:stCondLst")
            click_timing.append(click_conditions)
            click_condition = OxmlElement("p:cond")
            click_condition.set("delay", "0")
            click_conditions.append(click_condition)
            click_children = OxmlElement("p:childTnLst")
            click_timing.append(click_children)

            click_effect = OxmlElement("p:par")
            click_children.append(click_effect)
            preset_timing = OxmlElement("p:cTn")
            preset_timing.set("id", str(animation_id))
            animation_id += 1
            preset_timing.set("presetID", "1")
            preset_timing.set("presetClass", "entr")
            preset_timing.set("presetSubtype", "0")
            preset_timing.set("fill", "hold")
            preset_timing.set("grpId", "0")
            preset_timing.set("nodeType", "clickEffect")
            click_effect.append(preset_timing)
            preset_conditions = OxmlElement("p:stCondLst")
            preset_timing.append(preset_conditions)
            preset_condition = OxmlElement("p:cond")
            preset_condition.set("delay", "0")
            preset_conditions.append(preset_condition)
            preset_children = OxmlElement("p:childTnLst")
            preset_timing.append(preset_children)

            for shape in targets:
                animation_id = _append_visibility_set(
                    preset_children,
                    shape,
                    animation_id,
                )
                animated_shapes.append(shape)

    previous_conditions = OxmlElement("p:prevCondLst")
    sequence.append(previous_conditions)
    previous_condition = OxmlElement("p:cond")
    previous_condition.set("evt", "onPrev")
    previous_condition.set("delay", "0")
    previous_conditions.append(previous_condition)
    previous_target = OxmlElement("p:tgtEl")
    previous_condition.append(previous_target)
    previous_slide = OxmlElement("p:sldTgt")
    previous_target.append(previous_slide)

    next_conditions = OxmlElement("p:nextCondLst")
    sequence.append(next_conditions)
    next_condition = OxmlElement("p:cond")
    next_condition.set("evt", "onNext")
    next_condition.set("delay", "0")
    next_conditions.append(next_condition)
    next_target = OxmlElement("p:tgtEl")
    next_condition.append(next_target)
    next_slide = OxmlElement("p:sldTgt")
    next_target.append(next_slide)

    pause = OxmlElement("p:par")
    root_children.append(pause)
    pause_timing = OxmlElement("p:cTn")
    pause_timing.set("id", str(animation_id))
    pause_timing.set("dur", "indefinite")
    pause_timing.set("fill", "hold")
    pause.append(pause_timing)
    pause_conditions = OxmlElement("p:stCondLst")
    pause_timing.append(pause_conditions)
    pause_condition = OxmlElement("p:cond")
    pause_condition.set("delay", "indefinite")
    pause_conditions.append(pause_condition)

    build_list = OxmlElement("p:bldLst")
    for shape_id in sorted(text_shape_ids):
        build_paragraph = OxmlElement("p:bldP")
        build_paragraph.set("spid", str(shape_id))
        build_paragraph.set("grpId", "0")
        build_paragraph.set("uiExpand", "1")
        build_paragraph.set("build", "p")
        build_list.append(build_paragraph)
    for shape in animated_shapes:
        build_paragraph = OxmlElement("p:bldP")
        build_paragraph.set("spid", str(shape.shape_id))
        build_paragraph.set("grpId", "0")
        build_paragraph.set("animBg", "1")
        build_list.append(build_paragraph)
    timing.append(build_list)

    slide_xml = slide._element
    extension_list = slide_xml.find(qn("p:extLst"))
    if extension_list is None:
        slide_xml.append(timing)
    else:
        slide_xml.insert(slide_xml.index(extension_list), timing)


def _add_takeaway(slide, message):
    message = " ".join(str(message or "").split())
    if not message:
        return

    box = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        _cm(4.741333333418),
        _cm(15.748),
        _cm(24.384),
        _cm(1.5748),
    )
    box.name = "À retenir"
    box.fill.solid()
    box.fill.fore_color.rgb = RGBColor(9, 28, 89)
    box.line.color.rgb = RGBColor(9, 28, 89)

    text_frame = box.text_frame
    text_frame.clear()
    text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    text_frame.margin_left = _cm(0.3048)
    text_frame.margin_right = _cm(0.3048)
    text_frame.margin_top = _cm(0.0762)
    text_frame.margin_bottom = _cm(0.0762)
    paragraph = text_frame.paragraphs[0]
    paragraph.alignment = PP_ALIGN.CENTER

    heading = paragraph.add_run()
    heading.text = "À retenir : "
    heading.font.bold = True
    heading.font.color.rgb = RGBColor(255, 255, 255)
    heading.font.size = Pt(14)

    content = paragraph.add_run()
    content.text = message
    content.font.color.rgb = RGBColor(255, 255, 255)
    content.font.size = Pt(14)
    return box


def _add_interlude_slide(presentation, layout, slide_model):
    slide = presentation.slides.add_slide(layout)
    content = slide_model["content"].strip()
    minutes = slide_model["minutes"]
    content_placeholder = _set_placeholder(slide, 10, content)
    duration_placeholder = _set_placeholder(slide, 11, f"({minutes:g} min)")

    for placeholder, font_size in (
        (content_placeholder, 44),
        (duration_placeholder, 24),
    ):
        placeholder.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        for paragraph in placeholder.text_frame.paragraphs:
            paragraph.alignment = PP_ALIGN.CENTER
            for run in paragraph.runs:
                run.font.size = Pt(font_size)
                run.font.bold = placeholder is content_placeholder

    notes = slide_model.get("speaker_notes", "").strip()
    notes_parts = [notes] if notes else [f"Interlude : {content}."]
    notes_parts.append(f"Temps suggéré : {minutes:g} min.")
    _set_notes(slide, "\n\n".join(notes_parts))
    return slide


def _add_content_slide(presentation, layouts, slide_model, slide_number):
    bullets = _content_bullets(slide_model)
    body_text = slide_model.get("content", "\n".join(bullets))
    has_content_pauses = (
        "content" in slide_model and "<pause>" in slide_model["content"]
    )
    layout_body_text = body_text.replace("<pause>", "\n")
    content_lines = (
        _plain_content_lines(body_text)
        if "content" in slide_model and not has_content_pauses
        else None
    )
    if content_lines is not None:
        body_text = "\n".join(text for text, _ in content_lines)
    code = slide_model.get("code")
    diagram = slide_model.get("diagram")
    pictures = slide_model.get("pictures", [])
    has_diagram = diagram is not None
    has_visuals = has_diagram or bool(pictures)
    has_message = False
    if "message" in slide_model:
        has_message = bool(str(slide_model["message"] or "").strip())
    if code:
        layout_name = "content1"
    elif has_visuals or len(layout_body_text.splitlines()) + has_message <= 4:
        layout_name = "content2"
    else:
        layout_name = "content1"
    slide = presentation.slides.add_slide(layouts[layout_name])
    _set_placeholder(slide, 10, slide_model["title"])
    body = _set_placeholder(
        slide,
        12,
        "" if code or has_content_pauses else body_text,
    )
    if code:
        _add_code_block(body, code)
    elif not has_content_pauses:
        for paragraph_index, paragraph in enumerate(body.text_frame.paragraphs):
            paragraph.level = 0
            paragraph.space_after = Pt(5 if has_visuals else 0)
            if "content" in slide_model:
                properties = paragraph._p.get_or_add_pPr()
                if not content_lines[paragraph_index][1]:
                    properties.append(OxmlElement("a:buNone"))
                for run in paragraph.runs:
                    run.font.size = Pt(18)
            elif has_visuals:
                for run in paragraph.runs:
                    run.font.size = Pt(15)

    visual_steps = []
    if has_diagram:
        diagram_shapes = _add_svg_diagram(slide, diagram, slide_number)
        if pictures:
            visual_steps.append(diagram_shapes)
    for picture_number, picture in enumerate(pictures, start=1):
        visual_steps.append(_add_picture(slide, picture, slide_number, picture_number))

    if has_message:
        takeaway = _add_takeaway(slide, slide_model["message"])
        if takeaway:
            visual_steps.append([takeaway])
    if has_content_pauses:
        _add_content_pause_animation(
            slide,
            body,
            slide_model["content"],
            has_visuals,
            visual_steps,
        )
    elif visual_steps:
        _add_click_appear_steps(slide, visual_steps)

    duration = slide_model["minutes"]
    minute_label = "minute" if duration == 1 else "minutes"
    _set_notes(
        slide,
        f"{slide_model['speaker_notes'].strip()}\n\n"
        f"Temps suggéré : {duration} {minute_label}.",
    )


def render_presentation(
    model,
    template_path=DEFAULT_TEMPLATE,
    output_path=DEFAULT_OUTPUT,
    *,
    date=None,
    start_time=None,
):
    """Render a presentation model with the title, toc, part-title and content layouts."""
    _validate_model(model)
    template_path = Path(template_path)
    output_path = Path(output_path)
    render_datetime = datetime.now()
    date = date if date is not None else render_datetime.strftime("%d/%m/%Y")
    start_time = (
        start_time if start_time is not None else render_datetime.strftime("%H:%M")
    )
    if not isinstance(date, str) or not re.fullmatch(r"\d{2}/\d{2}/\d{4}", date):
        raise ValueError("Render date must use DD/MM/YYYY format.")
    try:
        datetime.strptime(date, "%d/%m/%Y")
    except ValueError as exc:
        raise ValueError("Render date must be a valid calendar date in DD/MM/YYYY format.") from exc
    if not isinstance(start_time, str) or not re.fullmatch(
        r"(?:[01]\d|2[0-3]):[0-5]\d", start_time
    ):
        raise ValueError("Render start_time must use HH:MM (24-hour) format.")
    if not template_path.is_file():
        raise FileNotFoundError(f"PowerPoint template not found: {template_path}")

    presentation = Presentation(str(template_path))
    if len(presentation.slides) != 1 or presentation.slides[0].slide_layout.name.lower() != "title":
        raise ValueError("The Ascentry template must contain one initial slide using the title layout.")

    layouts = {
        name: _layout_by_name(presentation, name)
        for name in ("title", "toc", "part title", "content1", "content2")
    }
    sections = _numbered_sections(model)

    cover = presentation.slides[0]
    cover_model = model["slides"][0]
    _set_placeholder(cover, 10, model["title"])
    _set_placeholder(cover, 12, date)
    _set_placeholder(cover, 13, model["subtitle"])
    cover_notes = cover_model["speaker_notes"].strip()
    cover_notes += f"\n\nTemps suggéré : {cover_model['minutes']:g} min."
    _set_notes(cover, cover_notes)

    presentation_start = datetime.strptime(start_time, "%H:%M")
    elapsed_minutes = cover_model["minutes"]
    _add_toc_slide(
        presentation,
        layouts["toc"],
        sections,
        "Table des matières de la formation."
    )

    section_index = 0
    content_number = 1
    for slide_model in model["slides"][1:]:
        if slide_model.get("type", "content") == "section_divider":
            section_index += 1
            divider = presentation.slides.add_slide(layouts["part title"])
            _set_placeholder(divider, 10, slide_model["title"])
            _set_placeholder(divider, 11, f"{section_index:02d}")
            section_start = presentation_start + timedelta(minutes=elapsed_minutes)
            _set_notes(
                divider,
                f"Heure prévue : {section_start:%H h %M}.\n"
                f"Transition vers la partie : {slide_model['title']}.",
            )
        elif slide_model.get("type") == "interlude":
            content_number += 1
            _add_interlude_slide(presentation, layouts["part title"], slide_model)
        else:
            content_number += 1
            _add_content_slide(presentation, layouts, slide_model, content_number)
        elapsed_minutes += slide_model.get("minutes", 0)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    presentation.save(str(output_path))
    return output_path


def main():
    from presentation_model import PRESENTATION_MODEL

    parser = argparse.ArgumentParser(description="Render the Product Owner training presentation.")
    parser.add_argument("--template", type=Path, default=DEFAULT_TEMPLATE)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument(
        "--date",
        help="Cover date in DD/MM/YYYY format (defaults to the current local date).",
    )
    parser.add_argument(
        "--start-time",
        help="Presentation start time in HH:MM format (defaults to the current local time).",
    )
    args = parser.parse_args()
    print(
        render_presentation(
            PRESENTATION_MODEL,
            args.template,
            args.output,
            date=args.date,
            start_time=args.start_time,
        )
    )


if __name__ == "__main__":
    main()
