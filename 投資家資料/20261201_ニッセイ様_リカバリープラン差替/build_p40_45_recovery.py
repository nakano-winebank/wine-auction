# -*- coding: utf-8 -*-
"""会社紹介（投資家様）p.40〜45 の差し替え：カンテサンス → リカバリープラン（2026/12/1 ニッセイ・キャピタル様MTG用）
同じ構成（p.40 対象の紹介／p.41 スキームと資金計画／p.42 今回のラウンド／p.43 5か年計画／p.44 ロードマップ／p.45 まとめ）で、
WineBank＋ティエリーマルクス（アピシウス株主の持分81.3%を株式交付で取得）＋ワイナート（日本ワインEC）＋新CLUB＋オーベルジュの企画・マネジメントフィー。
数値は ../20261127_新戦略_ワイナート・CLUB・TM/model_v2.py（3案比較の③と同じ）。
使い方: python3 build_p40_45_recovery.py <会社案内テンプレートpptx> <出力pptx>"""
import os, sys
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_LABEL_POSITION
HERE = os.path.dirname(os.path.abspath(__file__))
NEW = os.path.join(HERE, "..", "20261127_新戦略_ワイナート・CLUB・TM")
SIMPLE = os.path.join(HERE, "..", "20261115_シンプル版_WineBank＋カンテサンス")
sys.path.insert(0, NEW)
TPL, OUT = sys.argv[1], sys.argv[2]
import model_v2 as V
import build_upside as U

src = open(os.path.join(SIMPLE, "build_slides_simple.py"), encoding="utf-8").read()
argv0 = sys.argv; sys.argv = ["x", TPL, os.path.join(SIMPLE, "model_simple.json"), OUT]
exec(src[:src.index("\nNY = 5")]); sys.argv = argv0

NY = 5
SN = V.SN
YL = ["2026年度\n（予算）", "2027年度", "2028年度", "2029年度", "2030年度"]
N = V.N5
EC = [210.60, 232.53, 242.95, 253.90, 265.40]
TECH = [212.96 + 500, 275.00 + 675, 314.96 + 990, 366.57 + 1335, 415.05 + 1775]

def chart_font(ch):
    cs = ch._chartSpace
    for el in list(cs.iter(A + "defRPr")) + list(cs.iter(A + "rPr")):
        for tag in ("latin", "ea", "cs"):
            f_ = el.find(A + tag)
            if f_ is None:
                f_ = etree.SubElement(el, A + tag)
            f_.set("typeface", F)

# ═══════════ p.40 ティエリーマルクスとワイナート ═══════════
s = new_slide("リカバリープランの2つの柱：ティエリーマルクスとワイナート",
              "属人性が低く仕組みで伸ばせるブランド業態と、ワイン好きに直接届くメディアを、WineBankの直営で", band_size=11.5)
LX, LW = 0.40, 2.78
def head(x, y, w, text):
    tb(s, x, y, w, 0.20, text, size=9, bold=True, color=NAVY2)
head(LX, 1.20, LW, "ブラッスリー ティエリーマルクス 1号店")
b = rect(s, LX, 1.42, LW, 1.55, fill=CARD)
tb(s, LX + 0.12, 1.48, LW - 0.20, 1.45,
   [[("東京ミッドタウン（六本木）・2027年4月開業", {"b": True, "c": COPPER, "sz": 8})],
    [("55.5坪・123席（テラス含む）・年363日営業", {})],
    [("満年度の売上 六本木4.6億円・地方店3.0億円", {"b": True})],
    [("昼4千円・夜1.5万円。朝食からディナー、カフェまで", {})],
    [("内装・保証金は家主の分割払い（1店1.39億円）で、開業時の現金を抑える", {})],
    [("出店は1号店の実績を見て判断する段階制", {})]], size=7.2, color=NAVY, space=1.2)
head(LX, 3.07, LW, "ワイナート（2027年3月 事業承継）")
b = rect(s, LX, 3.29, LW, 1.50, fill=CARD)
tb(s, LX + 0.12, 3.35, LW - 0.20, 1.40,
   [[("ワイン専門誌（季刊）とWebメディア", {"b": True, "c": COPPER, "sz": 8})],
    [("季刊誌6,000部・定期購読 約1,100人（50〜60代）", {})],
    [("Web 60記事・月4万PV・WineBankへの送客 月2,400件", {})],
    [("日本ワインコンクールを通じて生産者から直接仕入れ、日本ワインEC（将来は輸出も）", {})],
    [("承継対価150万円。1年目▲1,080万円→2年目±0", {"b": True})]], size=7.2, color=NAVY, space=1.2)

