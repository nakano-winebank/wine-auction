# -*- coding: utf-8 -*-
"""田角様（Land＆Company）向け ご説明資料（2026年11月30日）

ベース：THIERRY MARX × WineBank_(投資家様)20261027_小林様.pptx（元資料のトンマナ）
- 冒頭に 自己紹介（中野）・WineBank の2枚を追加
- コンセプト・店舗概要を11月時点の内容に更新（「19世紀」「新しい」は使わない）
- 旧・事業収支（単店・5か年・オーベルジュ・投資回収・リターン）を削除し、
  フレンチイノベーティブHD 5か年事業計画（2026/11/29）の ③ティエリーマルクス事業
  （① ブラッスリー9店＋② オーベルジュ3施設）で作り直し
- 開業までのロードマップ、資金調達と株主構成（区分のみ・個人名なし）を追加
"""
import copy, os, sys
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
from lxml import etree

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(HERE, "THIERRY MARX × WineBank_(投資家様)20261027_小林様.pptx")
OUT = os.path.join(HERE, "THIERRY MARX × WineBank_(投資家様)20261130_田角様.pptx")

COPPER, TAN, BEIGE, LIGHT = "C68A65", "D5AA8F", "E3C5B2", "F7EEE8"
INK, GREY, RED, BAR, WHITE = "1F1F1F", "888888", "C00000", "30373F", "FFFFFF"
FONT = "Meiryo"
EMU_IN = 914400

prs = Presentation(BASE)
SW, SH = prs.slide_width, prs.slide_height
slides0 = list(prs.slides)
BLANK = slides0[12].slide_layout
SLDNUM = copy.deepcopy([s for s in slides0[12].shapes if s.name.startswith("Slide Number")][0]._element)


def rgb(h): return RGBColor.from_string(h)


def nostyle(sp):
    st = sp._element.find(qn("p:style"))
    if st is not None:
        sp._element.remove(st)
    return sp
def E(x): return Emu(int(x * EMU_IN))


def _font(run, size, bold=False, color=INK, italic=False):
    f = run.font
    f.name = FONT; f.size = Pt(size); f.bold = bold; f.italic = italic
    f.color.rgb = rgb(color)
    rPr = run._r.get_or_add_rPr()
    for tag in ("a:ea", "a:cs"):
        el = rPr.find(qn(tag))
        if el is None:
            el = etree.SubElement(rPr, qn(tag))
        el.set("typeface", FONT)


def text(slide, x, y, w, h, paras, size=8, color=INK, bold=False, align="l", anchor="t", fill=None, line=None,
         spacing=1.15, inset=0.0, shape=MSO_SHAPE.RECTANGLE):
    """paras: str | list[str | list[(text, opts)]]"""
    sp = nostyle(slide.shapes.add_shape(shape, E(x), E(y), E(w), E(h)))
    if fill: sp.fill.solid(); sp.fill.fore_color.rgb = rgb(fill)
    else: sp.fill.background()
    if line: sp.line.color.rgb = rgb(line); sp.line.width = Pt(0.75)
    else: sp.line.fill.background()
    tf = sp.text_frame; tf.word_wrap = True
    for side in ("left", "right", "top", "bottom"):
        setattr(tf, f"margin_{side}", E(inset))
    tf.vertical_anchor = {"t": MSO_ANCHOR.TOP, "m": MSO_ANCHOR.MIDDLE, "b": MSO_ANCHOR.BOTTOM}[anchor]
    if isinstance(paras, str): paras = [paras]
    for i, p in enumerate(paras):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.alignment = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT}[align]
        para.line_spacing = spacing
        runs = p if isinstance(p, list) else [(p, {})]
        for t, o in runs:
            r = para.add_run(); r.text = t
            _font(r, o.get("size", size), o.get("bold", bold), o.get("color", color), o.get("italic", False))
    return sp


def header(slide, x, y, w, label, h=0.24, fill=COPPER):
    return text(slide, x, y, w, h, label, size=8, bold=True, color=WHITE, align="c", anchor="m", fill=fill)


