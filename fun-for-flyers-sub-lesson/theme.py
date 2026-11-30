"""Cambridge Fun for Flyers classroom projection theme & reusable shape helpers."""

from pathlib import Path
from PIL import Image
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

# Bright, high-contrast Cambridge "Fun for Flyers" classroom palette
NAVY = RGBColor(15, 35, 70)
BLUE = RGBColor(37, 99, 235)
SKY_BG = RGBColor(239, 246, 255)
MINT = RGBColor(15, 138, 95)
MINT_BG = RGBColor(236, 253, 245)
AMBER = RGBColor(217, 119, 6)
AMBER_BG = RGBColor(254, 243, 199)
CORAL = RGBColor(220, 38, 38)
CORAL_BG = RGBColor(254, 242, 242)
PURPLE = RGBColor(124, 58, 237)
PURPLE_BG = RGBColor(245, 243, 255)
WHITE = RGBColor(255, 255, 255)
BG = RGBColor(248, 250, 252)
SLATE = RGBColor(71, 85, 105)
BORDER = RGBColor(203, 213, 225)


def set_bg(slide, color=BG):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_notes(slide, text):
    """Write true native PPTX Speaker Notes XML visible in Presenter View."""
    slide.notes_slide.notes_text_frame.text = text.strip()


def add_badge(slide, text, bg_color, left=Inches(0.55), top=Inches(0.35), width=Inches(3.4)):
    pill = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, Inches(0.42))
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
    return pill


def add_header(slide, title, subtitle=None, dark=False):
    tb = slide.shapes.add_textbox(Inches(0.55), Inches(0.84), Inches(12.2), Inches(1.05))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.LEFT
    r = p.add_run()
    r.text = title
    r.font.name = "Segoe UI"
    r.font.size = Pt(31)
    r.font.bold = True
    r.font.color.rgb = WHITE if dark else NAVY
    if subtitle:
        p2 = tf.add_paragraph()
        p2.alignment = PP_ALIGN.LEFT
        p2.space_before = Pt(3)
        r2 = p2.add_run()
        r2.text = subtitle
        r2.font.name = "Segoe UI"
        r2.font.size = Pt(17)
        r2.font.color.rgb = RGBColor(191, 219, 254) if dark else SLATE


def add_card(
    slide,
    left,
    top,
    width,
    height,
    fill=WHITE,
    border=BORDER,
    border_pt=1.75,
    radius=0.05,
    anchor=MSO_ANCHOR.TOP,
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
    card.text_frame.vertical_anchor = anchor
    card.text_frame.paragraphs[0].alignment = PP_ALIGN.LEFT
    return card


def add_fit_picture(slide, image_path, left, top, max_w, max_h, border=BORDER, border_pt=1.75):
    """Place an image preserving its exact aspect ratio inside (max_w, max_h), returning (pic, rect)."""
    with Image.open(Path(image_path)) as im:
        iw, ih = im.size
    ratio = iw / ih
    box_ratio = float(max_w) / float(max_h)
    if ratio > box_ratio:
        w = max_w
        h = int(round(max_w / ratio))
    else:
        h = max_h
        w = int(round(max_h * ratio))
    x = left + (max_w - w) // 2
    y = top + (max_h - h) // 2
    pic = slide.shapes.add_picture(str(image_path), x, y, width=w, height=h)
    if border:
        pic.line.color.rgb = border
        pic.line.width = Pt(border_pt)
    return pic, (x, y, w, h)


def add_answer_pill(
    slide,
    text,
    left,
    top,
    width,
    height,
    fill=MINT,
    text_color=WHITE,
    font_pt=22,
    border=None,
):
    """Create a bold high-contrast answer overlay badge designed for click-by-click reveals."""
    pill = add_card(slide, left, top, width, height, fill=fill, border=border, border_pt=2.0, radius=0.25, anchor=MSO_ANCHOR.MIDDLE)
    tf = pill.text_frame
    tf.word_wrap = False
    tf.margin_left = tf.margin_right = Inches(0.08)
    tf.margin_top = tf.margin_bottom = Inches(0.02)
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = text
    r.font.name = "Segoe UI"
    r.font.size = Pt(font_pt)
    r.font.bold = True
    r.font.color.rgb = text_color
    return pill


def add_hyperlink_button(slide, title, subtitle, url, left, top, width, height, fill=BLUE):
    """Create a large clickable button with a shape-level external hyperlink (clean white text)."""
    btn = add_card(slide, left, top, width, height, fill=fill, border=WHITE, border_pt=2.5, radius=0.22, anchor=MSO_ANCHOR.MIDDLE)
    tf = btn.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = title
    r.font.name = "Segoe UI"
    r.font.size = Pt(26)
    r.font.bold = True
    r.font.color.rgb = WHITE
    if subtitle:
        p2 = tf.add_paragraph()
        p2.alignment = PP_ALIGN.CENTER
        p2.space_before = Pt(4)
        r2 = p2.add_run()
        r2.text = subtitle
        r2.font.name = "Segoe UI"
        r2.font.size = Pt(18)
        r2.font.bold = False
        r2.font.color.rgb = RGBColor(254, 249, 195)
    btn.click_action.hyperlink.address = url
    return btn