CX, CW = 3.40, 3.30
head(CX, 1.20, CW, "ブラッスリーの売上高と営業利益（億円）")
cd = CategoryChartData()
cd.categories = ["27/9期", "28/9期", "29/9期", "30/9期", "31/9期"]
cd.add_series("売上高", [round(v / 100) for v in SN["tm_r"]]); cd.add_series("営業利益", [round(v / 100, 1) for v in SN["tm_o"]])
ch = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, I(CX), I(1.40), I(CW), I(2.25), cd).chart
ch.has_legend = True; ch.legend.position = XL_LEGEND_POSITION.TOP; ch.legend.include_in_layout = False
ch.legend.font.size = Pt(7); ch.font.size = Pt(7); ch.font.name = F
va = ch.value_axis; va.visible = False; va.has_major_gridlines = False; va.minimum_scale = 0
ch.category_axis.tick_labels.font.size = Pt(7); ch.category_axis.has_major_gridlines = False
pl = ch.plots[0]; pl.gap_width = 60; pl.overlap = -10
for ser, col, nf in zip(pl.series, (NAVY2, COPPER), ('0', '0.0')):
    ser.format.fill.solid(); ser.format.fill.fore_color.rgb = RGBColor.from_string(col)
    ser.data_labels.show_value = True; ser.data_labels.number_format = nf; ser.data_labels.number_format_is_linked = False
    ser.data_labels.font.size = Pt(6.5); ser.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
chart_font(ch)
by = 3.72
for i, (lab, big, sub) in enumerate([("店舗数（27/9期→31/9期）", f"1→{V.STORES[2031]:.0f}店", "2032年3月に9店"),
                                       ("31/9期の売上高", f"{SN['tm_r'][4]/100:.0f}億円", f"営業利益 {SN['tm_o'][4]/100:.1f}億円")]):
    bx = CX + i * (CW / 2 + 0.03); bw = CW / 2 - 0.03
    rect(s, bx, by, bw, 0.72, fill="F4F1EE")
    tb(s, bx + 0.05, by + 0.04, bw - 0.1, 0.66, [[(lab, {"sz": 6.5, "c": GREY})],
                                              [(big, {"sz": 15, "b": True, "c": COPPER if i else NAVY2})],
                                              [(sub, {"sz": 6.5, "c": BLACK})]], align=PP_ALIGN.CENTER)
tb(s, CX, 4.50, CW, 0.55, "六本木 → 札幌（2028年10月）→ 大阪・首都圏（2029年）→ 年2店ペースで9店。地方店は客単価・稼働率をひらまつ水準（同面積で1店約2.7億円）に置き、"
   f"面積を約1.1倍（136席）にして3.0億円。本部費控除後の営業利益率は約{SN['tm_o'][4]/SN['tm_r'][4]*100:.0f}%（31/9期）。出店地は1号店以外は仮置き。売上高は1億円単位、営業利益は0.1億円単位。", size=6, color=GREY, space=1.1)

RX, RW = 6.90, 2.70
IMG = os.path.join(HERE, "img")
head(RX, 1.20, RW, "ブラッスリー ティエリーマルクス")
s.shapes.add_picture(os.path.join(IMG, "tm_brasserie.jpg"), I(RX), I(1.42), I(RW), I(RW / 1.6))
tb(s, RX, 1.42 + RW / 1.6 + 0.03, RW, 0.16, "料理とワインを、朝からディナーまで（イメージ）", size=6, color=GREY)
head(RX, 3.32, RW, "ワイナート（ワイン専門誌）")
s.shapes.add_picture(os.path.join(IMG, "winart_spreads.jpg"), I(RX), I(3.54), I(RW), I(RW * 642 / 1822))
tb(s, RX, 3.54 + RW * 642 / 1822 + 0.03, RW, 0.16, "誌面の例（媒体資料より）", size=6, color=GREY)
tb(s, 0.40, 5.12, 6.3, 0.14, "出所：ブラッスリーはティエリーマルクス事業 5か年事業計画（2026/12/4 地方店版、3月決算をWineBank決算期に月割りで組替え）。ワイナートは5か年事業計画（2026/12/4）。",
   size=5.5, color=GREY)
s.notes_slide.notes_text_frame.text = "2026/12/1 リカバリープラン（12/5 TM地方店版・ワイナートFIX版に更新）：p.40「カンテサンスとは」の差し替え。"

# ═══════════ p.41 取得のスキームと資金計画 ═══════════
s = new_slide("ティエリーマルクス・ワイナートの取得スキームと資金計画",
              "ティエリーマルクスは株式交付で81.3%を取得し、今回の現金の増資は出店資金に充てる", band_size=11.5)
