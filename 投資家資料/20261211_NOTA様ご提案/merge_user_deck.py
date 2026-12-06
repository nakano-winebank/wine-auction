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
        ("当社売上 約32億円", "当社売上 約25億円"),
        # 12/6 江藤さんの記事（designing.jp 2026/1/14）：「富裕層向けではない」「平準化された“ちょうどいい”ものは作らない」
        #   「時間は劣化ではなく進化。体験をレイヤーとして積み重ね、価値は年々高まる」「立体感」に合わせる
        ("ホテル（家）とワイン、二つの「所有」を重ねることで、オーナー様の体験はもっと深くなると考えています。",
         "家もワインも、時間とともに物語と価値が積み重なる「所有」。二つを重ねることで、オーナー様の体験はもっと立体的になると考えています。"),
        ("市場規模：ワインと、富裕層の滞在", "市場規模：ワインと、上質な滞在"),
        ("富裕層は165万世帯・469兆円", "純金融資産1億円以上は165万世帯・469兆円"),
        ("富裕層と滞在の市場", "お客様層と滞在の市場"),
        ("純金融資産1億円以上の富裕層・超富裕層（2023年、野村総研）", "純金融資産1億円以上の世帯（2023年、野村総研）"),
        ("家とワインは、同じ富裕層の「所有」。", "家とワインは、時間で価値が育つ「所有」。"),
        ("両社のお客様：同じ富裕層の「所有」", "両社のお客様：「所有」を楽しむ、同じ方々"),
        ("ワイン愛好家・富裕層の会員。", "ワイン愛好家の会員。"),
        # Appendix のTM：林さん（人を諦めない）・江藤さん（平準化しない）と逆に読める表現を外す
        ("属人性が低く、仕組みで伸ばせる", "世界観を、各地で届けられる"),
        ("属人性が低く仕組みで伸ばせるブランド業態と、", "世界観を各地で届けられる海外ブランドと、"),
        ("標準化された業態・メニュー・本部の仕組みで出店する。シェフ本人が厨房に立つ前提ではない。カギは良い物件",
         "ブランドの世界観とメニュー、本部の支えがあり、シェフ本人が立たない店でも同じ体験を届けられる。カギは良い物件")]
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
for sl in us[:U_FROM - 1] + us[U_TO:]:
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