def table(slide, x, y, w, rows, colw, rowh=0.2, size=7, styles=None, aligns=None):
    """rows: list of lists. styles: {row_idx: 'head'|'key'|'tan'|'sub'}"""
    styles = styles or {}
    nr, nc = len(rows), len(rows[0])
    gf = slide.shapes.add_table(nr, nc, E(x), E(y), E(w), E(rowh * nr))
    tbl = gf.table
    tblPr = tbl._tbl.tblPr
    for a in ("firstRow", "bandRow"):
        tblPr.set(a, "0")
    tot = sum(colw)
    for j, cw in enumerate(colw):
        tbl.columns[j].width = E(w * cw / tot)
    for i in range(nr):
        tbl.rows[i].height = E(rowh)
        st = styles.get(i)
        for j in range(nc):
            c = tbl.cell(i, j)
            v = rows[i][j]
            c.margin_left = c.margin_right = E(0.05); c.margin_top = c.margin_bottom = E(0.01)
            c.vertical_anchor = MSO_ANCHOR.MIDDLE
            fill, col, bold = WHITE, INK, False
            if st == "head": fill, col, bold = COPPER, WHITE, True
            elif st == "key": fill, bold = BEIGE, True
            elif st == "tan": fill, col, bold = TAN, WHITE, True
            elif st == "sub": fill = LIGHT
            c.fill.solid(); c.fill.fore_color.rgb = rgb(fill)
            tf = c.text_frame; tf.word_wrap = True
            p = tf.paragraphs[0]
            al = "l" if j == 0 else "r"
            if aligns: al = aligns[j]
            if st == "head" and j > 0: al = "c"
            p.alignment = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT}[al]
            r = p.add_run(); r.text = str(v)
            neg = isinstance(v, str) and v.startswith("▲")
            _font(r, size, bold, RED if (neg and st not in ("head", "tan")) else col)
            # 罫線（薄いベージュ）
            tcPr = c._tc.get_or_add_tcPr()
            for tag in ("a:lnL", "a:lnR", "a:lnT", "a:lnB"):
                ln = etree.SubElement(tcPr, qn(tag), w="6350")
                sf = etree.SubElement(ln, qn("a:solidFill"))
                etree.SubElement(sf, qn("a:srgbClr"), val=BEIGE)
    return tbl


def new_slide(title, sub=None):
    s = prs.slides.add_slide(BLANK)
    text(s, 0.26, 0.23, 8.0, 0.32, title, size=14, bold=True, color=INK)
    if sub:
        text(s, 0.28, 0.56, 8.6, 0.2, sub, size=7.5, color=GREY)
    text(s, 0.06, 5.33, 0.9, 0.14, "CONFIDENTIAL", size=4.5, color="FF0000")
    bar = nostyle(s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, SH - Emu(130800), SW, Emu(130800)))
    bar.fill.solid(); bar.fill.fore_color.rgb = rgb(BAR); bar.line.fill.background()
    s.shapes._spTree.append(copy.deepcopy(SLDNUM))
    return s


def note(s, t, y=5.02):
    text(s, 0.48, y, 9.0, 0.16, t, size=6, color=GREY)


def bullets(s, x, y, w, h, items, size=7.5, gap=1.25):
    paras = []
    for it in items:
        if isinstance(it, tuple):
            paras.append([("● ", {"color": COPPER, "bold": True}), (it[0], {"bold": True}), (it[1], {})])
        else:
            paras.append([("● ", {"color": COPPER, "bold": True}), (it, {})])
    return text(s, x, y, w, h, paras, size=size, spacing=gap)


def mm(v, nd=1):
    if abs(v) < 0.05: return "－"
    s = f"{abs(v):,.{nd}f}"
    return ("▲" + s) if v < 0 else s


# ════════════ 既存スライドの更新 ════════════
def set_text_keep_style(shape, lines):
    """1つ目の段落・ランの書式を保ったまま本文を差し替える。"""
    tf = shape.text_frame
    p0 = tf.paragraphs[0]
    r0 = copy.deepcopy(p0.runs[0]._r)
    pPr = copy.deepcopy(p0._p.pPr) if p0._p.pPr is not None else None
    txBody = tf._txBody
    for p in list(txBody.findall(qn("a:p"))):
        txBody.remove(p)
    for ln in lines:
        p = etree.SubElement(txBody, qn("a:p"))
        if pPr is not None: p.append(copy.deepcopy(pPr))
        r = copy.deepcopy(r0); r.find(qn("a:t")).text = ln; p.append(r)


def set_cell(cell, lines):
    set_text_keep_style(cell, lines)


# 表紙：日付
cover = slides0[0]
for sh in cover.shapes:
    if sh.has_text_frame and sh.text_frame.text.startswith("2026年10月"):
        set_text_keep_style(sh, ["2026年11月", "株式会社WineBank"])

# コンセプト（slide 8）：11/10 打合せ後の表現に
cs = slides0[7]
for sh in cs.shapes:
    if sh.has_table:
        t = sh.table
        if t.cell(0, 0).text.startswith("Concept"):
            set_cell(t.cell(0, 1), ["伝統を、自由に。", "伝統 × ティエリー・マルクスの技 × 日本の生産者とワイン"])
            set_cell(t.cell(1, 1), ["パリのブラッスリーを、六本木の日常に。", "気軽さの中に、本物を。日本とフランスの生産者の架け橋になる"])
        elif "実現したい未来" in t.cell(0, 0).text:
            set_cell(t.cell(0, 0), [
                "- 実現したい未来 -",
                "　　六本木から日本全国へ、その後アジアへの展開",
                "　　ブラッスリー9店：札幌・大阪・名古屋・博多など政令指定都市へ（地域の生産者と組む）",
                "　　オーベルジュ3施設：余市（2030年）・軽井沢or熱海（2031年）・京都or箱根（2032年）",
                "　　アピシウスとのコラボレーション、ブーランジェリー・ワインショップの併設",
            ])