tb(s, 0.40, 1.22, 5.70, 0.20, "取得と資金の出し手", size=9, bold=True, color=NAVY2)
rows = [["時期", "内容・金額", "資金の出し手"],
        ["2027年3月まで\n（ティエリーマルクス）", f"運営会社のアピシウス株主の持分\n81.3%を取得（{V.BUY:.2f}億円）",
         f"WineBank株式の割当（株式交付）{V.XCH_SH}株\n現金の支出なし"],
        ["2027年3月\n（ワイナート）", "事業譲受\n（対価150万円）", "手元資金"],
        ["2027年3月末\n（今回の増資）", f"現金{V.RAISE:.1f}億円\n（{V.CASH_SH}株）", "新規投資家様。ティエリーマルクスの出店資金と\nCLUB・ワイナートの立上げに充てる"],
        ["2027年4月〜\n（出店・9店）", "1店 約2.4億円\n（内装・保証金・開業費）", "家主の分割払い（1店1.39億円）\n＋運営会社の資金・営業キャッシュフロー"],
        ["2029年〜\n（オーベルジュ）", "企画・マネジメントフィー\n1施設1億円", "開発資金は投資家にお願いする。\nWineBankの投下資本・借入はなし"]]
styles = {}
for i in range(1, 6):
    styles[(i, 0)] = dict(bold=True, color=NAVY2, fill=CARD, align=PP_ALIGN.LEFT, size=7.0)
    styles[(i, 1)] = dict(bold=True, color=COPPER, align=PP_ALIGN.CENTER, size=7.4)
    styles[(i, 2)] = dict(align=PP_ALIGN.LEFT, size=7.0)
table(s, 0.40, 1.44, [1.45, 1.85, 2.40], [0.26] + [0.38] * 5, rows, size=7.2, styles=styles)

tb(s, 6.30, 1.22, 3.30, 0.20, "ティエリーマルクス運営会社の株主構成", size=9, bold=True, color=NAVY2)
rows = [["", "持分", "交換"],
        ["アピシウス株主", f"{V.TM_OWN*100:.1f}%", "株式交付で\nWineBankへ"],
        ["外部株主", f"{(1-V.TM_OWN)*100:.1f}%", "義務なし\n（残る前提）"],
        ["WineBankの持分", f"{V.TM_OWN*100:.1f}%", "連結子会社"]]
styles = {(i, 0): dict(bold=True, color=NAVY2, fill=CARD, align=PP_ALIGN.LEFT, size=7.3) for i in range(1, 4)}
for i in range(1, 4):
    for j in (1, 2):
        styles[(i, j)] = dict(align=PP_ALIGN.CENTER, bold=i == 3, color=COPPER if i == 3 else NAVY,
                              fill=BEIGE if i == 3 else WHITE, size=10 if (i == 3 and j == 1) else 7.3)
table(s, 6.30, 1.44, [1.30, 0.90, 1.10], [0.26, 0.40, 0.40, 0.46], rows, size=7.5, styles=styles)
tb(s, 6.30, 3.02, 3.30, 0.40, "外部株主は既に投資が決まっており、交換の義務はない。計画は外部株主が残る前提（TMの利益の18.7%は少数株主）で作成。",
   size=6.3, color=GREY, space=1.15)

facts = [("ミシュラン累計7つ星のブランド", "ティエリー・マルクス氏はパリで2つ星を獲得したシェフ。TBS社とのブランド使用契約（全店共通）はWineBankが締結済み"),
         ("属人性が低く、仕組みで伸ばせる", "標準化された業態・メニュー・本部の仕組みで出店する。シェフ本人が厨房に立つ前提ではない。カギは良い物件"),
         ("ワインの出口になる", "飲料は売上の約37%。9店でワイン売上は年約6億円。WineBankの直輸入とCLUB・ワインマイルの使い先に"),
         ("ワイン好きに直接届く", "ワイナートの読者は最初から「ワインにお金を使う人」。日本ワインECで、生産者と読者を直接つなぐ")]
tb(s, 0.40, 3.66, 9.20, 0.20, "この2つを選ぶ理由", size=9, bold=True, color=NAVY2)
for k, (h1, body) in enumerate(facts):
    x = 0.40 + k * 2.32; w = 2.24
    rect(s, x, 3.88, w, 0.80, fill=WHITE, line=LINE); rect(s, x, 3.88, 0.05, 0.80, fill=COPPER)
    tb(s, x + 0.12, 3.92, w - 0.17, 0.74, [[(h1, {"sz": 8.5, "b": True, "c": NAVY2})], [(body, {"sz": 6.6, "c": BLACK})]], space=1.12)
tb(s, 0.40, 4.76, 9.20, 0.40,
   "ティエリーマルクスの出店費用は事業収支統合モデル（2026/10）の初期投資（内装1.94億円・保証金0.39億円・開業費等）。"
   "株式交付の対価は、アピシウス株主の取得価格を基に算定（1株10万〜15万円）。取得の手続き（株式交付・現物出資）は弁護士・税理士と確定する。",
   size=6.2, color=GREY, space=1.15)
