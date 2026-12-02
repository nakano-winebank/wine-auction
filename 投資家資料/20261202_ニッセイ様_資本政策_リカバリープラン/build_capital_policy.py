# -*- coding: utf-8 -*-
"""5か年計画・資本政策（リカバリープラン：WineBank＋ティエリーマルクス＋ワイナート）2026/12/2
元ファイル：Drive「5か年計画_資本政策_20261114.xlsx」（カンテサンス版）と同じ構成・書式で、カンテサンスをティエリーマルクス＋ワイナートに差し替え。
数値は ../20261127_新戦略_ワイナート・CLUB・TM/model_v2.py（3案比較の③・会社紹介p.40〜45/50〜51と同じ）。
使い方: python3 build_capital_policy.py <出力xlsx>"""
import os, sys, json
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
HERE = os.path.dirname(os.path.abspath(__file__))
NEW = os.path.join(HERE, "..", "20261127_新戦略_ワイナート・CLUB・TM")
sys.path.insert(0, NEW)
import model_v2 as V
C = V.C
M = json.load(open(os.path.join(HERE, "..", "20261115_シンプル版_WineBank＋カンテサンス", "model_simple.json"), encoding="utf-8"))
SG = {s["name"]: s for s in M["segments"]}
OUT = sys.argv[1]
YRS = V.YRS
SN = V.SN
# アピシウス：12月期の営業利益（中野指示 2026/12/1、2026・2027年は実質）を WineBank決算期に月割り
AP_OP_CY = {2026: 1.4, 2027: 1.5, 2028: 1.7, 2029: 2.0, 2030: 2.5, 2031: 2.5}
AP_R = SG["アピシウス"]["rev"]
AP_O = [(AP_OP_CY[y - 1] * 3 / 12 + AP_OP_CY[y] * 9 / 12) * 100 for y in YRS]
RS_R, RS_O = SG["レストラン運営"]["rev"], SG["レストラン運営"]["op"]

F = "Meiryo"
NAVY, SAND, ACC = "FF36394B", "FFF3EDE6", "FFEAD5C7"
f_n = Font(name=F, size=10); f_b = Font(name=F, size=10, bold=True)
f_in = Font(name=F, size=10, color="FF0000FF"); f_h = Font(name=F, size=10, bold=True, color="FFFFFFFF")
f_t = Font(name=F, size=13, bold=True); f_note = Font(name=F, size=9, color="FF555555")
fill = lambda c: PatternFill("solid", fgColor=c)
thin = Side(style="thin", color="FFBFBFBF"); BD = Border(bottom=thin)
N1 = '#,##0.0;"▲"#,##0.0;"-"'; N0 = '#,##0;"▲"#,##0;"-"'; PCT = '0.0%'; X = '0.00"倍"'; OKU = '#,##0.0"億円";"▲"#,##0.0"億円"'

def put(ws, ref, v, font=f_n, nf=None, fl=None, wrap=False, al=None):
    c = ws[ref]; c.value = v; c.font = font
    if nf: c.number_format = nf
    if fl: c.fill = fill(fl)
    if wrap or al: c.alignment = Alignment(wrap_text=wrap, vertical="center", horizontal=al)
    return c

def header(ws, row, vals, col0=1):
    for i, v in enumerate(vals):
        c = ws.cell(row=row, column=col0 + i, value=v); c.font = f_h; c.fill = fill(NAVY)
        c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
    ws.row_dimensions[row].height = 30