# 店舗概要・経済条件（slide 12）
ov = slides0[11]
for sh in ov.shapes:
    if not sh.has_table: continue
    t = sh.table
    for i in range(len(t.rows)):
        k = t.cell(i, 0).text.strip()
        if k == "店舗名":
            set_cell(t.cell(i, 1), ["BRASSERIE THIERRY MARX 六本木"])
        elif k == "ストラクチャー":
            set_cell(t.cell(i, 1), [
                "運営：株式会社Brasserie Thierry Marx",
                "株主：WineBankグループ80%／外部20%",
                "調達：計1億4,734万円（2027年2月末）",
                "特典：FC1店舗出店権利・優先個室・",
                "　　　フランス視察・店内飲食50%オフ",
            ])
        elif k == "出店時期":
            set_cell(t.cell(i, 1), [
                "1号店　：2027年4月　六本木ミッドタウン",
                "2〜5号店：2028年10月〜2030年10月",
                "6〜9号店：2031年4月〜2032年3月",
            ])
        elif k == "将来展望":
            set_cell(t.cell(i, 1), ["オーベルジュ3施設（2030年7月 余市から）＝ホテルコンド分譲モデル"])

# ════════════ 新規スライド ════════════
NEW = {}

# ── 自己紹介 ──
s = new_slide("自己紹介｜中野 邦人（なかの くにひと）",
              "株式会社WineBank 代表取締役　｜　不動産・ホテル分譲 × 飲食 × ワインを横断するシリアルアントレプレナー")
circ = text(s, 0.55, 0.95, 1.35, 1.35, [[("中野", {"size": 20, "bold": True, "color": WHITE})], [("Kunihito Nakano", {"size": 7, "color": WHITE})]],
            align="c", anchor="m", fill=COPPER, shape=MSO_SHAPE.OVAL)
text(s, 0.35, 2.42, 1.75, 0.9, [
    [("株式会社WineBank", {"bold": True})], "代表取締役",
    [("株式会社アピシウス", {"bold": True})], "代表取締役",
    [("株式会社WineGO", {"bold": True})], "代表取締役"], size=7.5, align="c", spacing=1.15)
header(s, 2.35, 0.9, 4.05, "経歴")
hist = [
    ("2001年", "株式会社モリモト 入社（不動産開発）"),
    ("2003年", "株式会社LEXINGTON"),
    ("2006年", "株式会社Seven Signatures 取締役\nDonald Trump氏とハワイ「Trump Tower Waikiki」の\nコンドミニアム・ホテル販売に携わり、1日あたりの販売額でギネス記録"),
    ("2008年", "株式会社あどばる 設立・代表取締役社長\n飲食・宿泊・会議の時間貸し（スペースシェアリング）を展開"),
    ("―", "あどばる・AbHeriの2社で上場企業グループ入りを決断"),
    ("2020年", "1970年創業の酒販会社（現WineBank）を事業承継・取締役\n2022年 代表取締役"),
    ("2024年", "株式会社アピシウス 代表取締役（有楽町のフランス料理）"),
    ("2026年", "株式会社WineGO 設立（ワインデリバリー）\n株式会社Brasserie Thierry Marx 設立"),
]
yy = 1.2
for yr, body in hist:
    n = body.count("\n") + 1
    text(s, 2.35, yy, 0.6, 0.18, yr, size=7.5, bold=True, color=COPPER)
    text(s, 2.95, yy, 3.45, 0.17 * n, body.split("\n"), size=7.2, spacing=1.1)
    yy += 0.17 * n + 0.13
header(s, 6.6, 0.9, 2.95, "本事業に生きる3つの経験")
for k, (h, b) in enumerate([
        ("ホテル分譲", "ハワイのコンド・ホテル販売で記録を作った経験を、余市オーベルジュのホテルコンド分譲に生かします。"),
        ("飲食・空間運営", "あどばるで飲食・宿泊の場をつくり、アピシウス・WineBank Terraceを運営。"),
        ("ワイン", "WineBankの仕入・保管・ファンドで、店舗にワインを直接届け、ワイン好きのお客様を店へ。"),
]):
    y0 = 1.22 + k * 1.12
    text(s, 6.6, y0, 2.95, 0.26, h, size=8.5, bold=True, color=COPPER, fill=LIGHT, anchor="m", inset=0.08)
    text(s, 6.68, y0 + 0.3, 2.8, 0.75, b, size=7.3, spacing=1.2)
note(s, "※ 経歴は2026年11月時点。")
NEW["self"] = s

# ── WineBank ──
s = new_slide("WineBank｜ワインの「買う・飲む・持つ・預ける」を一社で",
              "1970年創業の酒販会社を2020年に事業承継。仕入・保管・販売・レストラン・ワイン投資までを垂直統合")