s.notes_slide.notes_text_frame.text = "2026/12/1 リカバリープラン（12/5 TM地方店版・ワイナートFIX版に更新）：p.41「カンテサンス取得のスキームと資金計画」の差し替え。"

# ═══════════ p.42 今回のラウンドの考え方 ═══════════
s = new_slide("今回のラウンドの考え方",
              f"プレバリュー{V.PRE:.1f}億円（1株{V.PX}万円）を目線に、ご相談させてください", band_size=12)
BOX = [("WineBank単体", f"{V.WB_PRE:.1f}", "前回（2026年1月）のポストバリューと同じ評価", CARD, NAVY2),
       ("ティエリーマルクス持分", f"{V.PRE - V.WB_PRE:.1f}", f"持分81.3%の評価{V.TM_V:.1f}〜{V.TM_V_LAST:.1f}億円から取得対価{V.BUY:.2f}億円を控除", CARD, NAVY2),
       ("プレバリュー（目線）", f"{V.PRE:.1f}", f"1株{V.PX}万円（前回45万円の{V.PX/45:.2f}倍）", BEIGE, COPPER)]
for k, (lab, val, sub, fill, fc) in enumerate(BOX):
    x = 0.40 + k * 3.18
    rect(s, x, 1.22, 2.84, 0.74, fill=fill, line=COPPER if k == 2 else None, lw=1.25)
    tb(s, x + 0.15, 1.27, 1.50, 0.20, lab, size=8, bold=True, color=NAVY2)
    tb(s, x + 0.15, 1.46, 2.60, 0.30, [[(val, {"sz": 18, "b": True, "c": fc}), (" 億円", {"sz": 8, "b": True, "c": NAVY2})]])
    tb(s, x + 1.40, 1.52, 1.40, 0.40, sub, size=6.1, color=GREY, space=1.1)
    if k < 2:
        tb(s, x + 2.84, 1.40, 0.34, 0.36, "＋" if k == 0 else "＝", size=14, bold=True, color=COPPER, align=PP_ALIGN.CENTER,
           anchor=MSO_ANCHOR.MIDDLE)
ni = SN["ni"][4] / 100
rows = [["", "現金の増資（新規投資家様）", "株式交付（アピシウス株主）"],
        [f"発行株数（1株{V.PX}万円）", f"{V.CASH_SH:,}株（{V.RAISE:.1f}億円）", f"{V.XCH_SH:,}株（{V.BUY:.2f}億円）"],
        ["ポストバリュー", f"{V.POST:.1f}億円（{V.TOT_SH:,}株、潜在株込み）", "同左"],
        ["今回の投資家様の持株比率（潜在株込み）", pct(V.CASH_SH / V.TOT_SH), pct(V.XCH_SH / V.TOT_SH)],
        ["資金の使い道／取得するもの", "ティエリーマルクスの出店資金\nCLUB・ワイナートの立上げ", "ティエリーマルクス運営会社の\n持分81.3%（連結子会社に）"],
        ["2030年度 当期純利益（WineBank帰属、目安）", f"{ni:.1f}億円", "同左"],
        ["上場時の時価総額（PER15／20／25倍）", "／".join(f"{ni * p:.0f}" for p in (15, 20, 25)) + "億円", "同左"],
        ["投資倍率（PER20倍で上場した場合）", f"{N['mult']:.1f}倍（IRR 約{N['irr']*100:.0f}%）", "―"]]
styles = {(i, 0): dict(bold=True, color=NAVY2, fill=CARD, align=PP_ALIGN.LEFT) for i in range(1, 8)}
for i in range(1, 8):
    for j in (1, 2):
        styles[(i, j)] = dict(align=PP_ALIGN.CENTER)
for j in (1, 2):
    styles[(4, j)] = dict(align=PP_ALIGN.CENTER, size=6.5)
    styles[(7, j)] = dict(align=PP_ALIGN.CENTER, bold=True, color=COPPER, fill=BEIGE, size=8)
styles[(7, 0)] = dict(bold=True, color=NAVY2, fill=BEIGE, align=PP_ALIGN.LEFT)
table(s, 0.40, 2.06, [3.40, 2.90, 2.90], [0.22] + [0.22] * 3 + [0.34] + [0.22] * 3, rows, size=7.0, styles=styles)
tb(s, 0.40, 4.11, 9.20, 0.40,
   f"当期純利益（目安）は、連結の経常利益（家主の分割払いの金利3%を控除）×(1−34%)から、ティエリーマルクスの外部株主分（18.7%）を控除。"
   f"上場時の希薄化は含まない概算。PERは仮置き。プレの根拠：ティエリーマルクス持分81.3%の評価は、2031年度EBITDA {V.TM_EBITDA31:.2f}億円×5倍"
   f"−家主の分割払い残{V.INST_31:.1f}億円＋保証金{V.DEPOSIT:.1f}億円−追加借入{V.ADD_DEBT:.1f}億円を年25%・5年で割り戻した{V.TM_V:.1f}億円〜直近の第三者価格16万円ベースの{V.TM_V_LAST:.1f}億円。",
   size=5.9, color=GREY, space=1.1)
