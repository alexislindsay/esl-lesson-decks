"""Native OpenXML click-by-click fade-in animations (<p:timing>)."""

from lxml import etree

P_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"


def add_click_animations(slide, click_groups, fade_ms=300):
    """Attach PowerPoint click-by-click entrance animations to shapes or shape groups."""
    normalized = []
    for grp in click_groups:
        shapes = list(grp) if isinstance(grp, (list, tuple)) else [grp]
        ids = [str(s.shape_id) for s in shapes if s is not None]
        if ids:
            normalized.append(ids)
    if not normalized:
        return

    sld = slide._element
    old = sld.find(f"{{{P_NS}}}timing")
    if old is not None:
        sld.remove(old)

    next_id = [3]

    def alloc_id():
        val = str(next_id[0])
        next_id[0] += 1
        return val

    step_nodes = []
    all_spids = []
    for spids in normalized:
        effects = []
        for idx, spid in enumerate(spids):
            all_spids.append(spid)
            ntype = "clickEffect" if idx == 0 else "withEffect"
            par_id, set_id, eff_id = alloc_id(), alloc_id(), alloc_id()
            effects.append(
                f'<p:par><p:cTn id="{par_id}" presetID="10" presetClass="entr" presetSubtype="0" fill="hold" nodeType="{ntype}">'
                f'<p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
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
            f'<p:childTnLst>{"".join(effects)}</p:childTnLst>'
            f'</p:cTn></p:par></p:childTnLst></p:cTn></p:par>'
        )

    bld = "".join(f'<p:bldP spid="{sid}" grpId="0"/>' for sid in all_spids)
    xml = (
        f'<p:timing xmlns:p="{P_NS}"><p:tnLst><p:par>'
        f'<p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>'
        f'<p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq">'
        f'<p:childTnLst>{"".join(step_nodes)}</p:childTnLst></p:cTn>'
        f'<p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>'
        f'<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst>'
        f'</p:seq></p:childTnLst></p:cTn></p:par></p:tnLst><p:bldLst>{bld}</p:bldLst></p:timing>'
    )
    sld.append(etree.fromstring(xml))