header(s, 0.45, 0.9, 3.1, "会社概要")
table(s, 0.45, 1.16, 3.1, [
    ["商号", "株式会社WineBank"],
    ["本社", "東京都港区六本木"],
    ["創業", "1970年（2020年 事業承継）"],
    ["代表者", "代表取締役 中野 邦人"],
    ["資本金", "9,032万5,000円"],
    ["グループ", "WineGO（ワインデリバリー）、ワインファンド（P1・P2・P5）ほか"],
], [0.9, 2.2], rowh=0.25, size=7, styles={i: None for i in range(6)}, aligns=["l", "l"])
for i in range(6):
    pass
header(s, 0.45, 2.78, 3.1, "数字で見るWineBank")
kpis = [("約27億円", "ワイン管理在庫（2026年4月）"), ("約7.2億円", "累計調達額（2026年3月 シリーズA 約3.6億円）"),
        ("+213%", "ファンド組入銘柄の上昇率（最大・2022→2025年）")]
for k, (v, l) in enumerate(kpis):
    y0 = 3.07 + k * 0.6
    text(s, 0.45, y0, 1.25, 0.5, v, size=13, bold=True, color=COPPER, anchor="m")
    text(s, 1.72, y0, 1.85, 0.5, l, size=7, anchor="m")
header(s, 3.85, 0.9, 5.7, "事業の全体像")
biz = [("ワイン販売", "EC・卸。海外ドメーヌ・ネゴシアン・国内正規インポーターからの買付ルート"),
       ("WineTech", "数万本のヴィンテージワインを定温定湿で一元管理。NAVをリアルタイムで確認できる保管・私募ファンド"),
       ("WineBank CLUB", "会員制サブスクリプション。提携レストランでの特典・ワインの持込"),
       ("レストラン", "WineBank Terraceほか。グループのアピシウスは日本のフランス料理を牽引"),
       ("WineGO", "飲食店へ最短5分で高級ワインを届けるデリバリー（2026年4月設立）")]
for k, (h, b) in enumerate(biz):
    y0 = 1.18 + k * 0.42
    text(s, 3.85, y0, 1.3, 0.36, h, size=8, bold=True, color=WHITE, fill=TAN, align="c", anchor="m")
    text(s, 5.25, y0, 4.3, 0.36, b, size=7.3, anchor="m")
header(s, 3.85, 3.36, 5.7, "ティエリーマルクス事業でWineBankが担うこと")
bullets(s, 3.92, 3.66, 5.6, 1.2, [
    ("ワインの供給：", "直輸入を含むワインを店舗へ。9店でワイン売上 約9億円規模"),
    ("お客様をつなぐ：", "CLUB会員・WineGOの取引先を店へ、店のお客様をWineBankへ"),
    ("運営の土台：", "本部機能・仕入・人材をグループで共通化し、出店のスピードを上げる"),
], size=7.5, gap=1.35)
note(s, "※ ファンドの上昇率はWineBank P1ファンドの運用実績（2022年運用開始と2025年11月時点の比較）。ワイン売上はフレンチイノベーティブHD 5か年計画の試算。")
NEW["wb"] = s

# ── 開業までのロードマップ ──
s = new_slide("開業までのロードマップ｜2027年4月 六本木ミッドタウン開業へ",
              "ブランド契約から1年半。物件・設計・資金・人材がそろい、2027年4月15日の引渡しに向けて準備中")
header(s, 0.45, 0.9, 4.4, "これまで")
done = [("2025年10月", "TBS（ティエリー・マルクス）とブランド使用契約を締結（10店舗分）"),
        ("2026年8月", "東京ミッドタウン（三井不動産）へ事業計画を提出"),
        ("2026年10月", "運営会社 株式会社Brasserie Thierry Marx を設立"),
        ("2026年10月", "Notes Design Officeの最新プラン（店内63席＋テラス45席＝108席）"),
        ("2026年11月", "ティエリー・マルクス氏と来日打合せ。コンセプト「伝統を、自由に。」"),
        ("2026年11月", "Land＆Company様にご出資いただく（11/13）"),
        ("2026年11月", "個人投資家の増資が決定（12/1・12/15払込）")]
for k, (d, b) in enumerate(done):
    y0 = 1.2 + k * 0.42
    text(s, 0.45, y0, 1.0, 0.34, d, size=7.5, bold=True, color=WHITE, fill=COPPER, align="c", anchor="m")
    text(s, 1.52, y0, 3.33, 0.34, b, size=7.3, anchor="m")
header(s, 5.1, 0.9, 4.45, "これから")
todo = [("2027年1月", "役職者（シェフパティシエ・スーシェフ・サービス）採用"),
        ("2027年2月", "HP・SNS公開（2/1）、フランス研修、メニュー開発の完了"),
        ("2027年2月", "WineBankグループ 追加出資（150株）"),
        ("2027年3月", "一般社員11名入社、内装工事の仕上げ"),
        ("2027年4月", "引渡し（4/15）→ レセプション3日間 → 4月下旬 グランドオープン"),
        ("2028年10月", "2号店（札幌を想定）"),
        ("2030年7月", "オーベルジュ 余市 開業")]