callout(s, 0.40, 4.54, 4.50, 0.64, "借入なしで、出店ごとに段階的に投資",
        "現金の増資は1.5億円に絞る。ティエリーマルクスの持分はWineBank株式で取得し、現金は出店に使う。")
callout(s, 5.10, 4.54, 4.50, 0.64, "EXITの考え方",
        "2030年度の実績でのIPOを基本に、M&Aも視野に入れる。評価額と調達額は、投資家様のお考えを伺って調整したい。")
s.notes_slide.notes_text_frame.text = "2026/12/1 リカバリープラン（12/5 TM地方店版・ワイナートFIX版に更新）：p.42「今回のラウンドの考え方」の差し替え。"

# ═══════════ p.43 リカバリープランの5か年計画 ═══════════
s = new_slide("リカバリープランの5か年計画",
              f"TM・ワイナート・新CLUBを加え、連結売上 {oku(SN['rev'][0], 0)}→{oku(SN['rev'][4], 0)}億円、"
              f"営業利益 {oku(SN['op'][0])}→{oku(SN['op'][4])}億円（2026→2030年度）", band_size=11.5)
tb(s, 0.30, 1.19, 4.30, 0.18, "株主：中野邦人／マネーフォワードVP（HIRAC FUND）／PrivateBANK／ベクトル／寺田倉庫 ほか", size=6.3, color=GREY)
wb = rect(s, 0.30, 1.40, 4.30, 0.46, fill=NAVY2)
boxtext(wb, [[("株式会社WineBank", {"sz": 11, "b": True})],
             [("知る・読む → 消費・飲む ⇔ 保管・投資 を一社で", {"sz": 6.5, "c": SAND})]], space=1.05)
b = rect(s, 0.30, 1.92, 4.30, 0.62, fill=CARD, line=LINE)
boxtext(b, [[("WineBank 3か年予算（2026〜2028年度）", {"sz": 7.5, "b": True, "c": NAVY2})],
            [(f"売上高 {oku(SN['wb_r'][0])}→{oku(SN['wb_r'][1])}→{oku(SN['wb_r'][2])}億円", {"sz": 9, "b": True, "c": COPPER}),
             (f"　営業利益 {SN['wb_o'][0]/100:.2f}→{SN['wb_o'][1]/100:.2f}→{SN['wb_o'][2]/100:.2f}億円", {"sz": 9, "b": True, "c": COPPER})]],
        space=1.15, margin=0.05)
line(s, 2.45, 2.54, 2.45, 2.70, color=GREY)
spc = rect(s, 0.30, 2.70, 4.30, 0.50, fill=COPPER)
boxtext(spc, [[("ティエリーマルクスの持分", {"sz": 7, "c": WHITE}), (f"　WineBank {V.TM_OWN*100:.1f}%（株式交付で取得）", {"sz": 8, "b": True})],
              [("外部株主18.7%は残る前提。ワイナートは事業譲受、新CLUBはWineBankの事業", {"sz": 6.3, "c": WHITE})]], space=1.1)
line(s, 2.45, 3.20, 2.45, 3.36, color=GREY)
qb = rect(s, 0.30, 3.36, 4.30, 0.62, fill=BEIGE, line=COPPER, lw=1.25)
boxtext(qb, [[("ティエリーマルクス（株式会社Brasserie Thierry Marx）", {"sz": 9, "b": True, "c": NAVY2})],
             [("2027年4月 東京ミッドタウン六本木で1号店。2032年3月に9店", {"sz": 6.8, "c": NAVY})],
             [(f"2030年度 売上 {SN['tm_r'][4]/100:.1f}億円・営業利益 {SN['tm_o'][4]/100:.1f}億円、借入なし（家主の分割払い）", {"sz": 6.8, "b": True, "c": COPPER})]],
        space=1.1)
nb = rect(s, 0.30, 4.08, 4.30, 0.42, fill=CARD)
boxtext(nb, [[("アピシウス", {"b": True, "c": NAVY2}), ("は本計画に含めていません（将来の合流はAppendix）。", {})],
             [("オーベルジュは企画・マネジメントフィーのみ計上し、開発資金は投資家。", {})]],
        size=6.5, color=NAVY, align=PP_ALIGN.LEFT, space=1.15, margin=0.10)