def note(ws, row, text, ncol=9):
    ws.cell(row=row, column=1, value=text).font = f_note
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=ncol)
    ws.cell(row=row, column=1).alignment = Alignment(wrap_text=True, vertical="top")
    ws.row_dimensions[row].height = 15 * max(1, len(text) // 95 + 1)

wb = Workbook()
# ═══════════ 5か年計画 ═══════════
ws = wb.active; ws.title = "5か年計画"
put(ws, "A1", "5か年計画（2026年度〜2030年度）　リカバリープラン：WineBank＋ティエリーマルクス＋ワイナート　単位：百万円", f_t)
note(ws, 2, "年度＝WineBank決算期（10月〜翌9月）。2026年度＝2027年9月期。②リカバリープラン（今回の計画・評価の対象）／①参考：アピシウス・レストラン運営が将来合流した場合（今回の評価には含めない）。"
           "20261114版（カンテサンス）からの差し替え。")
header(ws, 4, ["区分", "項目", "2026年度\n2026/10-2027/9", "2027年度\n2027/10-2028/9", "2028年度\n2028/10-2029/9",
               "2029年度\n2029/10-2030/9", "2030年度\n2030/10-2031/9", "持分", "前提・出所"])
COLS = "CDEFG"
SEG = [("WineBank本体", "wb", 1.0, "3か年予算（戸髙 5か年月次計画v2.8）。2029・2030年度は予算期間の伸びで延長した仮置き"),
       ("ティエリーマルクス（ブラッスリー）", "tm", "=$B$41", "フレンチイノベーティブHD 5か年計画（2026/11/29、3月決算を月割りで組替え）。2027年4月六本木1号店→2032年3月に9店"),
       ("ワイナート（日本ワインEC含む）", "wi", 1.0, "2027年3月事業承継。日本ワインEC（コンクールを通じた直接仕入れ）で3〜5年後に従来想定の約2倍"),
       ("新WineBank CLUB", "cl", 1.0, "提携店・会員制の新CLUB（2027年度 提携8店・会員450人→2028年度 900人超）"),
       ("オーベルジュ 企画・マネジメントフィー", "af", 1.0, "1施設1億円（保守的）を開業の1年前の期に計上。開発資金は投資家。余市→軽井沢→京都の構想"),
       ]
r = 5; segrows = {}
for name, k, own, src in SEG:
    for lab, key in (("売上高", k + "_r"), ("営業利益", k + "_o")):
        put(ws, f"A{r}", name, f_n, wrap=True); put(ws, f"B{r}", lab)
        for i, col in enumerate(COLS):
            put(ws, f"{col}{r}", round(SN[key][i], 1), f_in, N1)
        put(ws, f"H{r}", own, f_n, PCT); put(ws, f"I{r}", src if lab == "売上高" else None, f_note, wrap=True)
        segrows[key] = r; r += 1
put(ws, f"A{r}", "直営のシナジー", f_n); put(ws, f"B{r}", "営業利益")
for i, col in enumerate(COLS):
    put(ws, f"{col}{r}", round(SN["syn"][i], 1), f_in, N1)
put(ws, f"H{r}", 1.0, f_n, PCT); put(ws, f"I{r}", "本部費の共通化（30%）＋ティエリーマルクスへの直輸入ワイン（売上の1.1%）", f_note, wrap=True)
segrows["syn"] = r; r += 1   # r=16
R_REV, R_OP = r, r + 1
lab2 = "② リカバリープラン（連結）"
for rr, lab, keys in ((R_REV, "売上高", ["wb_r", "tm_r", "wi_r", "cl_r", "af_r"]), (R_OP, "営業利益", ["wb_o", "tm_o", "wi_o", "cl_o", "af_o", "syn"])):
    put(ws, f"A{rr}", lab2, f_h, fl=NAVY); put(ws, f"B{rr}", lab, f_h, fl=NAVY)
    for col in COLS:
        put(ws, f"{col}{rr}", "=" + "+".join(f"{col}{segrows[k]}" for k in keys), f_h, N1, NAVY)
r = R_OP + 1
put(ws, f"A{r}", lab2); put(ws, f"B{r}", "営業利益率")
for col in COLS: put(ws, f"{col}{r}", f"={col}{R_OP}/{col}{R_REV}", f_n, PCT)
r += 1; R_NONOP = r
put(ws, f"A{r}", lab2); put(ws, f"B{r}", "営業外費用（WineBank）")
for i, col in enumerate(COLS): put(ws, f"{col}{r}", C.WB_NONOP[YRS[i]], f_in, N1)
put(ws, f"I{r}", "3か年予算の営業外費用（支払利息等）", f_note, wrap=True)
r += 1; R_INT = r
put(ws, f"A{r}", lab2); put(ws, f"B{r}", "家主の分割払いの金利（TM）")
for i, col in enumerate(COLS): put(ws, f"{col}{r}", round(V.TM_INT[YRS[i]], 1), f_in, N1)
put(ws, f"I{r}", "内装・保証金の家主分割払い（1店1.39億円）の残高×3%", f_note, wrap=True)
r += 1; R_ORD = r
put(ws, f"A{r}", lab2, f_b, fl=SAND); put(ws, f"B{r}", "経常利益", f_b, fl=SAND)
for col in COLS: put(ws, f"{col}{r}", f"={col}{R_OP}-{col}{R_NONOP}-{col}{R_INT}", f_b, N1, SAND)
r += 1; R_TAX = r
put(ws, f"A{r}", lab2); put(ws, f"B{r}", "法人税等")
for col in COLS: put(ws, f"{col}{r}", f"={col}{R_ORD}*$B$40", f_n, N1)
r += 1; R_NCI = r
put(ws, f"A{r}", lab2); put(ws, f"B{r}", "非支配株主に帰属する利益")
tmo = segrows["tm_o"]
for col in COLS: put(ws, f"{col}{r}", f"=({col}{tmo}-{col}{R_INT})*(1-$B$40)*(1-$B$41)", f_n, N1)
put(ws, f"I{r}", "ティエリーマルクス運営会社の外部株主（18.7%、交換義務なし・残る前提）", f_note, wrap=True)
r += 1; R_NI = r
put(ws, f"A{r}", lab2, f_h, fl=NAVY); put(ws, f"B{r}", "当期純利益（WineBank帰属）", f_h, fl=NAVY)
for col in COLS: put(ws, f"{col}{r}", f"={col}{R_ORD}-{col}{R_TAX}-{col}{R_NCI}", f_h, N1, NAVY)
# ① 参考
r += 2; R_AP = r
put(ws, f"A{r}", "（参考）将来の合流候補", f_b)
r += 1
AFF = [("アピシウス", AP_R, AP_O, 0.7, "12月期の営業利益 1.4（2026年・実質）→1.5→1.7→2.0→2.5億円（2030年）を月割り。売上は年3%"),
       ("レストラン運営（グループ各社）", RS_R, RS_O, 0.6, "営業利益1億円で横ばいの仮置き")]
affrows = {}
for name, rv, op, own, src in AFF:
    for lab, vals in (("売上高", rv), ("営業利益", op)):
        put(ws, f"A{r}", name, f_n, wrap=True); put(ws, f"B{r}", lab)
        for i, col in enumerate(COLS): put(ws, f"{col}{r}", round(vals[i], 1), f_in, N1)
        put(ws, f"H{r}", own, f_in, PCT); put(ws, f"I{r}", src if lab == "売上高" else None, f_note, wrap=True)
        affrows[(name, lab)] = r; r += 1
a_r, a_o = affrows[("アピシウス", "売上高")], affrows[("アピシウス", "営業利益")]
s_r, s_o = affrows[("レストラン運営（グループ各社）", "売上高")], affrows[("レストラン運営（グループ各社）", "営業利益")]
lab1 = "① 参考：グループ全体（合流した場合）"
R1_REV, R1_OP, R1_NI = r, r + 1, r + 2
put(ws, f"A{r}", lab1, f_b, fl=SAND, wrap=True); put(ws, f"B{r}", "売上高", f_b, fl=SAND)
for col in COLS: put(ws, f"{col}{r}", f"={col}{R_REV}+{col}{a_r}+{col}{s_r}", f_b, N1, SAND)
put(ws, f"A{r+1}", lab1, f_b, fl=SAND, wrap=True); put(ws, f"B{r+1}", "営業利益", f_b, fl=SAND)
for col in COLS: put(ws, f"{col}{r+1}", f"={col}{R_OP}+{col}{a_o}+{col}{s_o}", f_b, N1, SAND)
put(ws, f"A{r+2}", lab1, f_b, fl=SAND, wrap=True); put(ws, f"B{r+2}", "当期純利益（持分按分の目安）", f_b, fl=SAND)
for col in COLS: put(ws, f"{col}{r+2}", f"={col}{R_NI}+({col}{a_o}*$H${a_o}+{col}{s_o}*$H${s_o})*(1-$B$40)", f_b, N1, SAND)
# 前提（固定位置 B40・B41）
assert r + 2 < 39, r
put(ws, "A39", "前提", f_b)
put(ws, "A40", "実効税率"); put(ws, "B40", V.TAX, f_in, PCT)
put(ws, "A41", "ティエリーマルクス運営会社の持分（WineBank）"); put(ws, "B41", round(V.TM_OWN, 4), f_in, PCT)
put(ws, "C41", "アピシウス株主の持分を株式交付で取得。外部株主18.7%は交換義務がなく、残る前提", f_note)
note(ws, 43, "青字：入力値（モデル値）。黒字：計算式。②の連結売上の増加（2026→2030年度）は、WineBank本体＋15.1億円、ティエリーマルクスの出店＋22.1億円、ワイナート・新CLUB・オーベルジュのフィー＋3.2億円。買収は織り込んでいない。")
note(ws, 44, "当期純利益（WineBank帰属）＝（営業利益−営業外費用−家主の分割払いの金利）×(1−34%)−ティエリーマルクスの外部株主分。WineBank本体ののれん償却は含まない。")
note(ws, 45, "①は②に、アピシウス（持分70%）・レストラン運営（同60%）の営業利益×持分×(1−34%)を加えた目安。いずれも中野個人等が保有し、現在WineBankとの資本関係はない。合流は株式交換を想定し、時期は株主の皆様と協議のうえ判断。グループ内取引の消去は未反映。")
ws.column_dimensions["A"].width = 30; ws.column_dimensions["B"].width = 26
for col in "CDEFG": ws.column_dimensions[col].width = 15
ws.column_dimensions["H"].width = 8; ws.column_dimensions["I"].width = 60
ws.freeze_panes = "C5"

# ═══════════ プレバリュー ═══════════
wp = wb.create_sheet("プレバリュー")
put(wp, "A1", "プレバリューの目安（億円）　①と②の差＝将来の組織再編で集約する持分の価値", f_t)
note(wp, 2, "青字は仮置き。中野様の判断で変更してください。", 3)
header(wp, 4, ["項目", "金額（億円）", "考え方"])
PV = [("(a) WineBank単体", 26.1, True, "2026年1月ラウンドのポスト26.1億円（1株45万円）と同じ評価"),
      ("(b-1) ティエリーマルクス持分81.3%の評価（下限）", round(V.TM_V, 2), True,
       f"2031年度EBITDA {V.TM_EBITDA31:.2f}億円×5倍−家主の分割払い残{V.INST_31:.1f}億円＋保証金{V.DEPOSIT:.1f}億円−追加借入{V.ADD_DEBT:.1f}億円を、年25%・5年で割り戻し×81.3%"),
      ("(b-2) ティエリーマルクス持分81.3%の評価（上限）", round(V.TM_V_LAST, 2), True, "直近の第三者割当（1株16万円）×アピシウス株主の2,033株"),
      ("(b-3) 取得対価（株式交付）", round(V.BUY, 2), True, "アピシウス株主の取得価格を基に算定（1株10万〜15万円）。WineBank株式で交付し、現金は外に出ない"),
      ("(b) ティエリーマルクス持分の純増（目線）", 1.1, True, "評価2.7〜3.3億円−取得対価2.05億円＝0.6〜1.2億円のうち、上限寄りの1.1億円を目線とした"),
      ("② プレバリュー（a＋b）", "=B5+B9", False, "WineBank＋ティエリーマルクス＋ワイナート（今回の評価）"),
      ("(c-1) アピシウス 70%", "=1.4*6.2*0.7+3.63", True, "収益価値（2026年12月期の実質営業利益1.4億円×6.2倍×70%）＋純資産3.63億円（5.18億円×70%）"),
      ("(c-2) レストラン運営 60%", 2.4, True, "営業利益1億円（5年横ばい）×4倍×60%"),
      ("① プレバリュー（②＋c）", "=B10+B11+B12", False, "グループ全体。cは将来の組織再編で、同じ株価で新株を発行して集約する分（今回は行わない）")]
for i, (lab, v, inp, cmt) in enumerate(PV):
    rr = 5 + i; bold = lab.startswith(("①", "②"))
    put(wp, f"A{rr}", lab, f_b if bold else f_n, fl=SAND if bold else None, wrap=True)
    put(wp, f"B{rr}", v, (f_in if inp else (f_b if bold else f_n)), N1, SAND if bold else None)
    put(wp, f"C{rr}", cmt, f_n, wrap=True); wp.row_dimensions[rr].height = 30
put(wp, "A15", "検証：VC方式（2030年度の当期純利益×PER÷(1+目標IRR)^4.5−現金の調達額1.5億円）", f_b)
header(wp, 16, ["パターン", "2030年度 純利益", "PER15倍・IRR25%", "PER20倍・IRR25%", "PER15倍・IRR30%", "PER20倍・IRR30%"])
for i, (lab, ref) in enumerate((("② リカバリープラン", f"'5か年計画'!G{R_NI}/100"), ("① グループ全体（参考）", f"'5か年計画'!G{R1_NI}/100"))):
    rr = 17 + i
    put(wp, f"A{rr}", lab); put(wp, f"B{rr}", "=" + ref, f_n, N1)
    for j, (per, irr) in enumerate(((15, 0.25), (20, 0.25), (15, 0.30), (20, 0.30))):
        put(wp, f"{'CDEF'[j]}{rr}", f"=B{rr}*{per}/(1+{irr})^4.5-資本政策!$B$8", f_n, N1)
note(wp, 20, "上場までの期間を4.5年と置いた場合。IRR25%は投資倍率約2.7倍、30%は約3.3倍。②はPER20倍・IRR25%で約26億円。プレバリュー27.2億円（1株47万円）の場合、本ラウンドの想定IRRは約21%（投資倍率2.4倍）。", 6)
wp.column_dimensions["A"].width = 44; wp.column_dimensions["B"].width = 16; wp.column_dimensions["C"].width = 70
for col in "DEF": wp.column_dimensions[col].width = 16

# ═══════════ 資本政策 ═══════════
wc = wb.create_sheet("資本政策")
put(wc, "A1", "資本政策（案）　②リカバリープラン × 現金の増資1.5億円／2.0億円（＋①参考：将来の組織再編）", f_t)
note(wc, 2, "現状は2026年1月ラウンド後（資本政策20260131）。1株価格は②のプレバリュー÷潜在株式込み株数。ティエリーマルクス運営会社の株式（81.3%）は、アピシウス株主に同じ株価でWineBank株式を交付して取得する（株式交付）。"
            "現金の増資は出店資金とCLUB・ワイナートの立上げに充てる。①は将来、アピシウス等を集約する場合の参考（今回のラウンドでは行わない）。", 14)
put(wc, "A4", "前提", f_b)
INP = [("② プレバリュー（億円）", "=プレバリュー!B10", N1, False),
       ("① 将来の組織再編で集約する持分の価値（億円）", "=プレバリュー!B13-プレバリュー!B10", N1, False),
       ("株式交付の取得対価（億円）", "=プレバリュー!B8", N1, False),
       ("現金の増資 ケース1（億円）", 1.5, N1, True),
       ("現金の増資 ケース2（億円）", 2.0, N1, True),
       ("前回ラウンドの1株価格（円）", 450000, N0, True),
       ("上場時のPER（倍）", 20, N0, True),
       ("1株価格（円、1万円単位）", "=ROUND(B5*100000000/C29/10000,0)*10000", N0, False),
       ("前回比", "=B12/B10", X, False)]
for i, (lab, v, nf, inp) in enumerate(INP):
    rr = 5 + i
    put(wc, f"A{rr}", lab); c = put(wc, f"B{rr}", v, f_in if inp else f_n, nf)
    if lab.startswith("1株価格"): c.font = f_b; c.fill = fill(ACC)
# 行番号：B5 pre2, B6 agg, B7 buy, B8 raise1, B9 raise2, B10 prev px, B11 PER, B12 px, B13 ratio
# 上の数式の参照を実際の行に合わせる
wc["B12"].value = "=ROUND(B5*100000000/C29/10000,0)*10000"; wc["B13"].value = "=B12/B10"
header(wc, 15, ["株主", "現状 発行済", "現状 潜在込み", "比率", "株式交付\n（TM取得）", "② 現金1.5億 後", "比率",
                "② 現金2.0億 後", "比率", "① 組織再編\n（参考）", "① 現金1.5億 後", "比率", "① 現金2.0億 後", "比率"])
SH = [("中野邦人", 3413, 170), ("小田垣栄司", 200, 0), ("株式会社PrivateBANK", 375, 0), ("マネーフォワードベンチャーズ（HIRAC FUND 2号）", 749, 0),
      ("株式会社ベクトル", 157, 0), ("寺田倉庫株式会社", 52, 0), ("株式会社スペースバンク", 45, 46), ("個人投資家様", 90, 0),
      ("Clown Jewel box LLC（SO）", 0, 287), ("戸高薫（SO）", 0, 200), ("執行役員・従業員等（SO）", 0, 6),
      ("アピシウス株主（株式交付）", 0, 0), ("本ラウンドの投資家（現金）", 0, 0)]
R0 = 16; RT = R0 + len(SH)   # 合計行 = 29
for i, (nm, b, so) in enumerate(SH):
    rr = R0 + i
    put(wc, f"A{rr}", nm, f_n, wrap=True)
    put(wc, f"B{rr}", b, f_in, N0); put(wc, f"C{rr}", f"=B{rr}+{so}", f_n, N0); put(wc, f"D{rr}", f"=C{rr}/C${RT}", f_n, PCT)
    xch = "=ROUND($B$7*100000000/$B$12,0)" if nm.startswith("アピシウス株主") else 0
    put(wc, f"E{rr}", xch, f_n, N0)
    if nm.startswith("本ラウンド"):
        f1, f2 = f"=C{rr}+E{rr}+ROUND($B$8*100000000/$B$12,0)", f"=C{rr}+E{rr}+ROUND($B$9*100000000/$B$12,0)"
    else:
        f1 = f2 = f"=C{rr}+E{rr}"
    put(wc, f"F{rr}", f1, f_n, N0); put(wc, f"G{rr}", f"=F{rr}/F${RT}", f_n, PCT)
    put(wc, f"H{rr}", f2, f_n, N0); put(wc, f"I{rr}", f"=H{rr}/H${RT}", f_n, PCT)
    put(wc, f"J{rr}", "=ROUND($B$6*100000000/$B$12,0)" if nm == "中野邦人" else 0, f_n, N0)
    put(wc, f"K{rr}", f"=F{rr}+J{rr}", f_n, N0); put(wc, f"L{rr}", f"=K{rr}/K${RT}", f_n, PCT)
    put(wc, f"M{rr}", f"=H{rr}+J{rr}", f_n, N0); put(wc, f"N{rr}", f"=M{rr}/M${RT}", f_n, PCT)
put(wc, f"A{RT}", "合計", f_b, fl=SAND)
for col in "BCEFHJKM":
    put(wc, f"{col}{RT}", f"=SUM({col}{R0}:{col}{RT-1})", f_b, N0, SAND)
for col in "DGILN":
    put(wc, f"{col}{RT}", f"=SUM({col}{R0}:{col}{RT-1})", f_b, PCT, SAND)
assert RT == 29
# 評価額と上場時の見通し
rr = RT + 2
put(wc, f"A{rr}", "評価額と上場時の見通し", f_b)
header(wc, rr + 1, ["", "", "", "", "", "② 現金1.5億", "", "② 現金2.0億", "", "", "① 現金1.5億", "", "① 現金2.0億", ""])
r1 = rr + 2
ROWS = [("プレバリュー（億円）", "=$C$29*$B$12/100000000", "=$C$29*$B$12/100000000", "=($C$29+$J$29)*$B$12/100000000", "=($C$29+$J$29)*$B$12/100000000", N1),
        ("ポストバリュー（億円）", "=F29*$B$12/100000000", "=H29*$B$12/100000000", "=K29*$B$12/100000000", "=M29*$B$12/100000000", N1),
        ("本ラウンドの投資家の持株比率（潜在株込み）", "=G28", "=I28", "=L28", "=N28", PCT),
        ("ティエリーマルクス運営会社の持分", "='5か年計画'!$B$41", "='5か年計画'!$B$41", "='5か年計画'!$B$41", "='5か年計画'!$B$41", PCT),
        ("2030年度 当期純利益（WineBank帰属、億円）", f"='5か年計画'!G{R_NI}/100", f"='5か年計画'!G{R_NI}/100", f"='5か年計画'!G{R1_NI}/100", f"='5か年計画'!G{R1_NI}/100", N1),
        ("上場時の時価総額（億円）＝純利益×PER", "=F{e}*$B$11", "=H{e}*$B$11", "=K{e}*$B$11", "=M{e}*$B$11", N1),
        ("本ラウンドの投資倍率", "=F{m}*F{o}/$B$8", "=H{m}*H{o}/$B$9", "=K{m}*K{o}/$B$8", "=M{m}*M{o}/$B$9", X),
        ("IRR（上場まで4.5年）", "=F{x}^(1/4.5)-1", "=H{x}^(1/4.5)-1", "=K{x}^(1/4.5)-1", "=M{x}^(1/4.5)-1", PCT)]
idx = {"o": r1 + 2, "e": r1 + 4, "m": r1 + 5, "x": r1 + 6}
for i, (lab, a, b, c_, d, nf) in enumerate(ROWS):
    q = r1 + i
    put(wc, f"A{q}", lab, f_n)
    for col, fml in zip("FHKM", (a, b, c_, d)):
        cell = put(wc, f"{col}{q}", fml.format(**idx), f_b if i in (1, 6) else f_n, nf, ACC if i == 6 else None)
nq = r1 + len(ROWS) + 1
note(wc, nq, "上場時の時価総額は、公募増資・SOの追加付与による希薄化を含まない概算。PERは仮置き。純利益は「5か年計画」シートの値（ティエリーマルクスの外部株主分18.7%を控除後）。", 14)
note(wc, nq + 1, "株式交付：ティエリーマルクス運営会社のアピシウス株主の持分（81.3%）の対価2.05億円を、1株価格で割った株数をアピシウス株主に交付する。関係者を含むため、中野を除く取締役会で承認し、交付比率は第三者が算定する。手続きは弁護士・税理士と確定する。", 14)
note(wc, nq + 2, "現金の増資額（青字）を変えると、株数・持株比率・投資倍率が再計算される。SO（潜在株）は2026年1月時点の付与分。上場までに追加のSOプール（潜在株10%程度）の設定を検討。", 14)
wc.column_dimensions["A"].width = 44
for col in "BCDEFGHIJKLMN": wc.column_dimensions[col].width = 12
wc.freeze_panes = "B16"
for w_ in (ws, wp, wc):
    w_.sheet_view.showGridLines = False
wb.save(OUT); print("saved", OUT, "R_NI", R_NI, "R1_NI", R1_NI)