for k, (d, b) in enumerate(todo):
    y0 = 1.2 + k * 0.42
    text(s, 5.1, y0, 1.0, 0.34, d, size=7.5, bold=True, color=COPPER, fill=LIGHT, line=TAN, align="c", anchor="m")
    text(s, 6.17, y0, 3.38, 0.34, b, size=7.3, anchor="m")
note(s, "※ 2027年以降は予定。採用は稲葉さん（運営責任者）の計画にもとづく。2号店以降の出店地は想定。")
NEW["road"] = s

# ── 単体事業収支（HD計画準拠：満年度460） ──
BASE_S = 460.0
RAMP = [0.9, 0.98, 1.0]
R = {"原価": [0.295, 0.29, 0.285], "人件費": [0.345, 0.335, 0.325], "業務委託費・消耗品他": [0.024, 0.022, 0.02],
     "広告宣伝費・販売促進費": [0.014] * 3, "その他経費": [0.005] * 3, "水道光熱費": [0.04, 0.038, 0.036],
     "ロイヤリティ（4%）": [0.04] * 3, "保険・租税公課": [0.007] * 3, "修繕維持費（FFE）": [0.025] * 3}
RENT, OVR, TH, DEP = 26.64, 0.07, 331.4, 20.8
yrs = []
for k in range(3):
    sales = BASE_S * RAMP[k]
    d = {"売上高": sales}
    for name, rr in R.items(): d[name] = sales * rr[k]
    d["地代家賃（固定）"] = RENT
    d["歩合家賃"] = max(0, sales - TH) * OVR
    d["EBITDA"] = sales - sum(v for kk, v in d.items() if kk != "売上高")
    d["減価償却費"] = DEP
    d["営業利益"] = d["EBITDA"] - DEP
    yrs.append(d)
s = new_slide("六本木ミッドタウン店　単体事業収支",
              "東京ミッドタウン提出P&L（2026年8月）準拠　｜　183.59㎡（55.5坪）・年363日営業・満年度売上4.6億円・立上り90%→98%→100%")
header(s, 0.45, 0.9, 4.55, "損益計算（百万円・年額）")
rows = [["項目", "1年目", "2年目", "3年目以降", "3年目比率"]]
order = ["売上高", "原価", "人件費", "業務委託費・消耗品他", "広告宣伝費・販売促進費", "その他経費", "水道光熱費",
         "ロイヤリティ（4%）", "保険・租税公課", "修繕維持費（FFE）", "地代家賃（固定）", "歩合家賃", "EBITDA", "減価償却費", "営業利益"]
for name in order:
    rows.append([name] + [mm(y[name]) for y in yrs] + [f"{yrs[2][name] / yrs[2]['売上高'] * 100:.1f}%"])
st = {0: "head", 1: "key", 13: "key", 15: "key"}
table(s, 0.45, 1.16, 4.55, rows, [1.75, 0.7, 0.7, 0.7, 0.75], rowh=0.215, size=7, styles=st)
header(s, 5.25, 0.9, 4.3, "初期投資と回収（百万円）")
inv = [["項目", "金額", "開業時の支払"],
       ["事業費（設計・内装・厨房・FF&E）", "194.0", "94.0"],
       ["　うち 家主立替（月83.3万円×120回）", "100.0", "－"],
       ["保証金（うち38.9は月46.3万円×84回）", "39.0", "0.1"],
       ["契約金（10店舗分のうち1店舗分）", "10.0", "10.0"],
       ["開業準備金", "4.0", "4.0"],
       ["初期投資 計", "247.0", "108.1"]]
table(s, 5.25, 1.16, 4.3, inv, [2.5, 0.8, 1.0], rowh=0.215, size=7, styles={0: "head", 6: "key"})
header(s, 5.25, 2.83, 4.3, "ポイント")
bullets(s, 5.32, 3.12, 4.2, 1.75, [
    ("開業時の現金は約1.1億円：", "内装1億円は家主の立替、保証金は7年分割。初期投資2.47億円のうち開業時に支払うのは約44%"),
    ("3年目のEBITDA 約7,600万円：", f"EBITDA率{yrs[2]['EBITDA'] / yrs[2]['売上高'] * 100:.1f}%。人件費率は34.5%→32.5%に改善"),
    ("ワインはWineBankから：", "飲料比率35%。直輸入ワインで原価率を28.5%まで下げる"),
], size=7.3, gap=1.3)
note(s, "※ 本部費・支払利息・法人税は含まない。減価償却は償却対象208百万円を10年。ワイン・美術品在庫（5,000万円）は初期投資に含めず、棚卸資産として別途。")
NEW["unit"] = s