tb(s, 4.75, 1.19, 4.95, 0.18, "5か年計画（億円）", size=8.5, bold=True, color=NAVY2)
rows = [["事業", "", *YL],
        ["WineBank", "売上高", *[oku(v) for v in SN["wb_r"]]],
        ["", "営業利益", *[oku(v) for v in SN["wb_o"]]],
        ["ティエリー\nマルクス", "売上高", *[oku(v) for v in SN["tm_r"]]],
        ["", "営業利益", *[oku(v) for v in SN["tm_o"]]],
        ["ワイナート・\n新CLUB他", "売上高", *[oku(SN["wi_r"][i] + SN["cl_r"][i] + SN["af_r"][i]) for i in range(NY)]],
        ["", "営業利益", *[(lambda v: "0.0" if abs(v) < 5 else oku(v))(SN["wi_o"][i] + SN["cl_o"][i] + SN["af_o"][i] + SN["syn"][i]) for i in range(NY)]],
        ["連結売上高", "", *[oku(v) for v in SN["rev"]]],
        ["連結営業利益", "", *[oku(v) for v in SN["op"]]],
        ["営業利益率", "", *[pct(SN["op"][i] / SN["rev"][i]) for i in range(NY)]],
        ["当期純利益（WineBank帰属）", "", *[oku(v) for v in SN["ni"]]]]
merges = [(0, 0, 0, 1), (1, 0, 2, 0), (3, 0, 4, 0), (5, 0, 6, 0)] + [(i, 0, i, 1) for i in range(7, 11)]
styles = {(i, 0): dict(bold=True, color=NAVY2, align=PP_ALIGN.LEFT, size=7.0) for i in (1, 3, 5)}
for i in range(1, 7):
    styles[(i, 1)] = dict(align=PP_ALIGN.CENTER, size=6.5, color=GREY)
for i in (2, 4, 6):
    styles[(i, None)] = dict(fill=CARD)
    styles[(i, 1)] = dict(fill=CARD, align=PP_ALIGN.CENTER, size=6.5, color=GREY)
    for j in range(2, 7):
        styles[(i, j)] = dict(fill=CARD, color=COPPER, bold=True)
for i in (1, 2):
    for j in (5, 6):
        styles[(i, j)] = dict(fill=CARD, color=GREY, bold=True) if i == 2 else dict(color=GREY)
for i in (7, 8):
    styles[(i, None)] = dict(fill=NAVY2, color=WHITE, bold=True)
    styles[(i, 0)] = dict(fill=NAVY2, color=WHITE, bold=True, align=PP_ALIGN.LEFT)
styles[(9, None)] = dict(color=GREY, size=6.8); styles[(9, 0)] = dict(color=GREY, size=6.8, align=PP_ALIGN.LEFT)
styles[(10, None)] = dict(fill=BEIGE, bold=True); styles[(10, 0)] = dict(fill=BEIGE, bold=True, align=PP_ALIGN.LEFT, size=6.8, color=NAVY2)
table(s, 4.75, 1.40, [1.00, 0.50, 0.68, 0.68, 0.68, 0.68, 0.68],
      [0.30] + [0.235] * 6 + [0.25, 0.25, 0.20, 0.25], rows, size=7.4, merges=merges, styles=styles)
d_all = SN["rev"][4] - SN["rev"][0]
tb(s, 4.75, 4.12, 4.90, 0.36,
   f"売上の増加{oku(d_all)}億円の内訳：WineBank +{oku(SN['wb_r'][4]-SN['wb_r'][0])}億円、ティエリーマルクスの出店 +{oku(SN['tm_r'][4]-SN['tm_r'][0])}億円、"
   f"ワイナート・新CLUB・オーベルジュのフィー +{oku(d_all-(SN['wb_r'][4]-SN['wb_r'][0])-(SN['tm_r'][4]-SN['tm_r'][0]))}億円。買収は織り込んでいない。",
   size=6.8, color=NAVY, space=1.15)
tb(s, 0.30, 4.66, 9.40, 0.56,
   [[("年度＝WineBank決算期（10月〜翌9月）。2026年度＝2027年9月期の予算。", {"b": True}),
     ("WineBankは2026〜2028年度が3か年予算（戸髙 5か年月次計画v2.8）。2029・2030年度（灰色）は予算期間の伸びで延長した仮置き。"
      "ティエリーマルクスは3月決算を月割りで組替え。", {})],
    [("「ワイナート・新CLUB他」の営業利益は、ワイナート（日本ワインEC含む）・新CLUB・オーベルジュの企画・マネジメントフィー（2028年度から1施設1億円）・"
      "直営のシナジー（本部の共通化・直輸入ワイン）の合計。当期純利益は、ティエリーマルクスの外部株主分（18.7%）を控除後。", {})]],
   size=5.9, color=GREY, space=1.1)
