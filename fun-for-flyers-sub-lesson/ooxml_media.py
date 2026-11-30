"""Native OpenXML click-by-click animations and embedded MP3 audio helpers."""

import io
from pathlib import Path
from lxml import etree
from PIL import Image, ImageDraw, ImageFont
from pptx.opc.constants import RELATIONSHIP_TYPE as RT

P_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"
A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"


def add_click_animations(slide, click_groups, fade_ms=320):
    """Attach native PowerPoint click-by-click entrance animations (<p:timing>)."""
    normalized = []
    for grp in click_groups:
        shapes = list(grp) if isinstance(grp, (list, tuple)) else [grp]
        ids = [str(s.shape_id) for s in shapes if s is not None]
        if ids:
            normalized.append(ids)
    if not normalized:
        return

    sld = slide._element
    old_timing = sld.find(f"{{{P_NS}}}timing")
    if old_timing is not None:
        sld.remove(old_timing)

    next_id = [3]

    def alloc_id():
        val = str(next_id[0])
        next_id[0] += 1
        return val

    step_nodes = []
    all_spids = []
    for spids in normalized:
        effect_nodes = []
        for idx, spid in enumerate(spids):
            all_spids.append(spid)
            node_type = "clickEffect" if idx == 0 else "withEffect"
            par_id, set_id, eff_id = alloc_id(), alloc_id(), alloc_id()
            effect_nodes.append(
                f'<p:par>'
                f'<p:cTn id="{par_id}" presetID="10" presetClass="entr" presetSubtype="0" fill="hold" nodeType="{node_type}">'
                f'<p:stCondLst><p:cond delay="0"/></p:stCondLst>'
                f'<p:childTnLst>'
                f'<p:set><p:cBhvr><p:cTn id="{set_id}" dur="1" fill="hold">'
                f'<p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn>'
                f'<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl>'
                f'<p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst>'
                f'</p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set>'
                f'<p:animEffect transition="in" filter="fade"><p:cBhvr>'
                f'<p:cTn id="{eff_id}" dur="{fade_ms}"/>'
                f'<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl>'
                f'</p:cBhvr></p:animEffect>'
                f'</p:childTnLst></p:cTn></p:par>'
            )
        outer_id, inner_id = alloc_id(), alloc_id()
        step_nodes.append(
            f'<p:par><p:cTn id="{outer_id}" fill="hold">'
            f'<p:stCondLst><p:cond delay="indefinite"/></p:stCondLst>'
            f'<p:childTnLst><p:par><p:cTn id="{inner_id}" fill="hold">'
            f'<p:stCondLst><p:cond delay="0"/></p:stCondLst>'
            f'<p:childTnLst>{"".join(effect_nodes)}</p:childTnLst>'
            f'</p:cTn></p:par></p:childTnLst></p:cTn></p:par>'
        )

    bld_entries = "".join(f'<p:bldP spid="{sid}" grpId="0"/>' for sid in all_spids)
    timing_xml = (
        f'<p:timing xmlns:p="{P_NS}">'
        f'<p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot">'
        f'<p:childTnLst><p:seq concurrent="1" nextAc="seek">'
        f'<p:cTn id="2" dur="indefinite" nodeType="mainSeq">'
        f'<p:childTnLst>{"".join(step_nodes)}</p:childTnLst>'
        f'</p:cTn>'
        f'<p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>'
        f'<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst>'
        f'</p:seq></p:childTnLst></p:cTn></p:par></p:tnLst>'
        f'<p:bldLst>{bld_entries}</p:bldLst>'
        f'</p:timing>'
    )
    sld.append(etree.fromstring(timing_xml))


def _render_audio_button_poster():
    """Render a crisp, high-contrast Play Audio button poster PNG in memory."""
    w, h = 760, 220
    img = Image.new("RGB", (w, h), (248, 250, 252))
    dr = ImageDraw.Draw(img)
    dr.rounded_rectangle((4, 4, w - 5, h - 5), radius=36, fill=(37, 99, 235), outline=(15, 35, 70), width=6)
    dr.ellipse((34, 40, 174, 180), fill=(255, 255, 255))
    dr.polygon([(88, 72), (88, 148), (148, 110)], fill=(37, 99, 235))

    try:
        title_font = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 40)
        sub_font = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 24)
    except OSError:
        title_font = ImageFont.load_default()
        sub_font = ImageFont.load_default()

    dr.text((205, 58), "PLAY AUDIO TRACK 8E", fill=(255, 255, 255), font=title_font)
    dr.text((205, 118), "Click to Play • Click again to Pause", fill=(219, 234, 254), font=sub_font)

    buf = io.BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)
    return buf