# ── 5か年事業計画（③ティエリーマルクス事業） ──
FYH = ["FY2027", "FY2028", "FY2029", "FY2030", "FY2031"]
P = {
    "nb": [1, 2, 4, 5, 9], "na": [0, 0, 0, 1, 3],
    "s_b": [414.0, 670.4, 1350.7, 2003.9, 3035.7], "s_a": [0, 0, 0, 499.6, 1210.6],
    "e": [37.4, 65.9, 153.8, 307.6, 546.0],
    "op_b": [16.6, 34.7, 89.8, 154.4, 257.6], "op_a": [0, 0, 0, 60.3, 148.2],
    "ord_x": [16.4, 29.6, 63.8, 176.1, 373.5],
    "bunjo": [0, 0, 0, 1577.7, 3155.4],
    "ord": [16.4, 29.6, 63.8, 1753.8, 3528.9],
}
s = new_slide("5か年事業計画｜ブラッスリー9店＋オーベルジュ3施設",
              "2027年4月 六本木 → 2028年 札幌 → 2029年 大阪・首都圏 → 2030年 名古屋・余市オーベルジュ → 2031〜32年 博多・京都・横浜・仙台・オーベルジュ2施設")
header(s, 0.45, 0.9, 5.75, "事業収支（百万円・年度＝4月〜翌3月）")
rows = [["項目"] + FYH + ["5年累計"]]
def line(lab, key, nd=1, total=True):
    v = P[key]
    return [lab] + [mm(x, nd) if nd else (str(x) if x else "－") for x in v] + ([mm(sum(v), nd)] if total else [""])
rows += [
    ["期末店舗数（ブラッスリー）"] + [str(x) for x in P["nb"]] + [""],
    ["期末施設数（オーベルジュ）"] + [str(x) if x else "－" for x in P["na"]] + [""],
    line("売上高　ブラッスリー", "s_b"),
    line("売上高　オーベルジュ（運営）", "s_a"),
    ["売上高 計（分譲除く）"] + [mm(a + b) for a, b in zip(P["s_b"], P["s_a"])] + [mm(sum(P["s_b"]) + sum(P["s_a"]))],
    line("EBITDA（分譲除く）", "e"),
    line("営業利益　ブラッスリー（本部費後）", "op_b"),
    line("営業利益　オーベルジュ（運営・配当後）", "op_a"),
    line("経常利益（分譲除く）", "ord_x"),
    line("分譲損益（オーベルジュ）", "bunjo"),
    line("経常利益（分譲含む・税引前）", "ord"),
]
table(s, 0.45, 1.16, 5.75, rows, [2.1, 0.6, 0.6, 0.6, 0.6, 0.6, 0.72], rowh=0.25, size=7,
      styles={0: "head", 5: "key", 9: "key", 11: "tan"})
header(s, 6.45, 0.9, 3.1, "計画のポイント")
bullets(s, 6.52, 1.2, 3.0, 3.6, [
    ("出店は1号店の実績を見て段階的に：", "2号店は開業1年半後の2028年10月。家主の分割払いで1店あたりの開業時現金を約1億円に抑える"),
    ("FY2031に売上42億円・EBITDA5.5億円：", "ブラッスリー9店＋オーベルジュ3施設の運営で、分譲を除いた経常的な稼ぐ力"),
    ("オーベルジュの分譲益 3施設で約47億円：", "竣工・引渡し時に一括計上（FY2030 余市、FY2031 2施設）"),
    ("ブラッスリーは借入に頼らず出店：", "家主の分割払いと営業CFで出店。オーベルジュは分譲代金（手付金20%）と建設資金借入（引渡時に返済）"),
], size=7.3, gap=1.3)
note(s, "※ フレンチイノベーティブHD 5か年事業計画（2026年11月29日）の③ティエリーマルクス事業。分譲益にかかる法人税（概算 約14億円）・運転資本は含まない。オーベルジュ2・3施設目の立地・条件は余市と同じで仮置き。")
NEW["plan"] = s

# ── オーベルジュ 余市 ──
s = new_slide("オーベルジュ ティエリーマルクス 余市｜ワイナリーの隣で、温泉と一日十数名の食卓",
              "北海道余市。ワイン産地のただ中に、ヴィラ10棟＋客室10室の20室。宿泊者と外来のためのレストランを持つ")
header(s, 0.45, 0.9, 3.0, "施設の概要")
table(s, 0.45, 1.16, 3.0, [
    ["項目", "内容"],
    ["立地", "北海道余市町（ワイナリー隣接）"],
    ["客室", "ヴィラ10棟（30坪）＋客室10室（20坪）"],
    ["料金", "ヴィラ17.5万円・客室10万円（2名・2食）"],
    ["延床面積", "900坪（客室500・レストラン100・共用300）"],
    ["温泉", "源泉掘削（成功率40〜60%）"],
    ["レストラン", "外来 ランチ30名・ディナー15名／日"],
    ["開業", "2030年7月（夏〜秋の収穫期・冬のスキー需要）"],
], [0.75, 2.25], rowh=0.25, size=6.8, styles={0: "head"}, aligns=["l", "l"])
header(s, 3.65, 0.9, 2.85, "ホテルコンド分譲の仕組み")
flow = [("オーナー様", "客室を購入（坪1,000万円）\nヴィラ3億円・客室2億円", COPPER),
        ("運営会社", "客室を一括で運営し\n宿泊・レストランで収益", TAN),
        ("オーナー様へ配当", "営業利益の1/3 と 販売価格の1%\nの高い方（年1%を最低保証）", COPPER)]