s.notes_slide.notes_text_frame.text = "2026/12/1 リカバリープラン（12/5 TM地方店版・ワイナートFIX版に更新）：p.43「カンテサンスのグループ入りと5か年計画」の差し替え。数値は 3案比較の③と一致。"

# ═══════════ p.44 中長期ロードマップ ═══════════
s = new_slide("中長期ロードマップ",
              f"ティエリーマルクス・ワイナートで、売上{oku(SN['rev'][4], 0)}億円・営業利益{oku(SN['op'][4], 0)}億円（2030年度）へ。IPOを見据えて体制を整備",
              band_size=11.5)
XS = [0.35 + k * 1.87 for k in range(NY)]
WW = 1.75
YT = ["2026年度（予算）", "2027年度", "2028年度", "2029年度", "2030年度"]
YP = ["2026/10〜2027/9", "2027/10〜2028/9", "2028/10〜2029/9", "2029/10〜2030/9", "2030/10〜2031/9"]
MS = [[("ワイナート承継（2027年3月）\nTM六本木1号店（4月）", 1), ("WineBank Auction\nWEBで常設化", 0), ("ワインマイル 開始", 0)],
      [("日本ワインコンクール\n日本ワインEC 開始", 1), ("新CLUB 提携8店・会員450人", 0), ("ワインマイル本格展開", 0)],
      [("TM札幌（2028年10月）\n大阪（2029年7月）", 1), ("オーベルジュ1施設目\n企画・マネジメント", 1), ("新CLUB 会員900人超", 0)],
      [("TM首都圏（2029年12月）", 1), ("オーベルジュ2施設目", 1), ("ワインマイル 預かり資産4億円", 0)],
      [("TM名古屋・博多ほか\n2032年3月に9店体制", 1), ("オーベルジュ3施設目", 1), ("IPOへ", 0)]]
PH = ["PhaseⅠ", "PhaseⅠ", "PhaseⅡ", "PhaseⅡ", "PhaseⅢ"]
rect(s, 0.35, 1.20, 9.23, 0.26, fill=BEIGE)
for k, x in enumerate(XS):
    tb(s, x, 1.24, WW, 0.20, f"成長戦略 {PH[k]}", size=7.3, bold=True, color=COPPER, align=PP_ALIGN.CENTER)
    h = rect(s, x, 1.52, WW, 0.40, fill=NAVY2)
    boxtext(h, [[(YT[k], {"sz": 9.5, "b": True})], [(YP[k], {"sz": 6.3, "c": SAND})]], space=1.0)
    rect(s, x, 1.96, WW, 1.50, fill=CARD)
    tb(s, x + 0.10, 2.01, WW - 0.20, 0.16, "連結売上高", size=6.5, color=GREY)
    tb(s, x + 0.10, 2.15, WW - 0.20, 0.34, [[(oku(SN["rev"][k]), {"sz": 18, "b": True, "c": COPPER}), (" 億円", {"sz": 8, "b": True, "c": NAVY2})]])
    tb(s, x + 0.10, 2.52, WW - 0.20, 0.16, "連結営業利益", size=6.5, color=GREY)
    tb(s, x + 0.10, 2.65, WW - 0.20, 0.26,
       [[(oku(SN["op"][k]), {"sz": 13, "b": True, "c": NAVY2}), (" 億円", {"sz": 7.5, "b": True, "c": NAVY2}),
         (f"（{pct(SN['op'][k] / SN['rev'][k])}）", {"sz": 6.5, "c": GREY})]])
    tb(s, x + 0.10, 2.98, WW - 0.20, 0.42,
       [[("当期純利益（WineBank帰属）", {"sz": 6.3, "c": GREY})],
        [(oku(SN["ni"][k]), {"sz": 9.5, "b": True, "c": COPPER}), (" 億円", {"sz": 6.5, "b": True, "c": COPPER})]], space=1.0)
    for m_, (txt, isq) in enumerate(MS[k]):
        yy = 3.54 + m_ * 0.38
        rect(s, x, yy, WW, 0.34, fill=WHITE, line=LINE)
        rect(s, x, yy, 0.05, 0.34, fill=COPPER if isq else NAVY2)
        tb(s, x + 0.11, yy + 0.01, WW - 0.15, 0.32, txt, size=6.4, bold=True, color=NAVY2, anchor=MSO_ANCHOR.MIDDLE, space=1.0)
for k in range(NY - 1):
    tb(s, XS[k] + WW, 2.40, XS[k + 1] - XS[k] - WW, 0.30, "▶", size=8, color=COPPER, align=PP_ALIGN.CENTER)
