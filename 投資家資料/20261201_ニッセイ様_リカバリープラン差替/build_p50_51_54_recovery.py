# -*- coding: utf-8 -*-
"""会社紹介（投資家様）p.50・51・54 の差し替え（2026/12/1 リカバリープラン）。p.55〜57は破棄。
p.50 Appendix：アピシウス等の将来の合流シナリオ／p.51 上場後の時価総額の目安と今回のプレバリュー／p.54 オーベルジュ構想
使い方: python3 build_p50_51_54_recovery.py <会社案内テンプレートpptx> <出力pptx>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
NEW = os.path.join(HERE, "..", "20261127_新戦略_ワイナート・CLUB・TM")
SIMPLE = os.path.join(HERE, "..", "20261115_シンプル版_WineBank＋カンテサンス")
sys.path.insert(0, NEW)
TPL, OUT = sys.argv[1], sys.argv[2]
import model_v2 as V
src = open(os.path.join(SIMPLE, "build_slides_simple.py"), encoding="utf-8").read()
argv0 = sys.argv; sys.argv = ["x", TPL, os.path.join(SIMPLE, "model_simple.json"), OUT]
exec(src[:src.index("\nNY = 5")]); sys.argv = argv0

SN = V.SN
SG = {s_["name"]: s_ for s_ in M["segments"]}
AP, RS = SG["アピシウス"], SG["レストラン運営"]
VAL = M["valuation"]
# 2026/12/1 中野指示：アピシウスの営業利益（12月決算、億円）。2031年12月期は2030年12月期と同額で仮置き
# 2026年12月期は実質1.4億円（決算上1.2億円から、インセンティブ報酬 約0.2億円を控除前に戻した値）
# 2027年12月期も同様に足し戻して1.5億円（1.3億円＋約0.2億円）
AP_OP_CY = {2026: 1.4, 2027: 1.5, 2028: 1.7, 2029: 2.0, 2030: 2.5, 2031: 2.5}
# WineBank決算期（Y年9月期）＝前年12月期の3か月分＋当年12月期の9か月分
AP = dict(AP); AP["op"] = [(AP_OP_CY[y - 1] * 3 / 12 + AP_OP_CY[y] * 9 / 12) * 100 for y in range(2027, 2032)]
# アピシウス持分の評価（シンプル版と同じ式）：2026年12月期の営業利益×6.2倍（カンテサンスの取得倍率）×70%＋純資産5.18億円×70%
AP_VAL = AP_OP_CY[2026] * 6.2 * 0.70 + VAL["apicius_nav"]
REST_VAL = VAL["reorg"]["rest"]
TAX = 0.34
G_REV = [SN["rev"][i] + AP["rev"][i] + RS["rev"][i] for i in range(5)]
G_OP = [SN["op"][i] + AP["op"][i] + RS["op"][i] for i in range(5)]
G_NI = [SN["ni"][i] + (AP["op"][i] * 0.70 + RS["op"][i] * 0.60) * (1 - TAX) for i in range(5)]
AGG = AP_VAL + REST_VAL
AGG_SH = round(AGG * 1e4 / V.PX)
PRE1 = V.PRE + AGG
POST1 = V.POST + AGG
TOT1 = V.TOT_SH + AGG_SH
def mult(ni, tot):
    return ni / 100 * 20 * (V.CASH_SH / tot) / V.RAISE

# ═══════════ p.50 Appendix ═══════════
s = new_slide("Appendix：アピシウス等の将来の合流シナリオ",
              "ティエリーマルクスは今回の計画に含めた。アピシウス・レストラン運営は今回の評価に含めず、将来の合流を選択肢として持つ", band_size=11)
tb(s, 0.40, 1.22, 5.60, 0.20, "関連会社の計画（億円）", size=9, bold=True, color=NAVY2)
rows = [["会社", "2026年度\n売上", "営業利益", "2030年度\n売上", "営業利益"],
        ["アピシウス（銀座・創業41年のグランメゾン）", oku(AP["rev"][0]), oku(AP["op"][0]), oku(AP["rev"][4]), oku(AP["op"][4])],
        ["レストラン運営（グループ各社）", oku(RS["rev"][0]), oku(RS["op"][0]), oku(RS["rev"][4]), oku(RS["op"][4])],
        ["関連会社 計", oku(AP["rev"][0] + RS["rev"][0]), oku(AP["op"][0] + RS["op"][0]), oku(AP["rev"][4] + RS["rev"][4]), oku(AP["op"][4] + RS["op"][4])]]
styles = {(i, 0): dict(bold=True, color=NAVY2, align=PP_ALIGN.LEFT, size=7.0) for i in (1, 2)}
for i in (1, 2):
    for j in (2, 4):
        styles[(i, j)] = dict(bold=True, color=COPPER)
styles[(3, None)] = dict(fill=NAVY2, color=WHITE, bold=True)
styles[(3, 0)] = dict(fill=NAVY2, color=WHITE, bold=True, align=PP_ALIGN.LEFT)
table(s, 0.40, 1.44, [2.90, 0.68, 0.68, 0.68, 0.68], [0.36] + [0.30] * 3, rows, size=7.5, styles=styles)
tb(s, 0.40, 2.74, 5.62, 0.50,
   "いずれも中野個人等が保有し、現在WineBankとの資本関係はない。アピシウスの営業利益は12月期で1.4（2026年）→1.5（2027年）→1.7→2.0→2.5億円（2030年）を月割りで組替え。2026・2027年はインセンティブ報酬（約0.2億円）控除前の実質。"
   "レストラン運営は営業利益1億円で横ばいと置いた。"
   "ティエリーマルクスは、アピシウス株主の持分81.3%を株式交付で取得し、今回の計画（連結子会社）に含めている。", size=6.3, color=GREY, space=1.15)
tb(s, 6.25, 1.22, 3.35, 0.20, "合流した場合の規模（億円）", size=9, bold=True, color=NAVY2)
rows = [["", "今回の計画", "合流した場合"],
        ["連結売上高\n（2026→2030年度）", f"{oku(SN['rev'][0], 0)}→{oku(SN['rev'][4], 0)}", f"{oku(G_REV[0], 0)}→{oku(G_REV[4], 0)}"],
        ["連結営業利益\n（2026→2030年度）", f"{oku(SN['op'][0])}→{oku(SN['op'][4])}", f"{oku(G_OP[0])}→{oku(G_OP[4])}"]]
styles = {(i, 0): dict(bold=True, color=NAVY2, fill=CARD, align=PP_ALIGN.LEFT, size=7.0) for i in (1, 2)}
for i in (1, 2):
    styles[(i, 1)] = dict(align=PP_ALIGN.CENTER, size=9)
    styles[(i, 2)] = dict(align=PP_ALIGN.CENTER, size=9, bold=True, color=COPPER, fill=BEIGE)
table(s, 6.25, 1.44, [1.35, 1.00, 1.00], [0.30, 0.48, 0.48], rows, size=7.5, styles=styles)
tb(s, 6.25, 2.76, 3.35, 0.50, "合流は株式交換を想定しており、追加の資金調達は不要。交換比率は、合流する時点の評価で決める。",
   size=6.5, color=NAVY, space=1.15)
callout(s, 0.40, 3.52, 4.50, 1.00, "今回のディールとは切り分ける",
        f"今回の増資は、WineBank＋ティエリーマルクス＋ワイナートの計画と評価（プレバリュー{V.PRE:.1f}億円）で行う。"
        "アピシウス等の合流は、DDの負担とディールのリスクを増やさないよう、今回の評価には加えない。")
callout(s, 5.10, 3.52, 4.50, 1.00, "合流の時期は当社で決められる",
        "知る・読む（ワイナート）→ 消費・飲む（アピシウス・ティエリーマルクス・CLUB）⇔ 保管・投資（WineTech）の構想の一部。"
        "上場に向けて規模が必要な段階で、株主の皆様と協議のうえ合流を判断する。")
tb(s, 0.40, 4.66, 9.20, 0.40,
   "年度＝WineBank決算期（10月〜翌9月）。各社の決算期を月割りで組替え。グループ内取引の消去は未反映。"
   "合流した場合の数字は、各社を100%連結した単純合算（持分はアピシウス70%・レストラン運営60%を想定）。",
   size=6.2, color=GREY, space=1.15)
s.notes_slide.notes_text_frame.text = "2026/12/1 リカバリープラン：p.50の差し替え。"

# ═══════════ p.51 上場後の時価総額の目安 ═══════════
PERS = (15, 20, 25)
s = new_slide("上場後の時価総額の目安と、今回のプレバリュー（当社試算）",
              "グロース市場の上場維持基準（上場5年後に時価総額100億円以上）を見据えて", band_size=12)
rows = [["ケース（2030年度）", "連結\n営業利益", "当期純利益\n（目安）"] + [f"PER {p}倍" for p in PERS]]
CASES = [("① グループ全体（＋アピシウス等）", G_OP[4], G_NI[4], NAVY2), ("② リカバリープラン（今回の計画）", SN["op"][4], SN["ni"][4], COPPER)]
styles = {}
for i, (lab, op, ni, fc) in enumerate(CASES, 1):
    rows.append([lab, oku(op), oku(ni)] + [f"{ni * p / 100:,.0f}億円" for p in PERS])
    styles[(i, None)] = dict(bold=True)
    styles[(i, 0)] = dict(fill=fc, color=WHITE, bold=True, align=PP_ALIGN.LEFT, size=7.6)
    for j, p in enumerate(PERS, 3):
        hit = ni * p >= 10000
        styles[(i, j)] = dict(bold=True, color=COPPER if hit else NAVY, fill=BEIGE if hit else WHITE, align=PP_ALIGN.CENTER)
table(s, 0.40, 1.24, [2.30, 1.20, 1.20, 1.50, 1.50, 1.50], [0.38] + [0.28] * 2, rows, size=8.5, styles=styles)
tb(s, 0.40, 2.22, 9.20, 0.40,
   "当期純利益（目安）：②は連結の経常利益（家主の分割払いの金利3%を控除）×(1−実効税率34%)から、ティエリーマルクスの外部株主分（18.7%）を控除。"
   "①は②に、アピシウス（持分70%）・レストラン運営（同60%）の営業利益×持分×(1−34%)を加算。のれん償却は含まない。PERは仮置き。網掛けは100億円以上。",
   size=6.0, color=GREY, space=1.1)
rows = [["今回のプレバリュー（案）", "② リカバリープラン", "① グループ全体"],
        ["プレバリュー", f"{V.PRE:.1f}億円", f"{PRE1:.1f}億円"],
        ["内訳", f"WineBank単体{V.WB_PRE:.1f}（前回ポストと同評価）＋ティエリーマルクス持分{V.PRE - V.WB_PRE:.1f}",
         f"②＋集約する持分{AGG:.1f}（アピシウス{AP_VAL:.1f}・レストラン{REST_VAL:.1f}）"],
        [f"1株価格（前回45万円）", f"{V.PX}万円（{V.PX/45:.2f}倍）", "同じ（集約する持分の対価として新株を発行）"],
        ["ポストバリュー", f"{V.POST:.1f}億円（現金{V.RAISE:.1f}億円＋株式交付{V.BUY:.2f}億円）", f"{POST1:.1f}億円"],
        ["投資倍率（PER20倍で上場時）", f"{mult(SN['ni'][4], V.TOT_SH):.1f}倍", f"{mult(G_NI[4], TOT1):.1f}倍"]]
styles = {(i, 0): dict(bold=True, color=NAVY2, fill=CARD, align=PP_ALIGN.LEFT) for i in range(1, 6)}
for i in range(1, 6):
    for j in (1, 2):
        styles[(i, j)] = dict(align=PP_ALIGN.CENTER, bold=i == 1, color=COPPER if i == 1 else NAVY, size=9 if i == 1 else 7.5)
table(s, 0.40, 2.72, [2.30, 3.45, 3.45], [0.24, 0.25, 0.23, 0.23, 0.23, 0.23], rows, size=7.3, styles=styles)
callout(s, 0.40, 4.30, 4.50, 0.86, "①と②の考え方",
        "1株価格は②で決め、①はアピシウス以下の持分を同じ株価で集約する。既存株主の持分の価値は①②で変わらず、"
        "集約した事業の成長は全株主に帰属する。")
callout(s, 5.10, 4.30, 4.50, 0.86, "調達資金の使い道",
        f"現金の増資{V.RAISE:.1f}億円は、ティエリーマルクスの出店資金とCLUB・ワイナートの立上げに充てる。"
        "ティエリーマルクスの持分はWineBank株式で取得し、借入は使わない。")
s.notes_slide.notes_text_frame.text = "2026/12/1 リカバリープラン：p.51の差し替え。"

# ═══════════ p.54 オーベルジュ構想 ═══════════
s = new_slide("その先へ… 滞在型体験 ～オーベルジュ ティエリーマルクス～",
              "ワインと食を目的に訪れる、分譲型のオーベルジュ。WineBankは企画・マネジメントを担う", band_size=12)
CX = [0.587, 3.677, 6.855]; CW = 2.559
cards = [("料理", "ティエリーマルクス", "宿泊者と外来のお客様にレストランを開く", False),
         ("ワイン", "在庫32億円から", "世界のファインワインを、宿のセラーに", False),
         ("滞在", "20室・分譲型", "オーナーが所有し、未使用日はホテルに", True)]
for i, (lab, val, note, on) in enumerate(cards):
    x = CX[i]
    rect(s, x, 1.22, CW, 0.95, fill=NAVY2 if on else CARD)
    tb(s, x + 0.20, 1.33, CW - 0.40, 0.22, lab, size=9.5, bold=True, color=SAND if on else COPPER)
    tb(s, x + 0.20, 1.55, CW - 0.40, 0.34, val, size=14.5, bold=True, color=WHITE if on else NAVY2)
    tb(s, x + 0.20, 1.92, CW - 0.40, 0.20, note, size=8, color="C9B6A8" if on else GREY)
tb(s, 0.587, 2.30, 6.0, 0.24, "構想の骨子", size=11, bold=True, color=BLACK)
rows_ = [("", "一般的なオーベルジュ", "当社が考えるオーベルジュ"),
         ("立地", "景勝地・観光地に単独で建つ", "ワイン産地・温泉地。余市 → 軽井沢または熱海 → 京都または箱根"),
         ("資金", "事業者の自己資金・借入", "オーナーへの分譲（ホテルコンド）と投資家。WineBankは企画・マネジメントフィー"),
         ("運営", "オーナーシェフの個人事業", "ティエリーマルクス・アピシウスを擁するグループが担う"),
         ("集客", "開業後に一から集める", "ワインマイル・CLUB・ワイナートの読者に、開業前から案内できる"),
         ("経験", "―", "中野はトランプタワー・ワイキキで、ホテルコンドの販売（1日の売上高でギネス記録）を経験")]
TX = 0.587; TW = [0.90, 2.60, 5.326]; TY = 2.56; RH = 0.31
for i, (a_, b_, c_) in enumerate(rows_):
    y = TY + i * RH; hdr = (i == 0)
    rect(s, TX, y, sum(TW), RH, fill=NAVY2 if hdr else (CARD if i % 2 else WHITE), line=None if hdr else "E3E3E3", lw=0.75)
    for j, (txt, w_) in enumerate(zip((a_, b_, c_), TW)):
        cx = TX + sum(TW[:j]); col = WHITE if hdr else (NAVY2 if j == 0 else NAVY); hi = (not hdr and j == 2)
        tb(s, cx + 0.12, y + 0.03, w_ - 0.20, RH - 0.06, txt, size=8.0, bold=hdr or j == 0 or hi,
           color=COPPER if hi else col, anchor=MSO_ANCHOR.MIDDLE, space=1.05)
tb(s, 0.587, 4.48, 8.826, 0.20,
   [[("余市（2030年7月開業・20室）→ 軽井沢または熱海（2031年7月）→ 京都または箱根（2032年3月）。　", {"sz": 7.6, "c": GREY}),
     ("フィーは1施設1億円（保守的）を、開業の1年前の期に計上", {"sz": 7.6, "b": True, "c": NAVY2})]])
rect(s, 0.587, 4.72, 8.826, 0.46, fill=CARD)
rect(s, 0.587, 4.72, 0.05, 0.46, fill=COPPER)
tb(s, 0.76, 4.76, 8.50, 0.38,
   [[("料理人が、一日の終わりまでお客様と過ごせる場所を。", {"sz": 11, "b": True, "c": BLACK})],
    [("開発資金は投資家に、運営はグループに、ワインと会員はWineBankに。それぞれの得意を持ち寄って、日本にまだ無いオーベルジュをつくります。",
      {"sz": 8.2, "c": NAVY})]], space=1.2)
s.notes_slide.notes_text_frame.text = "2026/12/1 リカバリープラン：p.54の差し替え。数値はフレンチイノベーティブHD 5か年計画（余市オーベルジュ新構想）。"

lst = pr.slides._sldIdLst
for el in list(lst)[:N_ORIG]:
    pr.part.drop_rel(el.get(R + "id")); lst.remove(el)
pr.save(OUT); print("saved", OUT, len(pr.slides), "PRE1", PRE1, "POST1", POST1, "G_NI", [round(x) for x in G_NI])
