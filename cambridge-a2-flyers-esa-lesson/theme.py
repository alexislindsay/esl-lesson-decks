"""Theme palette and shared slide-building helpers for the A2 Flyers ESA deck."""

import io
from pathlib import Path
from PIL import Image, ImageDraw
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

# Color System (Clean Cambridge Young Learners Palette)
NAVY = RGBColor(15, 35, 70)
BLUE = RGBColor(37, 99, 235)
SKY = RGBColor(239, 246, 255)
MINT = RGBColor(16, 145, 100)
MINT_BG = RGBColor(236, 253, 245)
AMBER = RGBColor(217, 119, 6)
AMBER_BG = RGBColor(254, 243, 199)
CORAL = RGBColor(220, 38, 38)
WHITE = RGBColor(255, 255, 255)
BG = RGBColor(248, 250, 252)
SLATE = RGBColor(71, 85, 105)
BORDER = RGBColor(203, 213, 225)


def set_bg(slide, color=BG):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_notes(slide, text):
    """Writes true native PPTX Speaker Notes XML visible in Presenter View / LibreOffice / Google Slides."""
    notes_slide = slide.notes_slide
    notes_slide.notes_text_frame.text = text.strip()


def add_badge(slide, text, bg_color, left=Inches(0.65), top=Inches(0.45), width=Inches(2.8)):
    pill = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, Inches(0.44))
    pill.adjustments[0] = 0.5
    pill.shadow.inherit = False
    pill.fill.solid()
    pill.fill.fore_color.rgb = bg_color
    pill.line.fill.background()
    tf = pill.text_frame
    tf.word_wrap = False
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = text
    r.font.name = "Segoe UI"
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = WHITE


def add_header(slide, title, subtitle=None):
    tb = slide.shapes.add_textbox(Inches(0.65), Inches(1.0), Inches(12.0), Inches(1.1))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.LEFT
    r = p.add_run()
    r.text = title
    r.font.name = "Segoe UI"
    r.font.size = Pt(32)
    r.font.bold = True
    r.font.color.rgb = NAVY
    if subtitle:
        p2 = tf.add_paragraph()
        p2.alignment = PP_ALIGN.LEFT
        p2.space_before = Pt(4)
        r2 = p2.add_run()
        r2.text = subtitle
        r2.font.name = "Segoe UI"
        r2.font.size = Pt(17)
        r2.font.color.rgb = SLATE


def add_card(
    slide,
    left,
    top,
    width,
    height,
    fill=WHITE,
    border=BORDER,
    border_pt=1.5,
    radius=0.04,
    vertical_anchor=MSO_ANCHOR.TOP,
):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    card.adjustments[0] = radius
    card.shadow.inherit = False
    card.fill.solid()
    card.fill.fore_color.rgb = fill
    if border:
        card.line.color.rgb = border
        card.line.width = Pt(border_pt)
    else:
        card.line.fill.background()
    tf = card.text_frame
    tf.vertical_anchor = vertical_anchor
    tf.paragraphs[0].alignment = PP_ALIGN.LEFT
    return card


def add_illustration(slide, image_path, left, top, width, height, border=BLUE, border_pt=2.0):
    """Inserts a center-cropped rounded-corner illustration matching card styling with zero distortion."""
    img_path = Path(image_path)
    target_ratio = float(width) / float(height)

    with Image.open(img_path) as im:
        im = im.convert("RGBA")
        src_w, src_h = im.size
        src_ratio = src_w / src_h

        if src_ratio > target_ratio:
            new_w = int(round(src_h * target_ratio))
            x0 = (src_w - new_w) // 2
            im = im.crop((x0, 0, x0 + new_w, src_h))
        elif src_ratio < target_ratio:
            new_h = int(round(src_w / target_ratio))
            y0 = (src_h - new_h) // 2
            im = im.crop((0, y0, src_w, y0 + new_h))

        w, h = im.size
        corner_r = int(round(min(w, h) * 0.04))
        mask = Image.new("L", (w, h), 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, w - 1, h - 1), radius=corner_r, fill=255)
        im.putalpha(mask)

        buf = io.BytesIO()
        im.save(buf, format="PNG")
        buf.seek(0)

    pic = slide.shapes.add_picture(buf, left, top, width=width, height=height)
    if border:
        frame = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        frame.adjustments[0] = 0.04
        frame.shadow.inherit = False
        frame.fill.background()
        frame.line.color.rgb = border
        frame.line.width = Pt(border_pt)
    return pic