tb(s, 0.35, 4.74, 9.23, 0.45,
   "年度＝WineBank決算期（10月〜翌9月）。当期純利益はティエリーマルクスの外部株主分（18.7%）を控除後。銅色の線はティエリーマルクス・ワイナート・オーベルジュ、"
   "紺色の線はWineBankの施策。出店地は1号店以外は仮置き。アピシウスは含まない。", size=6.2, color=GREY, space=1.1)
s.notes_slide.notes_text_frame.text = "2026/12/1 リカバリープラン（12/5 TM地方店版・ワイナートFIX版に更新）：p.44「中長期ロードマップ」の差し替え。"

# ═══════════ p.45 まとめ ═══════════
s = new_slide("まとめ ～WineBankが目指す姿2030～", "ワインの川上から川下まで、オンラインとオフラインをひとつの経済圏に")
chain = [("仕入", "インポーター・\nワイン在庫32億円"), ("知る・読む", "ワイナート・\n日本ワインEC"),
         ("消費・飲む", "アピシウス・ティエリーマルクス・\nWineBank CLUB"), ("保管・投資", "WineTech・ワインマイル・\nオークション")]
for k, (head_, body_) in enumerate(chain):
    x = 0.40 + k * 2.36
    b = rect(s, x, 1.25, 2.00, 0.66, fill=NAVY2)
    boxtext(b, [[(head_, {"sz": 10, "b": True, "c": SAND})], [(body_, {"sz": 6.8, "c": WHITE})]], space=1.05)
    if k < 3:
        tb(s, x + 2.00, 1.40, 0.36, 0.36, "⇔" if k == 2 else "▶", size=12, color=COPPER, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
tb(s, 0.40, 1.96, 9.20, 0.20, "メディアでワイン好きと出会い、店でワインが開き、会員の保管・売買とマイルが次の一本につながる。一社でこの循環を持つことが、他にない強み。",
   size=7.3, color=GREY, align=PP_ALIGN.CENTER)
cols = [("一気通貫の経済圏", "WineBankの営業利益", f"{oku(SN['wb_o'][0])}→{oku(SN['wb_o'][4])}",
         "管理料・成功報酬・会費・マイルという、預かり資産に連動する継続収益を積み上げる。"),
        ("仕組みで伸ばすブランド", "連結売上高", f"{oku(SN['rev'][0], 0)}→{oku(SN['rev'][4], 0)}",
         "属人性の低いティエリーマルクスの出店と、ワイナートの日本ワインECで伸ばす。買収は織り込まず、借入にも頼らない。"),
        ("利益の質と資産の裏付け", "連結営業利益", f"{oku(SN['op'][0])}→{oku(SN['op'][4])}",
         "出店は1号店の実績を見て段階的に。ワイン在庫（管理含む32億円）が企業価値を下支えする。")]
for k, (h_, lab, val, body_) in enumerate(cols):
    x = 0.40 + k * 3.10
    rect(s, x, 2.28, 2.96, 1.82, fill=CARD)
    tb(s, x + 0.18, 2.36, 2.60, 0.24, h_, size=10, bold=True, color=NAVY2)
    tb(s, x + 0.18, 2.66, 2.60, 0.18, lab, size=7, color=GREY)
    tb(s, x + 0.18, 2.84, 2.60, 0.40, [[(val, {"sz": 20, "b": True, "c": COPPER}), (" 億円", {"sz": 8.5, "b": True, "c": NAVY2})]])
    tb(s, x + 0.18, 3.32, 2.60, 0.74, body_, size=7.3, color=NAVY, space=1.2)
tb(s, 0.40, 4.12, 9.20, 0.18, "2026年度（予算）→2030年度。年度＝WineBank決算期（10月〜翌9月）。WineBank＋ティエリーマルクス＋ワイナート＋新CLUBの連結計画。",
   size=6.3, color=GREY)
rect(s, 0.40, 4.36, 9.20, 0.72, fill=NAVY2)
tb(s, 0.60, 4.43, 8.80, 0.60,
   [[("『高級ワインといえばWineBank』を、資産と体験の両面から。", {"sz": 13, "b": True, "c": WHITE})],
    [("メディア・店舗・ワイン在庫・会員の循環を一社で持ち、上場を見据えて、事業ごとの利益と継続収益を開示できる体制を整える。", {"sz": 8, "c": SAND})]],
   align=PP_ALIGN.CENTER, space=1.25)
s.notes_slide.notes_text_frame.text = "2026/12/1 リカバリープラン（12/5 TM地方店版・ワイナートFIX版に更新）：p.45「まとめ」の差し替え。"

lst = pr.slides._sldIdLst
for el in list(lst)[:N_ORIG]:
    pr.part.drop_rel(el.get(R + "id")); lst.remove(el)
pr.save(OUT); print("saved", OUT, len(pr.slides))