def add_embedded_audio_player(slide, audio_path, left, top, width, height):
    """Embed an MP3 natively using canonical PowerPoint Insert->Audio OOXML."""
    poster_buf = _render_audio_button_poster()
    shape = slide.shapes.add_movie(
        str(Path(audio_path)),
        left,
        top,
        width,
        height,
        poster_frame_image=poster_buf,
        mime_type="audio/mpeg",
    )

    pic = shape._element
    video_el = pic.find(f".//{{{A_NS}}}videoFile")
    if video_el is not None:
        r_id = video_el.get(f"{{{R_NS}}}link")
        video_el.tag = f"{{{A_NS}}}audioFile"
        if r_id and r_id in slide.part.rels:
            media_part = slide.part.rels[r_id].target_part
            audio_r_id = slide.part.relate_to(media_part, RT.AUDIO)
            video_el.set(f"{{{R_NS}}}link", audio_r_id)
            slide.part.drop_rel(r_id)

    spid = str(shape.shape_id)
    sld = slide._element
    old_timing = sld.find(f"{{{P_NS}}}timing")
    if old_timing is not None:
        sld.remove(old_timing)

    # Canonical PowerPoint audio timing: Click 1 starts playFrom(0.0), next clicks togglePause
    audio_timing = (
        f'<p:timing xmlns:p="{P_NS}">'
        f'<p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot">'
        f'<p:childTnLst>'
        f'<p:seq concurrent="1" nextAc="seek">'
        f'<p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst/></p:cTn>'
        f'<p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>'
        f'<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst>'
        f'</p:seq>'
        f'<p:seq concurrent="1" nextAc="seek">'
        f'<p:cTn id="3" restart="whenNotActive" fill="hold" evtFilter="cancelBubble" nodeType="interactiveSeq">'
        f'<p:stCondLst><p:cond evt="onClick" delay="0"><p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl></p:cond></p:stCondLst>'
        f'<p:endSync evt="end" delay="0"><p:rtn val="all"/></p:endSync>'
        f'<p:childTnLst>'
        f'<p:par><p:cTn id="4" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst>'
        f'<p:childTnLst><p:par><p:cTn id="5" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst>'
        f'<p:childTnLst><p:par><p:cTn id="6" presetID="1" presetClass="mediacall" presetSubtype="0" fill="hold" nodeType="clickEffect">'
        f'<p:stCondLst><p:cond delay="0"/></p:stCondLst>'
        f'<p:childTnLst><p:cmd type="call" cmd="playFrom(0.0)"><p:cBhvr>'
        f'<p:cTn id="7" dur="1" fill="hold"/><p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl>'
        f'</p:cBhvr></p:cmd></p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>'
        f'<p:par><p:cTn id="8" fill="hold"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst>'
        f'<p:childTnLst><p:par><p:cTn id="9" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst>'
        f'<p:childTnLst><p:par><p:cTn id="10" presetID="2" presetClass="mediacall" presetSubtype="0" fill="hold" nodeType="clickEffect">'
        f'<p:stCondLst><p:cond delay="0"/></p:stCondLst>'
        f'<p:childTnLst><p:cmd type="call" cmd="togglePause"><p:cBhvr>'
        f'<p:cTn id="11" dur="1" fill="hold"/><p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl>'
        f'</p:cBhvr></p:cmd></p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>'
        f'</p:childTnLst></p:cTn>'
        f'<p:nextCondLst><p:cond evt="onClick" delay="0"><p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl></p:cond></p:nextCondLst>'
        f'</p:seq>'
        f'<p:audio><p:cMediaNode vol="80000"><p:cTn id="12" display="0" masterRel="sameClick">'
        f'<p:stCondLst><p:cond delay="indefinite"/></p:stCondLst>'
        f'<p:endCondLst><p:cond evt="onStopAudio" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:endCondLst>'
        f'</p:cTn><p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl></p:cMediaNode></p:audio>'
        f'</p:childTnLst></p:cTn></p:par></p:tnLst></p:timing>'
    )
    sld.append(etree.fromstring(audio_timing))
    return shape
