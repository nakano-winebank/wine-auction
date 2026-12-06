# -*- coding: utf-8 -*-
"""中野さんがGoogleスライドで直した版（input/）の6〜11ページを、build_nota_proposal.py で作り直したシナジーのページ（7〜12枚目）に差し替える。
使い方: python3 merge_user_deck.py <中野さん修正版pptx> <build_nota_proposal.pyの出力pptx> <出力pptx>
他のページ（1〜5、12以降）は中野さんの版のまま。"""
import sys, copy
from io import BytesIO
from pptx import Presentation

USER, MINE, OUT = sys.argv[1:4]
U_FROM, U_TO = 6, 11          # 差し替える中野さん版のページ（1始まり）
M_FROM, M_TO = 7, 13          # 差し込む作り直したページ（build_nota_proposal.py の出力で7＝棲み分け〜13＝目指す数字）
# 差し替えないページ（STEP等）の文言・数字を、作り直したシナジーに合わせる
REPL = [("数拠点でダイニングとセラーを試行し", "数拠点でワイン・ウイスキーのセラーを試行し"),
        ("全ハウスにダイニングとセラー。ワインの購入・保管・ファンド、CLUBの特典をオーナー様に。共同開発の1拠点目の販売",
         "全ハウスにセラー。ワインの購入・お預かり・ファンド、CLUBの特典をオーナー様に。余市の1拠点目の販売"),
        ("当社売上 約3.5億円", "当社売上 約2.9億円"), ("当社売上 約13億円", "当社売上 約10億円"),
        ("当社売上 約32億円", "当社売上 約25億円")]
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
RNS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
P = "{http://schemas.openxmlformats.org/presentationml/2006/main}"

u = Presentation(USER); m = Presentation(MINE)
us = list(u.slides); ms = list(m.slides)
layout = us[U_FROM - 1].slide_layout


def is_slidenum(el):
    return any(f.get("type") == "slidenum" for f in el.iter(A + "fld"))


PAGENUM = next(copy.deepcopy(e) for e in us[U_FROM - 1].shapes._spTree.iterchildren() if is_slidenum(e))
new_ids = []
for k in range(M_TO - M_FROM + 1):
    fs = ms[M_FROM - 1 + k]
    s = u.slides.add_slide(layout)
    for ph in list(s.placeholders):
        ph._element.getparent().remove(ph._element)
    rmap = {}
    for r in fs.part.rels.values():
        if r.reltype.endswith("/image"):
            _, rid = s.part.get_or_add_image_part(BytesIO(r.target_part.blob))
            rmap[r.rId] = rid
    for el in fs.shapes._spTree.iterchildren():
        if el.tag.endswith("}nvGrpSpPr") or el.tag.endswith("}grpSpPr") or is_slidenum(el):
            continue
        ne = copy.deepcopy(el)
        for node in ne.iter():
            for att in ("embed", "id", "link"):
                key = f"{{{RNS}}}{att}"
                if node.get(key) in rmap:
                    node.set(key, rmap[node.get(key)])
        s.shapes._spTree.append(ne)
    s.shapes._spTree.append(copy.deepcopy(PAGENUM))
    if fs.has_notes_slide:
        s.notes_slide.notes_text_frame.text = fs.notes_slide.notes_text_frame.text
    new_ids.append(u.slides._sldIdLst[-1])

hits = 0
for sl in us[U_TO:]:
    for sh in sl.shapes:
        if not sh.has_text_frame:
            continue
        for para in sh.text_frame.paragraphs:
            for a, b in REPL:
                if a in para.text and para.runs:
                    full = "".join(r.text for r in para.runs)
                    para.runs[0].text = full.replace(a, b)
                    for r in para.runs[1:]:
                        r.text = ""
                    hits += 1
print("replaced", hits, "of", len(REPL))

lst = u.slides._sldIdLst
ids = list(lst)
old = ids[U_FROM - 1:U_TO]
anchor = ids[U_TO] if U_TO < len(ids) - len(new_ids) else None
for el in new_ids:
    lst.remove(el)
for el in new_ids:
    if anchor is not None:
        anchor.addprevious(el)
    else:
        lst.append(el)
for el in old:
    u.part.drop_rel(el.get(f"{{{RNS}}}id")); lst.remove(el)
u.save(OUT); print("saved", OUT, len(u.slides))