for k, (h, b, c) in enumerate(flow):
    y0 = 1.2 + k * 0.95
    text(s, 3.65, y0, 2.85, 0.24, h, size=8, bold=True, color=WHITE, fill=c, align="c", anchor="m")
    text(s, 3.65, y0 + 0.25, 2.85, 0.48, b.split("\n"), size=7.2, align="c", anchor="m", fill=LIGHT)
    if k < 2:
        ar = nostyle(s.shapes.add_shape(MSO_SHAPE.DOWN_ARROW, E(4.95), E(y0 + 0.75), E(0.25), E(0.18)))
        ar.fill.solid(); ar.fill.fore_color.rgb = rgb(TAN); ar.line.fill.background()
text(s, 3.65, 4.05, 2.85, 0.5, ["オーナー様は年12泊まで利用可能。", "利用しない日は運営会社が販売します。"], size=7, color=GREY, align="c")
header(s, 6.7, 0.9, 2.85, "1施設の収支（百万円）")
table(s, 6.7, 1.16, 2.85, [
    ["項目", "金額"],
    ["総事業費（土地・建設・FF&E・開業前）", "3,122"],
    ["分譲総額（専有500坪×坪1,000万円）", "5,000"],
    ["分譲損益（販売経費6%控除後）", "1,578"],
    ["宿泊売上（稼働60%・満年度）", "583"],
    ["外来レストラン売上", "122"],
    ["オーナー配当（年）", "50"],
    ["運営EBITDA（配当後・年）", "106"],
    ["損益分岐の稼働率", "50%"],
], [2.0, 0.85], rowh=0.25, size=6.8, styles={0: "head", 3: "key", 7: "key"})
text(s, 6.7, 3.48, 2.85, 1.1, [
    [("スケジュール", {"bold": True, "color": COPPER})],
    "2027年10月 土地取得（約2,500坪）",
    "2028年7月　着工・分譲開始（手付金20%）",
    "2030年6月　竣工・引渡し → 7月 開業"], size=7, spacing=1.25)
note(s, "※ 分譲原価は総事業費の全額で保守的に計上。土地代（約2,500坪×坪2万円）は仮置き・要確認。ブランド名称の使用はTBS・ティエリー・マルクス氏と協議のうえ決定。")
NEW["yoichi"] = s

# ── オーベルジュ 3施設と資金 ──
s = new_slide("オーベルジュ3施設の展開と資金｜開発パートナーとご一緒に",
              "余市と同じモデルを、軽井沢or熱海・京都or箱根へ。分譲代金で開発資金を回収し、運営で毎年の収益を積み上げる")
header(s, 0.45, 0.9, 5.2, "3施設の計画（百万円）")
table(s, 0.45, 1.16, 5.2, [
    ["施設", "開業", "総事業費", "分譲総額", "分譲損益", "運営EBITDA（年）"],
    ["余市", "2030年7月", "3,122", "5,000", "1,578", "106"],
    ["軽井沢 or 熱海", "2031年7月", "3,122", "5,000", "1,578", "106"],
    ["京都 or 箱根", "2032年3月", "3,122", "5,000", "1,578", "106"],
    ["3施設 計", "", "9,367", "15,000", "4,733", "318"],
], [1.2, 0.8, 0.8, 0.8, 0.8, 1.0], rowh=0.27, size=7.2, styles={0: "head", 4: "key"})
header(s, 0.45, 2.7, 5.2, "開発資金の流れ（1施設）")
steps = [("土地取得", "約0.5億円"), ("建設・FF&E・開業前", "約30.7億円\n（工期24か月）"), ("分譲代金", "手付金10億円\n＋残金40億円"), ("運営", "EBITDA\n年1.06億円")]
for k, (h, b) in enumerate(steps):
    x0 = 0.45 + k * 1.33
    text(s, x0, 3.0, 1.2, 0.24, h, size=7.5, bold=True, color=WHITE, fill=COPPER if k % 2 == 0 else TAN, align="c", anchor="m")
    text(s, x0, 3.26, 1.2, 0.5, b.split("\n"), size=7, align="c", anchor="m", fill=LIGHT)
    if k < 3:
        ar = nostyle(s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, E(x0 + 1.21), E(3.32), E(0.11), E(0.16)))
        ar.fill.solid(); ar.fill.fore_color.rgb = rgb(TAN); ar.line.fill.background()
text(s, 0.45, 3.9, 5.2, 0.9, [
    "・建設資金は各支出の65%を借入（引渡し時に分譲代金で一括返済）、残りを手付金と開発資金でまかなう想定",
    "・3施設の開発が2028〜2032年に重なるため、開発資金のパートナー（エクイティ）を募る方針",
    "・分譲が進めば開発資金は引渡し時に回収。運営は配当後も1施設あたり年1億円のEBITDA"], size=7, spacing=1.3)
header(s, 5.9, 0.9, 3.65, "今後ご一緒できること（ご提案）")
text(s, 5.9, 1.16, 3.65, 3.65, [
    [("1．ブラッスリー", {"bold": True, "color": COPPER, "size": 8.5})],
    "六本木の開業に向けた進捗のご報告と、2号店以降の出店（札幌・大阪・首都圏）へのご意見・ご紹介",
    "",
    [("2．オーベルジュの開発パートナー", {"bold": True, "color": COPPER, "size": 8.5})],
    "余市を第1号とするホテルコンド分譲・3施設の開発に、開発資金のパートナーとしてご一緒いただけないか",
    "",
    [("3．オーナー様のご紹介", {"bold": True, "color": COPPER, "size": 8.5})],
    "ヴィラ（3億円）・客室（2億円）の購入をご検討いただける方のご紹介",
], size=7.5, spacing=1.3, fill=LIGHT, inset=0.12)
note(s, "※ 2・3施設目の総事業費・分譲単価・料金は余市と同じで仮置き（立地確定後に見直し）。開発資金の調達スキームは検討中。")
NEW["auberge3"] = s

# ── 資金調達と株主構成 ──
s = new_slide("資金調達と株主構成｜開業資金のめど",
              "株式会社Brasserie Thierry Marx（2027年2月末の予定）　｜　外部投資家 7,632万円＋WineBankグループ 7,102万円")
header(s, 0.45, 0.9, 4.6, "ラウンドの経過（万円）")
table(s, 0.45, 1.16, 4.6, [
    ["時期", "出資者", "株数", "金額"],
    ["2026年10月", "WineBankグループ（設立・P3）", "1,850", "5,602"],
    ["2026年11月", "Land＆Company様", "134", "2,010"],
    ["2026年12月1日", "個人投資家 2名", "132", "2,112"],
    ["2026年12月15日", "個人投資家 4名（代表 中野を含む）", "234", "3,510"],
    ["2027年2月", "WineBankグループ（P3 追加）", "150", "1,500"],
    ["合計", "", "2,500", "14,734"],
], [1.05, 2.15, 0.6, 0.8], rowh=0.27, size=7.2, styles={0: "head", 6: "key"}, aligns=["l", "l", "r", "r"])
header(s, 5.3, 0.9, 4.25, "株主構成（2027年2月末の予定）")
table(s, 5.3, 1.16, 4.25, [
    ["株主", "株数", "比率"],
    ["WineBankグループ", "2,000", "80.0%"],
    ["Land＆Company様", "134", "5.4%"],
    ["個人投資家 6名", "366", "14.6%"],
    ["合計", "2,500", "100.0%"],
], [2.45, 0.9, 0.9], rowh=0.27, size=7.2, styles={0: "head", 4: "key"})
header(s, 5.3, 2.7, 4.25, "開業までの資金")
bullets(s, 5.37, 3.0, 4.15, 1.8, [
    ("開業時（2027年4月）に必要な現金：", "事業費の自己負担約9,200万円、ワイン・美術品5,000万円、開業前の人件費・準備費など"),
    ("ワインの支払：", "WineBankグループからの仕入のため、開業後の分割など支払条件を調整できる"),
    ("残りの手当て：", "日本政策金融公庫などの創業融資と、厨房機器のリースを組み合わせる方針"),
], size=7.2, gap=1.3)
note(s, "※ 2026年12月15日のラウンドは1名の払込が未確定。WineBankグループの10月分は立替経費のDES（3,602万円）を含み、設立時の資本金10万円を除く。株数・金額は総数引受契約にもとづく。")
NEW["cap"] = s

# ════════════ 並べ替え・削除 ════════════
sldIdLst = prs.slides._sldIdLst
ids = list(sldIdLst)
old = {i + 1: ids[i] for i in range(len(slides0))}
newid = {k: v for k, v in zip(NEW.keys(), ids[len(slides0):])}
ORDER = [old[1], newid["self"], newid["wb"], old[2], old[3], old[4], old[5], old[6], old[7], old[8],
         old[9], old[10], old[11], old[12], newid["road"], newid["unit"], newid["plan"], newid["yoichi"],
         newid["auberge3"], newid["cap"], old[18]]
DROP = [old[i] for i in (13, 14, 15, 16, 17)]
for el in list(sldIdLst):
    sldIdLst.remove(el)
for el in ORDER:
    sldIdLst.append(el)
for el in DROP:
    rId = el.get(qn("r:id"))
    prs.part.drop_rel(rId)

prs.save(OUT)
print("saved", OUT, len(ORDER), "slides")
