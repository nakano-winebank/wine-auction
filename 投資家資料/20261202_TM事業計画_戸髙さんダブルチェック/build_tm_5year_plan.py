# -*- coding: utf-8 -*-
"""ティエリーマルクス事業 5か年事業計画（2027/4〜2032/3・60か月、季節変動・店舗数入り）2026/12/2 戸髙さんダブルチェック用
＜地方店前提版 2026/12/02＞2号店以降は料理単価85%・ワイン単価70%・席数増で売上同額、内装・保証金は横ばい（デベロッパー負担）、
賃料×0.7・人件費×0.8、差額を予備費として計上し経費総額は横ばい（売上下落時のバッファー）。

  ① ブラッスリー ティエリーマルクス 9店（株式会社Brasserie Thierry Marx。WineBankの持分81.3%）
  ② オーベルジュ ティエリーマルクス 3施設の企画・マネジメントフィー（開発資金・分譲・運営は投資家SPC側。施設の収支は【参考】シート）
  ③ ＝①＋②

元：フレンチイノベーティブHD 5か年事業計画（2026/11/29、build_hd_5year_plan.py）。
12/2の修正：アピシウス・HDを外す／オーベルジュを開発・分譲型からフィー型へ（1施設1億円、開業の1年前のWineBank期）／
資金をシリーズA 5億円から「WineBankの現金増資1.5億円＋追加借入3.4億円」へ／家主の分割払いの金利3%を追加／WineBank決算期（9月）の組替えを追加。
全ての前提は青字セル。使い方: python3 build_tm_5year_plan.py <出力xlsx>
"""
import datetime as dt
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as CL

import sys
OUT = sys.argv[1]
JP = "Meiryo"
N = 60
C0 = 3
LASTC = CL(C0 + N - 1)
FY = ["FY2027", "FY2028", "FY2029", "FY2030", "FY2031"]

F_IN = Font(name=JP, size=10, color="0000FF")
F_BK = Font(name=JP, size=10)
F_GR = Font(name=JP, size=10, color="008000")
F_BD = Font(name=JP, size=10, bold=True)
F_H1 = Font(name=JP, size=13, bold=True, color="FFFFFF")
F_H2 = Font(name=JP, size=10, bold=True)
F_NT = Font(name=JP, size=9, color="7F7F7F")
F_RD = Font(name=JP, size=10, bold=True, color="C00000")
F_TH = Font(name=JP, size=9, bold=True)
FL_H = PatternFill("solid", fgColor="1F3864")
FL_S = PatternFill("solid", fgColor="D9E2F3")
FL_T = PatternFill("solid", fgColor="F2F2F2")
FL_K = PatternFill("solid", fgColor="FFFF00")
FL_Y = PatternFill("solid", fgColor="FFF2CC")
FL_G = PatternFill("solid", fgColor="E2EFDA")
thin = Side(style="thin", color="BFBFBF")
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
MM = '#,##0.0;(#,##0.0);-'
M0 = '#,##0;(#,##0);-'
PC = '0.0%;(0.0%);-'
DT = 'yyyy/m'

wb = openpyxl.Workbook()
wb.remove(wb.active)


def band(ws, row, text, last=8):
    for c in range(1, last + 1):
        ws.cell(row=row, column=c).fill = FL_H
    ws.cell(row=row, column=1, value=text).font = F_H1


def sec(ws, row, text, last=8, fill=FL_S):
    for c in range(1, last + 1):
        ws.cell(row=row, column=c).fill = fill
    ws.cell(row=row, column=1, value=text).font = F_H2


class Inputs:
    def __init__(self, ws, row, vcol=3, ncol=4):
        self.ws, self.r, self.vc, self.nc = ws, row, vcol, ncol
        self.ref = {}

    def add(self, key, label, value, fmt=MM, note="", formula=False):
        ws = self.ws
        ws.cell(row=self.r, column=1, value=label).font = F_BK
        c = ws.cell(row=self.r, column=self.vc, value=value)
        c.font = F_BK if formula else F_IN
        if not formula:
            c.fill = FL_Y
        c.number_format = fmt
        c.border = BOX
        c.alignment = Alignment(horizontal="right")
        if note:
            ws.cell(row=self.r, column=self.nc, value=note).font = F_NT
        self.ref[key] = f"'{ws.title}'!${CL(self.vc)}${self.r}"
        self.r += 1
        return self.ref[key]

    def head(self, text):
        self.r += 1
        sec(self.ws, self.r, text, 6)
        self.r += 1


def month_header(ws, row0, start_ref):
    ws.cell(row=row0, column=1, value="項　目").font = F_TH
    ws.cell(row=row0 + 1, column=1, value="会計年度").font = F_NT
    ws.cell(row=row0 + 2, column=1, value="月番号").font = F_NT
    for m in range(1, N + 1):
        c = C0 + m - 1
        a = CL(c)
        d = ws.cell(row=row0, column=c, value=f"={start_ref}" if m == 1 else f"=EDATE({CL(c-1)}{row0},1)")
        d.number_format = DT; d.font = F_TH; d.fill = FL_T; d.border = BOX
        d.alignment = Alignment(horizontal="center")
        f = ws.cell(row=row0 + 1, column=c,
                    value=f'="FY"&IF(MONTH({a}{row0})>=4,YEAR({a}{row0}),YEAR({a}{row0})-1)')
        f.font = F_NT; f.alignment = Alignment(horizontal="center")
        k = ws.cell(row=row0 + 2, column=c, value=m)
        k.font = F_NT; k.alignment = Alignment(horizontal="center")
        ws.column_dimensions[a].width = 8.5


def mrow(ws, r, label, ftext, fmt=MM, bold=False, fill=None, font=None):
    ws.cell(row=r, column=1, value=label).font = F_BD if bold else F_BK
    for m in range(1, N + 1):
        c = CL(C0 + m - 1)
        p = CL(C0 + m - 2) if m > 1 else None
        val = ftext(c, p, m)
        cell = ws.cell(row=r, column=C0 + m - 1, value=val)
        cell.number_format = fmt
        cell.font = font or (F_BD if bold else F_BK)
        if fill:
            cell.fill = fill
    if fill:
        ws.cell(row=r, column=1).fill = fill
        ws.cell(row=r, column=2).fill = fill


class Rows:
    """月次シートに行を積み、キー→行番号を保持する。"""
    def __init__(self, ws, r):
        self.ws, self.r, self.k = ws, r, {}

    def add(self, key, label, f, fmt=MM, bold=False, fill=None):
        mrow(self.ws, self.r, label, f, fmt, bold, fill)
        if key:
            self.k[key] = self.r
        self.r += 1
        return self.r - 1

    def sec(self, text, fill=FL_S):
        sec(self.ws, self.r, text, 2, fill)
        self.r += 1

    def gap(self):
        self.r += 1


def mnum(date_cell, start_ref):
    return f"=(YEAR({date_cell})-YEAR({start_ref}))*12+MONTH({date_cell})-MONTH({start_ref})+1"


# =====================================================================
# 前提条件（① ブラッスリー・ブーランジェリー／③ 資金／HD）
# =====================================================================
ws = wb.create_sheet("前提条件")
ws.sheet_view.showGridLines = False
ws.column_dimensions["A"].width = 44
ws.column_dimensions["B"].width = 2
for c in "CDEF": ws.column_dimensions[c].width = 12
ws.column_dimensions["G"].width = 70
band(ws, 1, "前提条件（① ブラッスリー／ブーランジェリー・② オーベルジュのフィー・③ 資金）　単位：百万円", 7)
ws["A2"] = "青字＝入力値。② オーベルジュの施設側（開発・分譲・運営）の前提は【参考】施設ごとのシートにある（連結外）。"
ws["A2"].font = F_NT
I = Inputs(ws, 3, vcol=3, ncol=7)
I.head("■ 計画期間")
START = I.add("start", "計画開始月（月次表の初月）", dt.date(2027, 4, 1), DT, "FY2027〜FY2031の60か月（FY＝4月〜翌3月）")
I.head("■ ① ブラッスリー 売上（六本木ミッドタウン＝標準店）")
REVF = I.add("rev_full", "満年度 売上高（年）", 460.0, MM, "183.59㎡(55.5坪)・123席・年363日営業・稼働率80%（2026/8/3提出P&L）。客単価 昼4,000円・夜15,000円")
RAMP0 = I.r
I.add("ramp1", "立上り率　運営1年目（開業1〜12か月目）", 0.90, PC, "ブーランジェリーにも同じ立上りを適用")
I.add("ramp2", "立上り率　運営2年目", 0.98, PC)
I.add("ramp3", "立上り率　運営3年目以降", 1.00, PC)
RAMP = f"'前提条件'!$C${RAMP0}:$C${RAMP0+2}"
I.head("■ ① ブラッスリー 季節変動（4月＝100の指数）")
NORM = I.add("seas_norm", "年額を満年度に合わせる（1=正規化する／0=しない）", 1, M0,
             "1：月の山谷だけを付け、年額は満年度のまま。0：4月＝満年度÷12（年額はテラス有−8.3%、無−4.2%）")
for j, t in enumerate(["テラス有\n指数", "テラス無\n指数", "テラス有\n係数", "テラス無\n係数"]):
    c = ws.cell(row=I.r, column=3 + j, value=t); c.font = F_TH; c.fill = FL_T; c.border = BOX
    c.alignment = Alignment(horizontal="center", wrap_text=True)
ws.cell(row=I.r, column=1, value="月").font = F_TH
ws.row_dimensions[I.r].height = 28
I.r += 1
SEAS0 = I.r
TERR = [75, 75, 100, 100, 100, 90, 90, 90, 95, 95, 90, 100]
NOTERR = [80, 80, 110, 100, 100, 80, 80, 80, 100, 100, 110, 130]
for mo in range(1, 13):
    rr = I.r
    ws.cell(row=rr, column=1, value=f"　{mo}月").font = F_BK
    for j, v in enumerate([TERR[mo-1], NOTERR[mo-1]]):
        x = ws.cell(row=rr, column=3 + j, value=v); x.font = F_IN; x.fill = FL_Y; x.number_format = M0; x.border = BOX
    for j, src in enumerate(["C", "D"]):
        x = ws.cell(row=rr, column=5 + j, value=f"=IF({NORM}=1,{src}{rr}/AVERAGE(${src}${SEAS0}:${src}${SEAS0+11}),{src}{rr}/100)")
        x.number_format = '0.000'; x.border = BOX; x.font = F_BK
    I.r += 1
ws.cell(row=SEAS0, column=7, value="六本木（テラス有）：1・2月75、3〜5月100、6〜8月90、9・10月95、11月90、12月100").font = F_NT
ws.cell(row=SEAS0 + 1, column=7, value="テラス無：1・2月80、3月110、4・5月100、6〜8月80、9・10月100、11月110、12月130").font = F_NT
TERR_F = f"'前提条件'!$E${SEAS0}:$E${SEAS0+11}"
NOTERR_F = f"'前提条件'!$F${SEAS0}:$F${SEAS0+11}"
NOTERR_IDX = f"'前提条件'!$D${SEAS0}:$D${SEAS0+11}"
I.head("■ ① ブラッスリー 変動費率（対売上）")
ws.cell(row=I.r, column=1, value="費　目").font = F_TH
for j, t in enumerate(["1年目", "2年目", "3年目以降"]):
    c = ws.cell(row=I.r, column=3 + j, value=t); c.font = F_TH; c.fill = FL_T; c.border = BOX
    c.alignment = Alignment(horizontal="center")
I.r += 1
VAR = [("cogs", "売上原価", 0.295, 0.290, 0.285), ("labor", "人件費", 0.345, 0.335, 0.325),
       ("outs", "業務委託費・消耗品他", 0.024, 0.022, 0.020), ("adv", "広告宣伝費・販売促進費", 0.014, 0.014, 0.014),
       ("oth", "その他経費", 0.005, 0.005, 0.005), ("util", "水道光熱費", 0.040, 0.038, 0.036),
       ("roy", "ロイヤリティ", 0.040, 0.040, 0.040), ("ins", "保険・租税公課", 0.007, 0.007, 0.007),
       ("ffe", "修繕維持費（FFE）", 0.025, 0.025, 0.025)]
RATE = {}
for key, lab, a, b, c_ in VAR:
    ws.cell(row=I.r, column=1, value=lab).font = F_BK
    for j, v in enumerate([a, b, c_]):
        x = ws.cell(row=I.r, column=3 + j, value=v); x.font = F_IN; x.fill = FL_Y; x.number_format = PC; x.border = BOX
    RATE[key] = [f"'前提条件'!${CL(3+j)}${I.r}" for j in range(3)]
    I.r += 1
I.head("■ ① ブラッスリー 地方店の前提（出店計画シートで地方=1の店に適用）")
I.add("loc_food", "料理単価（六本木比）", 0.85, PC, "戸髙さんご指摘：地方は客単価が下がる")
I.add("loc_drink", "ワイン・飲料単価（六本木比）", 0.70, PC)
I.add("food_mix", "料理の売上構成比（六本木）", 0.65, PC, "料理65%：飲料35%（統合モデル）")
I.add("loc_px", "地方店の客単価（六本木比）", f"={I.ref['food_mix']}*{I.ref['loc_food']}+(1-{I.ref['food_mix']})*{I.ref['loc_drink']}", PC, "＝65%×85%＋35%×70%", formula=True)
I.add("seats0", "席数（六本木）", 123, M0, "2026/8/3提出P&L（55.5坪）")
I.add("occ0", "稼働率（六本木）", 0.80, PC, "2026/8/3提出P&L")
I.add("loc_occ", "地方店の稼働率", 0.60, PC, "12/4：ひらまつ（レストラン売上 1店平均約2.7億円）並みにするための前提。同じ席数なら売上＝4.6億×79.75%×60/80≒2.75億円")
I.add("loc_seats", "地方店の席数", 136, M0, "12/4：面積を六本木の約1.1倍（約61坪）にして売上の減少を抑え、5年累計の営業利益を前回計画と同額にそろえた席数。内装費・保証金の総額は横ばい（増加分はデベロッパー負担）")
I.add("loc_sales_same", "参考：六本木と同じ席数での地方店の売上（六本木比）", f"={I.ref['loc_px']}*{I.ref['loc_occ']}/{I.ref['occ0']}", PC, "≒59.8%＝約2.75億円（ひらまつ並み）", formula=True)
I.add("loc_rent", "賃料単価（六本木比）", 0.70, PC, "坪あたり賃料が7掛け。固定家賃は面積（席数）に比例して増える")
I.add("loc_lab", "人件費（六本木比）", 0.80, PC, "人件費率×0.8（地方の賃金水準）")
I.add("loc_sales", "地方店の満年度売上（六本木比）", f"={I.ref['loc_px']}*{I.ref['loc_seats']}/{I.ref['seats0']}*{I.ref['loc_occ']}/{I.ref['occ0']}", PC,
      "＝客単価79.75%×席数比×稼働率比。満年度売上＝4.6億円×この率", formula=True)
I.add("loc_rev", "参考：地方店の満年度売上（百万円）", f"={REVF}*{I.ref['loc_sales']}", MM, "", formula=True)
I.add("loc_res", "賃料・人件費の差額を予備費として計上（1=する／0=しない）", 0, M0, "12/4：0（売上をひらまつ並みに下げ、費用は売上に比例して下がる前提にしたため、予備費のバッファーは置かない）")
I.head("■ ① ブラッスリー 家賃・初期投資・分割払い")
I.add("rent_m", "地代家賃（固定）月額", 2.22, MM)
I.add("pct_rate", "歩合家賃率", 0.07, PC)
I.add("pct_thr", "歩合家賃 閾値（年額売上）", 331.4, MM, "月額換算＝÷12")
I.add("inv_body", "事業費（設計・内装施工・OSE/FF&E）", 194.0, MM)
I.add("inv_prep", "開業準備金", 4.0, MM)
I.add("inv_dep", "保証金（非償却）", 39.0, MM)
I.add("dep_years", "平均償却年数（年）", 10.0, MM)
I.add("inst_int", "分割対象：内装工事費", 100.0, MM, "月833千円×120回")
I.add("inst_int_n", "　分割回数（内装）", 120, M0)
I.add("inst_dep", "分割対象：保証金", 38.9, MM, "月463千円×84回")
I.add("inst_dep_n", "　分割回数（保証金）", 84, M0)
I.head("■ ① ブーランジェリー（併設オプション：出店計画シートで店ごとに1を入れると追加）")
I.add("bk_rev", "満年度 月商", 10.0, MM, "月1,000万円（本スレッド冒頭の前提。JALUX渋谷店の実績 月商約1,015万円）")
I.add("bk_cogs", "原価率", 0.25, PC)
I.add("bk_lab", "人件費率", 0.30, PC)
I.add("bk_rent", "家賃比率（30坪想定）", 0.07, PC)
I.add("bk_roy", "ロイヤリティ率", 0.04, PC, "TM契約条件（ブーランジェリー4.0%）")
I.add("bk_oth", "その他店舗経費率", 0.147, PC, "→ EBITDA率19.3%")
I.add("bk_int", "内装費（10年償却）", 40.0, MM)
I.add("bk_dep", "保証金（非償却）", 10.0, MM)
I.add("bk_open", "オープンコスト（開業月に費用計上）", 5.0, MM)
I.head("■ ① ブラッスリー本部費（年額）")
HQ0 = I.r
for i, (f, v) in enumerate(zip(FY, [15.0, 28.0, 40.0, 48.0, 55.0])):
    I.add(f"hq{i}", f"本部費　{f}", v, MM, "旧計画どおり。月次は÷12" if i == 0 else "")
HQ = f"'前提条件'!$C${HQ0}:$C${HQ0+4}"
I.head("■ ② オーベルジュ 企画・マネジメントフィー（開発資金は投資家。TM事業の投下資本・借入なし）")
I.add("af_fee", "企画・マネジメントフィー（1施設あたり）", 100.0, MM, "保守的に1施設1億円。開業の1年前のWineBank決算期（10月〜翌9月）に月割りで計上（出店計画シート）")
I.add("af_cost", "直接費率（対フィー）", 0.10, PC, "【仮置き】企画・マネジメントの外注費・人件費")
I.head("■ ③ 資金（株式会社Brasserie Thierry Marx）")
I.add("cash0", "期首現金残高（2027年4月初）", 111.4, MM, "【要確認】払込資本146.4（12/15増資・2月末P3払込後）−DES 35.0。開業前の支出を控除した2027年3月末残高に差し替え")
I.add("eq_month", "WineBankからの資金 実行月", dt.date(2027, 4, 1), DT, "WineBankの現金増資1.5億円（2027年3月末）を出店資金に充当")
I.add("eq_amt", "WineBankからの資金 金額", 150.0, MM, "【要確定】増資か貸付か")
I.add("ln_month", "追加借入 実行月", dt.date(2029, 7, 1), DT, "3号店（大阪）の出店時")
I.add("ln_amt", "追加借入 金額", 100.0, MM, "12/4：ワイン・美術品在庫（1号店50・2号店以降10）を戻すと2029/12に▲11.9となるため1億円。最低月末残高 25.7（2028/10）。バリュエーションでは保守的に3.4億円を控除")
I.add("ln_rate", "追加借入 金利（年）", 0.020, PC, "【仮置き】計画期間中は返済据置")
I.add("inst_rate", "家主の分割払い 金利（年）", 0.030, PC, "分割払いの月初残高×3%÷12（リカバリープランの前提）")
I.add("own", "WineBankの持分", 0.8132, PC, "アピシウス株主の2,033株（81.3%）を株式交付で取得。外部株主18.7%は交換義務なし・残る前提")
P = I.ref

# =====================================================================
# 出店計画（① ブラッスリー9店／② オーベルジュ3施設）
# =====================================================================
wo = wb.create_sheet("出店計画")
wo.sheet_view.showGridLines = False
band(wo, 1, "出店計画（① ブラッスリー 9店／② オーベルジュ 3施設）", 13)
wo["A2"] = "青字＝入力。開業年月・テラス有無・ブーランジェリー併設（1/0）を変えると全シートが連動。地名は仮置き。"
wo["A2"].font = F_NT
heads = ["No", "店舗名（仮）", "開業年月", "月番号", "会計年度", "契約金", "初期投資計", "償却対象", "分割対象", "開業時現金支出", "テラス", "ブーランジェリー\n併設(1/0)", "地方\n(1/0)", "ワイン・\n美術品在庫"]
for j, h in enumerate(heads):
    c = wo.cell(row=4, column=1 + j, value=h); c.font = F_TH; c.fill = FL_T; c.border = BOX
    c.alignment = Alignment(horizontal="center", wrap_text=True)
wo.row_dimensions[4].height = 30
BSTORES = [(1, "六本木ミッドタウン", dt.date(2027, 4, 1), 10.0, "有"), (2, "札幌（仮）", dt.date(2028, 10, 1), 10.0, "無"),
           (3, "大阪（仮）", dt.date(2029, 7, 1), 10.0, "無"), (4, "首都圏（仮）", dt.date(2029, 12, 1), 5.0, "無"),
           (5, "名古屋（仮）", dt.date(2030, 10, 1), 5.0, "無"), (6, "博多（仮）", dt.date(2031, 4, 1), 5.0, "無"),
           (7, "京都（仮）", dt.date(2031, 10, 1), 5.0, "無"), (8, "横浜（仮）", dt.date(2032, 1, 1), 5.0, "無"),
           (9, "仙台（仮）", dt.date(2032, 3, 1), 5.0, "無")]
BREF = []
for i, (no, name, d, fee, ter) in enumerate(BSTORES):
    r = 5 + i
    wo.cell(row=r, column=1, value=no)
    wo.cell(row=r, column=2, value=name)
    x = wo.cell(row=r, column=3, value=d); x.font = F_IN; x.fill = FL_Y; x.number_format = DT
    wo.cell(row=r, column=4, value=mnum(f"C{r}", P['start']))
    wo.cell(row=r, column=5, value=f'="FY"&IF(MONTH(C{r})>=4,YEAR(C{r}),YEAR(C{r})-1)')
    x = wo.cell(row=r, column=6, value=fee); x.font = F_IN; x.fill = FL_Y; x.number_format = MM
    wo.cell(row=r, column=7, value=f"=F{r}+{P['inv_body']}+{P['inv_prep']}+{P['inv_dep']}+N{r}").number_format = MM
    wo.cell(row=r, column=8, value=f"=G{r}-{P['inv_dep']}-N{r}").number_format = MM
    wo.cell(row=r, column=9, value=f"={P['inst_int']}+{P['inst_dep']}").number_format = MM
    wo.cell(row=r, column=10, value=f"=G{r}-I{r}").number_format = MM
    x = wo.cell(row=r, column=11, value=ter); x.font = F_IN; x.fill = FL_Y; x.alignment = Alignment(horizontal="center")
    x = wo.cell(row=r, column=12, value=0); x.font = F_IN; x.fill = FL_Y; x.alignment = Alignment(horizontal="center")
    x = wo.cell(row=r, column=13, value=0 if no == 1 else 1); x.font = F_IN; x.fill = FL_Y; x.alignment = Alignment(horizontal="center")
    x = wo.cell(row=r, column=14, value=50.0 if no == 1 else 10.0); x.font = F_IN; x.fill = FL_Y; x.number_format = MM
    for cc in range(1, 15):
        wo.cell(row=r, column=cc).border = BOX
        if wo.cell(row=r, column=cc).font != F_IN:
            wo.cell(row=r, column=cc).font = F_BK
    BREF.append(dict(name=name, om=f"'出店計画'!$D${r}", dep=f"'出店計画'!$H${r}", cash=f"'出店計画'!$J${r}",
                     ter=f"'出店計画'!$K${r}", bak=f"'出店計画'!$L${r}", loc=f"'出店計画'!$M${r}"))
wo["A15"] = "契約金：1〜3号店 各1,000万円、4号店以降 各500万円。2032年1月・3月開業の2店はFY2031末の数か月のみ計上。"
wo["A15"].font = F_NT
wo["A16"] = "ブーランジェリー併設：1を入れた店舗に、月商1,000万円（満年度）・EBITDA率19.3%・内装4,000万＋保証金1,000万＋オープンコスト500万のブーランジェリーを同時開業で追加。"
wo["A16"].font = F_NT
wo["A17"] = "地方(1/0)：1の店は客単価79.75%・稼働率60%・136席（約61坪）で満年度売上3.04億円、固定家賃は坪単価7掛け×面積、人件費率×0.8（前提条件シート）。初期値は2号店以降すべて1。"
wo["A17"].font = F_NT
wo["A18"] = "ワイン・美術品在庫（12/4 戸髙さんご指摘で復活）：10/29版どおり1号店5,000万円、2号店以降1,000万円。開業時の現金支出に含め、償却しない（在庫・美術品として資産計上）。"
wo["A18"].font = F_NT

r = 19
sec(wo, r, "■ ② オーベルジュ（開発資金は投資家。WineBankグループは企画・マネジメントフィー1施設1億円を、開業の1年前のWineBank決算期に計上）", 13)
r += 1
for j, h in enumerate(["No", "施設名（仮）", "開業年月", "月番号", "会計年度", "【参考】施設シート", "フィー計上 開始", "フィー計上 終了"]):
    c = wo.cell(row=r, column=1 + j, value=h); c.font = F_TH; c.fill = FL_T; c.border = BOX
    c.alignment = Alignment(horizontal="center")
AUB = [("A1", "余市", dt.date(2030, 7, 1), "②余市"),
       ("A2", "軽井沢 or 熱海", dt.date(2031, 7, 1), "②軽井沢・熱海"),
       ("A3", "京都 or 箱根", dt.date(2032, 3, 1), "②京都・箱根")]
AOPEN = {}
AFEE = []
for i, (no, name, d, sh) in enumerate(AUB):
    rr = r + 1 + i
    wo.cell(row=rr, column=1, value=no); wo.cell(row=rr, column=2, value=f"オーベルジュ {name}")
    x = wo.cell(row=rr, column=3, value=d); x.font = F_IN; x.fill = FL_Y; x.number_format = DT
    wo.cell(row=rr, column=4, value=mnum(f"C{rr}", P['start']))
    wo.cell(row=rr, column=5, value=f'="FY"&IF(MONTH(C{rr})>=4,YEAR(C{rr}),YEAR(C{rr})-1)')
    wo.cell(row=rr, column=6, value=f"『{sh}』シート")
    x = wo.cell(row=rr, column=7, value=f"=DATE(YEAR(C{rr})+IF(MONTH(C{rr})>=10,1,0)-2,10,1)"); x.number_format = DT
    x = wo.cell(row=rr, column=8, value=f"=EOMONTH(G{rr},11)"); x.number_format = DT
    AFEE.append((f"'出店計画'!$G${rr}", f"'出店計画'!$H${rr}"))
    for cc in range(1, 9):
        wo.cell(row=rr, column=cc).border = BOX
        if wo.cell(row=rr, column=cc).font != F_IN:
            wo.cell(row=rr, column=cc).font = F_BK
    AOPEN[sh] = (f"'出店計画'!$D${rr}", name)
wo.cell(row=r + 6, column=1, value="※ フィー計上期間＝開業月を含むWineBank決算期（10月〜翌9月）の1つ前の期。余市（2030/7開業）→2028/10〜2029/9（29/9期）、軽井沢or熱海→30/9期、京都or箱根→31/9期。").font = F_NT
wo.cell(row=r + 5, column=1, value="※ A3は「2032年開業」を5か年（〜2032年3月）に収めるため2032年3月開業とした（京都は春の繁忙期の入口）。夏開業とする場合は計画期間外になる。").font = F_RD
for c, w in zip("ABCDEFGHIJKLM", [5, 22, 10, 8, 9, 9, 11, 10, 10, 13, 7, 12, 7]):
    wo.column_dimensions[c].width = w


# =====================================================================
# ② オーベルジュ（施設ごとのシートを同じ関数で生成）
# =====================================================================
def build_auberge(sh, site, open_ref, acq_d, con_d, s_start_d, seas, seas_note, land_note):
    wy = wb.create_sheet(sh)
    wy.sheet_view.showGridLines = False
    wy.column_dimensions["A"].width = 46
    wy.column_dimensions["B"].width = 8
    for c in "CDEFG": wy.column_dimensions[c].width = 12
    band(wy, 1, f"【参考・連結外】② オーベルジュ　{site}　投資家SPC側の収支（20室・延床900坪／ホテルコンド分譲＋業績連動配当）　単位：百万円", 10)
    wy["A2"] = "開発資金は投資家にお願いするため、このシートの開発・分譲・借入・運営はTM事業の損益・資金繰りに含めない（施設側の事業性の確認用）。上段＝前提と満年度の試算、下段＝60か月の月次展開。"
    wy["A2"].font = F_NT
    Y = Inputs(wy, 3, vcol=3, ncol=4)
    Y.head("■ スケジュール")
    Y.add("acq_d", "土地取得月", acq_d, DT, "許認可の前に取得")
    Y.add("acq_m", "　取得月番号", mnum(f"C{Y.r-1}", P['start']), M0, formula=True)
    Y.add("con_d", "着工月", con_d, DT)
    Y.add("con_m", "　着工月番号", mnum(f"C{Y.r-1}", P['start']), M0, formula=True)
    Y.add("con_n", "工期（か月）", 24, M0)
    Y.add("cmp_m", "　竣工・引渡月番号", f"={Y.ref['con_m']}+{Y.ref['con_n']}-1", M0, "分譲住戸の引渡＝竣工月", formula=True)
    Y.add("opn_m", "　開業月番号（出店計画シートより）", f"={open_ref}", M0, formula=True)
    Y.head("■ 客室構成（料金は2名・食事付き）")
    wy.cell(row=Y.r, column=1, value="タイプ").font = F_TH
    for j, t in enumerate(["面積(坪/室)", "室数", "1泊料金(円)", "FF&E(/室)"]):
        c = wy.cell(row=Y.r, column=3 + j, value=t); c.font = F_TH; c.fill = FL_T; c.border = BOX
        c.alignment = Alignment(horizontal="center")
    Y.r += 1
    RT0 = Y.r
    for name, a, n, adr, ff in [("ヴィラ（独立棟）", 30, 10, 175000, 15), ("ホテル客室（レストラン棟内）", 20, 10, 100000, 10)]:
        wy.cell(row=Y.r, column=1, value=name).font = F_BK
        for j, v in enumerate([a, n, adr, ff]):
            x = wy.cell(row=Y.r, column=3 + j, value=v); x.font = F_IN; x.fill = FL_Y; x.border = BOX; x.number_format = '#,##0'
        Y.r += 1
    RT1 = Y.r - 1
    Y.add("rooms", "総室数", f"=SUM(D{RT0}:D{RT1})", M0, formula=True)
    Y.add("sen", "客室 専有面積 計（坪）＝分譲対象", f"=SUMPRODUCT(C{RT0}:C{RT1},D{RT0}:D{RT1})", MM, formula=True)
    Y.add("adr_sum", "全室満室時の宿泊売上（円/泊）", f"=SUMPRODUCT(D{RT0}:D{RT1},E{RT0}:E{RT1})", M0, formula=True)
    Y.add("ffe_room", "FF&E 客室 計", f"=SUMPRODUCT(D{RT0}:D{RT1},F{RT0}:F{RT1})", MM, formula=True)
    Y.add("own_n", "オーナー利用泊数（室・年）", 12, M0, "オーナー利用分は宿泊売上ゼロ")
    Y.add("sell_r", "販売可能泊数の比率", f"=(365-{Y.ref['own_n']})/365", PC, formula=True)
    Y.head("■ 建物・総事業費")
    Y.add("rest_t", "レストラン（50坪×2）", 100, MM)
    Y.add("com_t", "共用部（100坪＋200坪）", 300, MM)
    Y.add("gross", "延床面積（坪）", f"={Y.ref['sen']}+{Y.ref['rest_t']}+{Y.ref['com_t']}", MM, formula=True)
    Y.add("unit", "建築費 坪単価（万円/坪）", 200, M0)
    Y.add("c_build", "建築費（本体）", f"={Y.ref['gross']}*{Y.ref['unit']}/100", MM, "900坪×坪200万＝1,800", formula=True)
    Y.add("des_r", "設計監理料率", 0.07, PC, "以下、建築費に含まれない項目（不要なら0）")
    Y.add("c_des", "設計監理料", f"={Y.ref['c_build']}*{Y.ref['des_r']}", MM, formula=True)
    Y.add("c_ons", "温泉工事（源泉掘削＋ポンプ）", 100.0, MM, "成功率40〜60%")
    Y.add("c_civ", "造成・外構", 250.0, MM)
    Y.add("c_inf", "インフラ引込", 150.0, MM)
    Y.add("c_ffe_r", "FF&E 客室", f"={Y.ref['ffe_room']}", MM, formula=True)
    Y.add("c_ffe_c", "FF&E 共用・レストラン", 100.0, MM)
    Y.add("c_pre", "開業前費用", 150.0, MM)
    Y.add("cont_r", "予備費率", 0.05, PC)
    Y.add("c_land", "土地取得", 50.0, MM, land_note)
    Y.add("c_buildsum", "建設関連（本体＋設計＋温泉＋造成＋インフラ）予備費込", f"=({Y.ref['c_build']}+{Y.ref['c_des']}+{Y.ref['c_ons']}+{Y.ref['c_civ']}+{Y.ref['c_inf']})*(1+{Y.ref['cont_r']})", MM, "工期中に均等支出", formula=True)
    Y.add("c_ffesum", "FF&E 予備費込", f"=({Y.ref['c_ffe_r']}+{Y.ref['c_ffe_c']})*(1+{Y.ref['cont_r']})", MM, "竣工前2か月で支出", formula=True)
    Y.add("c_presum", "開業前費用 予備費込", f"={Y.ref['c_pre']}*(1+{Y.ref['cont_r']})", MM, "開業前6か月で支出", formula=True)
    Y.add("tpc", "総事業費", f"={Y.ref['c_buildsum']}+{Y.ref['c_ffesum']}+{Y.ref['c_presum']}+{Y.ref['c_land']}", MM, formula=True)
    wy[Y.ref['tpc'].split('!')[1].replace('$', '')].fill = FL_K
    Y.head("■ ホテルコンド分譲")
    Y.add("s_unit", "分譲 坪単価（万円/坪）", 1000, M0, "ヴィラ30坪＝3億、ホテル客室20坪＝2億（箱根強羅は専有坪2,000万超）")
    Y.add("s_total", "分譲総額", f"={Y.ref['sen']}*{Y.ref['s_unit']}/100", MM, formula=True)
    Y.add("s_cost", "分譲原価（引渡時に計上）", f"={Y.ref['tpc']}", MM, "総事業費の全額（保守的な扱い）", formula=True)
    Y.add("s_fee", "販売経費率", 0.06, PC)
    Y.add("s_dep", "契約時手付金率", 0.20, PC, "残金は引渡時")
    Y.add("s_start_d", "販売開始月", s_start_d, DT, "着工と同時")
    Y.add("s_start", "　販売開始月番号", mnum(f"C{Y.r-1}", P['start']), M0, formula=True)
    Y.add("s_period", "販売期間（か月）", 18, M0)
    Y.head("■ オーナー配当＝MAX（営業利益×1/3、販売価格×1%）")
    Y.add("div_share", "営業利益に対する配当割合", 1/3, PC)
    Y.add("div_floor", "最低保証（販売価格に対する率）", 0.01, PC, "毎月1/12を支払い、年度末（3月）に1/3との差額を精算")
    Y.add("div_rest", "配当原資に外来レストランの利益を含めるか（1/0）", 0, M0, "客室に連動＝0")
    Y.head("■ 建設資金借入")
    Y.add("ln_r", "借入比率（各支出に対して）", 0.65, PC)
    Y.add("ln_i", "金利（年）", 0.020, PC, "引渡時に一括返済")
    Y.head("■ 宿泊部門（料金は食事込み）")
    Y.add("occ", "客室稼働率（販売可能泊数に対して）", 0.60, PC)
    Y.add("v_rate", "変動費率", 0.27, PC, "料理・飲料原価12%＋販売手数料10%＋消耗品5%")
    FX0 = Y.r
    for k, lab, v in [("f_lab", "固定費：人件費（年）", 186.0), ("f_utl", "固定費：水道光熱費（年）", 41.0),
                      ("f_rep", "固定費：修繕費（年）", 18.0), ("f_tax", "固定費：保険・租税公課（年）", 12.0),
                      ("f_ga", "固定費：一般管理費（年）", 29.0)]:
        Y.add(k, lab, v, MM)
    Y.add("f_tot", "固定費 計（年）", f"=SUM(C{FX0}:C{Y.r-1})", MM, formula=True)
    Y.add("snow", "除雪費（年・12〜3月）", 5.0 if site == "余市" else 0.0, MM, "余市のみ")
    Y.head("■ 外来レストラン（50坪×2）")
    Y.add("r_dn", "外来ディナー（名/日）", 15, M0)
    Y.add("r_dpx", "外来ディナー客単価（円）", 15000, M0)
    Y.add("r_ln", "外来ランチ（名/日）", 30, M0)
    Y.add("r_lpx", "外来ランチ客単価（円）", 6000, M0)
    Y.add("r_days", "年間営業日数", 300, M0)
    Y.add("r_eb", "外来レストランEBITDA率", 0.18, PC)
    Y.head("■ 立上り・季節")
    Y.add("a_ramp1", "運営1年目 立上り率", 0.90, PC)
    Y.add("a_ramp2", "運営2年目 立上り率", 0.98, PC)
    Y.add("a_ramp3", "運営3年目以降 立上り率", 1.00, PC)
    ARAMP = f"'{sh}'!$C${Y.r-3}:$C${Y.r-1}"
    AS0 = Y.r
    for mo, v in zip(range(1, 13), seas):
        Y.add(f"as{mo}", f"季節指数　{mo}月", v, '0.00', seas_note if mo == 1 else "")
    ASEAS = f"'{sh}'!$C${AS0}:$C${AS0+11}"
    Y.add("as_avg", "　季節指数 平均（確認用）", f"=AVERAGE(C{AS0}:C{AS0+11})", '0.000', "1.000であること", formula=True)
    YR = Y.ref
    Y.head("■ 満年度の試算（運営3年目以降・年額）")
    Y.add("fy_hrev", "宿泊売上（食事込み）", f"={YR['adr_sum']}*365*{YR['sell_r']}*{YR['occ']}/1000000", MM, formula=True)
    Y.add("fy_hop", "宿泊部門 営業利益（配当前）", f"={YR['fy_hrev']}*(1-{YR['v_rate']})-{YR['f_tot']}-{YR['snow']}", MM, formula=True)
    Y.add("fy_rrev", "外来レストラン売上", f"=({YR['r_dn']}*{YR['r_dpx']}+{YR['r_ln']}*{YR['r_lpx']})*{YR['r_days']}/1000000", MM, formula=True)
    Y.add("fy_reb", "外来レストランEBITDA", f"={YR['fy_rrev']}*{YR['r_eb']}", MM, formula=True)
    Y.add("fy_div", "オーナー配当（1/3と1%の高い方）", f"=MAX(MAX(0,{YR['fy_hop']}+IF({YR['div_rest']}=1,{YR['fy_reb']},0))*{YR['div_share']},{YR['s_total']}*{YR['div_floor']})", MM, formula=True)
    Y.add("fy_ops", "運営EBITDA（配当後・レストラン含む）", f"={YR['fy_hop']}-{YR['fy_div']}+{YR['fy_reb']}", MM, formula=True)
    wy[YR['fy_ops'].split('!')[1].replace('$', '')].fill = FL_K
    Y.add("fy_pl", "分譲損益（引渡時・一括）", f"={YR['s_total']}*(1-{YR['s_fee']})-{YR['s_cost']}", MM, formula=True)
    wy[YR['fy_pl'].split('!')[1].replace('$', '')].fill = FL_K
    Y.add("fy_be", "損益分岐の稼働率（配当＝1%保証のとき）",
          f"=({YR['f_tot']}+{YR['snow']}+{YR['s_total']}*{YR['div_floor']}-{YR['fy_reb']})/(({YR['adr_sum']}*365*{YR['sell_r']}/1000000)*(1-{YR['v_rate']}))", PC, formula=True)

    YM = Y.r + 2
    band(wy, YM, f"{site}　月次展開（百万円）", 10)
    month_header(wy, YM + 1, P['start'])
    H, K = YM + 1, YM + 3
    R = Rows(wy, YM + 5)
    R.sec("■ 開発（土地取得・建設・FF&E・開業前）")
    R.add("d_land", "土地取得", lambda c, p, m: f"=IF({c}${K}={YR['acq_m']},{YR['c_land']},0)")
    R.add("d_build", "建設関連支出（工期中均等）", lambda c, p, m: f"=IF(AND({c}${K}>={YR['con_m']},{c}${K}<={YR['cmp_m']}),{YR['c_buildsum']}/{YR['con_n']},0)")
    R.add("d_ffe", "FF&E支出（竣工前2か月）", lambda c, p, m: f"=IF(AND({c}${K}>{YR['cmp_m']}-2,{c}${K}<={YR['cmp_m']}),{YR['c_ffesum']}/2,0)")
    R.add("d_pre", "開業前費用支出（開業前6か月）", lambda c, p, m: f"=IF(AND({c}${K}>={YR['opn_m']}-6,{c}${K}<{YR['opn_m']}),{YR['c_presum']}/6,0)")
    R.add("d_dev", "開発支出 計（土地除く）", lambda c, p, m: f"={c}{R.k['d_build']}+{c}{R.k['d_ffe']}+{c}{R.k['d_pre']}", bold=True)
    R.gap()
    R.sec("■ 建設資金借入")
    R.add("l_draw", "借入実行", lambda c, p, m: f"=({c}{R.k['d_land']}+{c}{R.k['d_dev']})*{YR['ln_r']}")
    LB = R.r + 1
    R.add("l_rep", "借入返済（引渡月に一括）", lambda c, p, m: (f"=IF({c}${K}={YR['cmp_m']},{c}{R.k['l_draw']},0)" if m == 1 else f"=IF({c}${K}={YR['cmp_m']},{p}{LB}+{c}{R.k['l_draw']},0)"))
    R.add("l_bal", "借入残高（月末）", lambda c, p, m: (f"={c}{R.k['l_draw']}-{c}{R.k['l_rep']}" if m == 1 else f"={p}{LB}+{c}{R.k['l_draw']}-{c}{R.k['l_rep']}"))
    assert R.k['l_bal'] == LB
    R.add("l_int", "支払利息", lambda c, p, m: ("=0" if m == 1 else f"={p}{R.k['l_bal']}*{YR['ln_i']}/12"))
    R.gap()
    R.sec("■ ホテルコンド分譲")
    R.add("s_depcash", "手付金受領（CF）", lambda c, p, m: f"=IF(AND({c}${K}>={YR['s_start']},{c}${K}<{YR['s_start']}+{YR['s_period']}),{YR['s_total']}*{YR['s_dep']}/{YR['s_period']},0)")
    R.add("s_balcash", "残金受領（CF・引渡月）", lambda c, p, m: f"=IF({c}${K}={YR['cmp_m']},{YR['s_total']}*(1-{YR['s_dep']}),0)")
    R.add("s_rev", "分譲売上（PL・引渡月）", lambda c, p, m: f"=IF({c}${K}={YR['cmp_m']},{YR['s_total']},0)")
    R.add("s_cogs", "分譲原価（PL・引渡月）", lambda c, p, m: f"=IF({c}${K}={YR['cmp_m']},{YR['s_cost']},0)")
    R.add("s_fee", "販売経費（PL・CFとも引渡月）", lambda c, p, m: f"=IF({c}${K}={YR['cmp_m']},{YR['s_total']}*{YR['s_fee']},0)")
    R.add("s_pl", "分譲損益", lambda c, p, m: f"={c}{R.k['s_rev']}-{c}{R.k['s_cogs']}-{c}{R.k['s_fee']}", bold=True)
    R.gap()
    R.sec("■ 宿泊部門（開業月から）")
    R.add("a_n", "営業月数", lambda c, p, m: f"=IF({c}${K}>={YR['opn_m']},{c}${K}-{YR['opn_m']}+1,0)", M0)
    R.add("a_open", "営業中フラグ", lambda c, p, m: f"=IF({c}{R.k['a_n']}>0,1,0)", M0)
    R.add("a_y", "運営年次", lambda c, p, m: f"=IF({c}{R.k['a_n']}=0,0,IF({c}{R.k['a_n']}<=12,1,IF({c}{R.k['a_n']}<=24,2,3)))", M0)
    R.add("a_k", "立上り×季節 係数", lambda c, p, m: f"=IF({c}{R.k['a_y']}=0,0,INDEX({ARAMP},{c}{R.k['a_y']})*INDEX({ASEAS},MONTH({c}${H})))", '0.00')
    R.add("a_d", "当月日数", lambda c, p, m: f"=DAY(EOMONTH({c}${H},0))", M0)
    R.add("a_occ", "実効稼働率", lambda c, p, m: f"=MIN(0.95,{YR['occ']}*{c}{R.k['a_k']})", PC)
    R.add("h_rev", "宿泊売上（食事込み）", lambda c, p, m: f"={YR['adr_sum']}*{c}{R.k['a_occ']}*{c}{R.k['a_d']}*{YR['sell_r']}/1000000", bold=True)
    R.add("h_var", "変動費（料理原価・手数料・消耗品）", lambda c, p, m: f"={c}{R.k['h_rev']}*{YR['v_rate']}")
    R.add("h_fix", "固定費（人件費・光熱・修繕・保険租税・一般管理）", lambda c, p, m: f"=IF({c}{R.k['a_n']}>0,{YR['f_tot']}/12,0)")
    R.add("h_snow", "除雪費", lambda c, p, m: f"=IF(AND({c}{R.k['a_n']}>0,OR(MONTH({c}${H})>=12,MONTH({c}${H})<=3)),{YR['snow']}/4,0)")
    R.add("h_op", "宿泊部門 営業利益（配当前）", lambda c, p, m: f"={c}{R.k['h_rev']}-{c}{R.k['h_var']}-{c}{R.k['h_fix']}-{c}{R.k['h_snow']}", bold=True, fill=FL_T)
    R.gap()
    R.sec("■ 外来レストラン（開業月から）")
    R.add("r_rev", "外来レストラン売上", lambda c, p, m: f"=IF({c}{R.k['a_n']}=0,0,({YR['r_dn']}*{YR['r_dpx']}+{YR['r_ln']}*{YR['r_lpx']})*{YR['r_days']}/12/1000000*{c}{R.k['a_k']})", bold=True)
    R.add("r_eb", "外来レストランEBITDA", lambda c, p, m: f"={c}{R.k['r_rev']}*{YR['r_eb']}")
    R.gap()
    R.sec("■ オーナー配当（毎月1%保証を支払い、3月に1/3との差額を精算）")
    R.add("o_base", "配当原資となる営業利益", lambda c, p, m: f"={c}{R.k['h_op']}+IF({YR['div_rest']}=1,{c}{R.k['r_eb']},0)")
    R.add("o_floor", "最低保証分（販売価格×1%÷12）", lambda c, p, m: f"=IF({c}{R.k['a_n']}>0,{YR['s_total']}*{YR['div_floor']}/12,0)")
    CB = R.r
    R.add("o_cbase", "年度累計 配当原資（4月で初期化）", lambda c, p, m: (f"={c}{R.k['o_base']}" if m == 1 else f"=IF(MONTH({c}${H})=4,0,{p}{CB})+{c}{R.k['o_base']}"))
    CF_ = R.r
    R.add("o_cfloor", "年度累計 最低保証分", lambda c, p, m: (f"={c}{R.k['o_floor']}" if m == 1 else f"=IF(MONTH({c}${H})=4,0,{p}{CF_})+{c}{R.k['o_floor']}"))
    R.add("o_true", "年度末精算（1/3が保証を上回った差額）", lambda c, p, m: f"=IF(AND(MONTH({c}${H})=3,{c}{R.k['a_n']}>0),MAX(0,{c}{R.k['o_cbase']}*{YR['div_share']}-{c}{R.k['o_cfloor']}),0)")
    R.add("o_pay", "オーナー配当 計", lambda c, p, m: f"={c}{R.k['o_floor']}+{c}{R.k['o_true']}", bold=True, fill=FL_T)
    R.gap()
    R.sec("■ 施設合計")
    R.add("y_rev", "運営売上（宿泊＋外来レストラン）", lambda c, p, m: f"={c}{R.k['h_rev']}+{c}{R.k['r_rev']}", bold=True, fill=FL_T)
    R.add("y_eb", "運営EBITDA（配当後）", lambda c, p, m: f"={c}{R.k['h_op']}-{c}{R.k['o_pay']}+{c}{R.k['r_eb']}", bold=True, fill=FL_T)
    wy.freeze_panes = wy.cell(row=K + 1, column=C0)
    return dict(sheet=sh, YR=YR, ROW=R.k)


YOICHI_SEAS = [1.05, 1.05, 0.80, 0.70, 0.85, 1.00, 1.25, 1.30, 1.20, 1.15, 0.70, 0.95]
FLAT = [1.00] * 12
AUBS = [
    build_auberge("②余市", "余市", AOPEN["②余市"][0], dt.date(2027, 10, 1), dt.date(2028, 7, 1), dt.date(2028, 7, 1),
                  YOICHI_SEAS, "冬＝キロロ・ニセコのスキー需要、夏〜秋＝収穫期が繁忙。11月・4〜5月が端境期（平均1.00）",
                  "【仮置き・要確認】約2,500坪×2万円/坪"),
    build_auberge("②軽井沢・熱海", "軽井沢 or 熱海", AOPEN["②軽井沢・熱海"][0], dt.date(2028, 10, 1), dt.date(2029, 7, 1), dt.date(2029, 7, 1),
                  FLAT, "【立地確定後に設定】軽井沢は夏に極端に偏り、熱海は通年型。初期値は平準（全月1.00）",
                  "【仮置き・要差し替え】余市と同額にしている。軽井沢・熱海の地価は余市の数倍〜数十倍"),
    build_auberge("②京都・箱根", "京都 or 箱根", AOPEN["②京都・箱根"][0], dt.date(2029, 7, 1), dt.date(2030, 3, 1), dt.date(2030, 3, 1),
                  FLAT, "【立地確定後に設定】京都は春・秋、箱根は通年型。初期値は平準（全月1.00）",
                  "【仮置き・要差し替え】余市と同額にしている。京都・箱根の地価は余市の数倍〜数十倍"),
]

# ---- ② オーベルジュ合計 ----
wt = wb.create_sheet("②オーベルジュ合計")
wt.sheet_view.showGridLines = False
wt.column_dimensions["A"].width = 40
wt.column_dimensions["B"].width = 4
band(wt, 1, "【参考・連結外】② オーベルジュ　投資家SPC側 3施設合計（月次・百万円）", 10)
month_header(wt, 3, P['start'])
RT = Rows(wt, 7)
AKEYS = [("a_open", "営業施設数", M0, True), ("h_rev", "宿泊売上（食事込み）", MM, False), ("h_op", "宿泊部門 営業利益（配当前）", MM, False),
         ("o_pay", "オーナー配当", MM, False), ("r_rev", "外来レストラン売上", MM, False), ("r_eb", "外来レストランEBITDA", MM, False),
         ("y_rev", "運営売上 計", MM, True), ("y_eb", "運営EBITDA（配当後）", MM, True),
         ("s_rev", "分譲売上", MM, False), ("s_cogs", "分譲原価", MM, False), ("s_fee", "販売経費", MM, False), ("s_pl", "分譲損益", MM, True),
         ("d_land", "土地取得", MM, False), ("d_dev", "開発支出（建設・FF&E・開業前）", MM, False),
         ("l_draw", "建設資金借入 実行", MM, False), ("l_rep", "建設資金借入 返済", MM, False), ("l_bal", "建設資金借入 残高", MM, False),
         ("l_int", "支払利息", MM, False), ("s_depcash", "手付金受領", MM, False), ("s_balcash", "残金受領", MM, False)]
for key, lab, fmt, bold in AKEYS:
    RT.add(key, lab, (lambda key=key: (lambda c, p, m: "=" + "+".join(f"'{a['sheet']}'!{c}{a['ROW'][key]}" for a in AUBS)))(), fmt, bold, FL_T if bold else None)
wt.freeze_panes = wt.cell(row=6, column=C0)
def A2(key, c): return f"'②オーベルジュ合計'!{c}{RT.k[key]}"

# =====================================================================
# ① ブラッスリー店舗別（＋ブーランジェリー）
# =====================================================================
wb_ = wb.create_sheet("①ブラッスリー店舗別")
wb_.sheet_view.showGridLines = False
wb_.column_dimensions["A"].width = 30
wb_.column_dimensions["B"].width = 4
band(wb_, 1, "① ブラッスリー ティエリーマルクス　店舗別 月次（百万円）※運営年次は開業月起算の12か月単位", 10)
month_header(wb_, 3, P['start'])
BK = 5
RB = Rows(wb_, 7)
BLK = {}
def block(key, title, fn, fmt=MM):
    RB.sec(title)
    BLK[key] = (RB.r, RB.r + len(BREF) - 1)
    for i, s in enumerate(BREF):
        RB.add(None, s['name'], (lambda i=i, s=s: (lambda c, p, m: fn(c, i, s)))(), fmt)
    RB.gap()
def ro(key, i): return BLK[key][0] + i
block("n", "■ 営業月数", lambda c, i, s: f"=IF({c}${BK}>={s['om']},{c}${BK}-{s['om']}+1,0)", M0)
block("y", "■ 運営年次（0=未開業／1／2／3=3年目以降）", lambda c, i, s: f"=IF({c}{ro('n',i)}=0,0,IF({c}{ro('n',i)}<=12,1,IF({c}{ro('n',i)}<=24,2,3)))", M0)
block("rev", "■ ブラッスリー売上（満年度÷12×立上り×季節）", lambda c, i, s: (f"=IF({c}{ro('y',i)}=0,0,{REVF}/12*INDEX({RAMP},{c}{ro('y',i)})"
                                                                     f"*IF({s['ter']}=\"有\",INDEX({TERR_F},MONTH({c}$3)),INDEX({NOTERR_F},MONTH({c}$3)))*IF({s['loc']}=1,{P['loc_sales']},1))"))
block("pct", "■ 歩合家賃（地方店は×賃料係数）", lambda c, i, s: f"=IF({c}{ro('y',i)}=0,0,MAX(0,{c}{ro('rev',i)}-{P['pct_thr']}/12)*{P['pct_rate']}*IF({s['loc']}=1,{P['loc_rent']},1))")
LABR = f"{RATE['labor'][0]}:{RATE['labor'][2].split('!')[1]}"
block("rnt", "■ 地代家賃（固定・地方店は×賃料単価×面積比）", lambda c, i, s: f"=IF({c}{ro('y',i)}=0,0,{P['rent_m']}*IF({s['loc']}=1,{P['loc_rent']}*{P['loc_seats']}/{P['seats0']},1))")
block("lab", "■ 人件費（運営年次の人件費率・地方店は×人件費係数）", lambda c, i, s: f"=IF({c}{ro('y',i)}=0,0,{c}{ro('rev',i)}*INDEX({LABR},1,{c}{ro('y',i)})*IF({s['loc']}=1,{P['loc_lab']},1))")
block("res", "■ 予備費（地方店：賃料・人件費の六本木並みとの差額）", lambda c, i, s: (f"=IF(OR({c}{ro('y',i)}=0,{s['loc']}<>1,{P['loc_res']}<>1),0,"
      f"{P['rent_m']}*(1-{P['loc_rent']})+MAX(0,{c}{ro('rev',i)}-{P['pct_thr']}/12)*{P['pct_rate']}*(1-{P['loc_rent']})"
      f"+{c}{ro('rev',i)}*INDEX({LABR},1,{c}{ro('y',i)})*(1-{P['loc_lab']}))"))
block("dep", "■ 減価償却費（ブラッスリー）", lambda c, i, s: f"=IF({c}{ro('y',i)}=0,0,{s['dep']}/{P['dep_years']}/12)")
block("cash", "■ 開業時現金支出（ブラッスリー）", lambda c, i, s: f"=IF({c}{ro('n',i)}=1,{s['cash']},0)")
block("inst", "■ 分割弁済（内装120回＋保証金84回）", lambda c, i, s: (f"=IF(AND({c}{ro('n',i)}>=1,{c}{ro('n',i)}<={P['inst_int_n']}),{P['inst_int']}/{P['inst_int_n']},0)"
                                                                 f"+IF(AND({c}{ro('n',i)}>=1,{c}{ro('n',i)}<={P['inst_dep_n']}),{P['inst_dep']}/{P['inst_dep_n']},0)"))
block("instb", "■ 家主の分割払い 月初残高（内装＋保証金）", lambda c, i, s: (f"=IF({c}{ro('n',i)}=0,0,MAX(0,{P['inst_int']}*(1-({c}{ro('n',i)}-1)/{P['inst_int_n']}))"
                                                                 f"+MAX(0,{P['inst_dep']}*(1-({c}{ro('n',i)}-1)/{P['inst_dep_n']})))"))
block("bk_rev", "■ ブーランジェリー売上（併設=1の店のみ）", lambda c, i, s: f"=IF(AND({s['bak']}=1,{c}{ro('y',i)}>0),{P['bk_rev']}*INDEX({RAMP},{c}{ro('y',i)}),0)")
block("bk_dep", "■ ブーランジェリー減価償却", lambda c, i, s: f"=IF(AND({s['bak']}=1,{c}{ro('y',i)}>0),{P['bk_int']}/{P['dep_years']}/12,0)")
block("bk_cash", "■ ブーランジェリー開業投資（内装＋保証金）", lambda c, i, s: f"=IF(AND({s['bak']}=1,{c}{ro('n',i)}=1),{P['bk_int']}+{P['bk_dep']},0)")
block("bk_open", "■ ブーランジェリー オープンコスト（費用）", lambda c, i, s: f"=IF(AND({s['bak']}=1,{c}{ro('n',i)}=1),{P['bk_open']},0)")
block("bk_n", "■ ブーランジェリー営業中フラグ", lambda c, i, s: f"=IF(AND({s['bak']}=1,{c}{ro('y',i)}>0),1,0)", M0)
RB.sec("■ 集計")
AG = {}
def agg(key, label, f, fmt=MM, bold=True):
    AG[key] = RB.add(key, label, f, fmt, bold, FL_T)
def RR(key, c):
    a, b = BLK[key]; return f"{c}{a}:{c}{b}"
agg("open", "ブラッスリー 営業店舗数", lambda c, p, m: f"=COUNTIF({RR('y',c)},\">0\")", M0)
agg("rev", "ブラッスリー売上 計", lambda c, p, m: f"=SUM({RR('rev',c)})")
agg("rev1", "　うち運営1年目店", lambda c, p, m: f"=SUMIF({RR('y',c)},1,{RR('rev',c)})", bold=False)
agg("rev2", "　うち運営2年目店", lambda c, p, m: f"=SUMIF({RR('y',c)},2,{RR('rev',c)})", bold=False)
agg("rev3", "　うち運営3年目以降店", lambda c, p, m: f"=SUMIF({RR('y',c)},3,{RR('rev',c)})", bold=False)
for k, lab in [("pct", "歩合家賃 計"), ("rnt", "地代家賃（固定） 計"), ("lab", "人件費 計"), ("res", "予備費 計（地方店）"), ("dep", "減価償却費 計（ブラッスリー）"), ("cash", "開業時現金支出 計"), ("inst", "分割弁済 計"), ("instb", "家主の分割払い 月初残高 計"),
               ("bk_rev", "ブーランジェリー売上 計"), ("bk_dep", "ブーランジェリー減価償却 計"), ("bk_cash", "ブーランジェリー開業投資 計"),
               ("bk_open", "ブーランジェリー オープンコスト 計"), ("bk_n", "ブーランジェリー 営業店舗数")]:
    agg(k, lab, (lambda k=k: (lambda c, p, m: f"=SUM({RR(k,c)})"))(), M0 if k == "bk_n" else MM)
wb_.freeze_panes = wb_.cell(row=6, column=C0)
def A1(key, c): return f"'①ブラッスリー店舗別'!{c}{AG[key]}"

# =====================================================================
# 月次PL（①／②／③）
# =====================================================================
wp = wb.create_sheet("月次PL")
wp.sheet_view.showGridLines = False
wp.column_dimensions["A"].width = 40
wp.column_dimensions["B"].width = 4
band(wp, 1, "月次損益計算書　①ブラッスリー／②オーベルジュのフィー／③ティエリーマルクス事業 計（百万円）", 10)
month_header(wp, 3, P['start'])
L = Rows(wp, 7)
def pc(k, c): return f"{c}{L.k[k]}"
def var(key):
    return lambda c, p, m: f"={A1('rev1',c)}*{RATE[key][0]}+{A1('rev2',c)}*{RATE[key][1]}+{A1('rev3',c)}*{RATE[key][2]}"
FL1, FL2, FL3, FLW = PatternFill("solid", fgColor="DDEBF7"), PatternFill("solid", fgColor="E2EFDA"), PatternFill("solid", fgColor="FFF2CC"), PatternFill("solid", fgColor="D9D9D9")

L.sec("■ ① ブラッスリー ティエリーマルクス（＋ブーランジェリー）", FL1)
L.add("b_n", "ブラッスリー 営業店舗数", lambda c, p, m: f"={A1('open',c)}", M0)
L.add("bk_n", "ブーランジェリー 営業店舗数", lambda c, p, m: f"={A1('bk_n',c)}", M0)
L.add("b_rev", "ブラッスリー売上", lambda c, p, m: f"={A1('rev',c)}", bold=True)
L.add("b_cogs", "　売上原価", var("cogs"))
L.add("b_lab", "　人件費", lambda c, p, m: f"={A1('lab',c)}")
L.add("b_out", "　業務委託費・消耗品他", var("outs"))
L.add("b_adv", "　広告宣伝費・販売促進費", var("adv"))
L.add("b_oth", "　その他経費", var("oth"))
L.add("b_utl", "　水道光熱費", var("util"))
L.add("b_roy", "　ロイヤリティ", var("roy"))
L.add("b_ins", "　保険・租税公課", var("ins"))
L.add("b_rnt", "　地代家賃（固定）", lambda c, p, m: f"={A1('rnt',c)}")
L.add("b_pct", "　歩合家賃", lambda c, p, m: f"={A1('pct',c)}")
L.add("b_ffe", "　修繕維持費（FFE）", var("ffe"))
L.add("b_res", "　予備費（地方店の賃料・人件費の差額＝売上下落時のバッファー）", lambda c, p, m: f"={A1('res',c)}")
L.add("b_eb", "ブラッスリー 店舗EBITDA", lambda c, p, m: f"={pc('b_rev',c)}-SUM({c}{L.k['b_cogs']}:{c}{L.k['b_res']})", bold=True, fill=FL_T)
L.add("b_ebx", "　参考：予備費を使わない場合の店舗EBITDA", lambda c, p, m: f"={pc('b_eb',c)}+{pc('b_res',c)}")
L.add("bk_rev", "ブーランジェリー売上", lambda c, p, m: f"={A1('bk_rev',c)}", bold=True)
L.add("bk_cost", "　ブーランジェリー営業費用（原価・人件費・家賃・ロイヤリティ・その他）",
      lambda c, p, m: f"={pc('bk_rev',c)}*({P['bk_cogs']}+{P['bk_lab']}+{P['bk_rent']}+{P['bk_roy']}+{P['bk_oth']})")
L.add("bk_open", "　ブーランジェリー オープンコスト", lambda c, p, m: f"={A1('bk_open',c)}")
L.add("bk_eb", "ブーランジェリー EBITDA", lambda c, p, m: f"={pc('bk_rev',c)}-{pc('bk_cost',c)}-{pc('bk_open',c)}", bold=True, fill=FL_T)
L.add("u1_rev", "① 売上高", lambda c, p, m: f"={pc('b_rev',c)}+{pc('bk_rev',c)}", bold=True)
L.add("u1_hq", "① 本部費", lambda c, p, m: f"=INDEX({HQ},VALUE(RIGHT({c}$4,4))-2026)/12")
L.add("u1_eb", "① EBITDA", lambda c, p, m: f"={pc('b_eb',c)}+{pc('bk_eb',c)}-{pc('u1_hq',c)}", bold=True, fill=FL1)
L.add("u1_dep", "① 減価償却費", lambda c, p, m: f"={A1('dep',c)}+{A1('bk_dep',c)}")
L.add("u1_op", "① 営業利益", lambda c, p, m: f"={pc('u1_eb',c)}-{pc('u1_dep',c)}", bold=True, fill=FL1)
L.gap()
L.sec("■ ② オーベルジュ 企画・マネジメントフィー（開発資金・分譲・運営は投資家SPC側。施設の収支は【参考】シート）", FL2)
L.add("u2_n", "（参考）営業中のオーベルジュ施設数", lambda c, p, m: f"={A2('a_open',c)}", M0)
L.add("u2_fee", "② 企画・マネジメントフィー", lambda c, p, m: "=" + "+".join(f"IF(AND({c}$3>={s},{c}$3<={e}),{P['af_fee']}/12,0)" for s, e in AFEE), bold=True)
L.add("u2_cost", "　直接費", lambda c, p, m: f"={pc('u2_fee',c)}*{P['af_cost']}")
L.add("u2_op", "② 営業利益", lambda c, p, m: f"={pc('u2_fee',c)}-{pc('u2_cost',c)}", bold=True, fill=FL2)
L.gap()
L.sec("■ ③ ティエリーマルクス事業 計（①＋②）", FL3)
L.add("u3_n", "ブラッスリー 営業店舗数", lambda c, p, m: f"={pc('b_n',c)}", M0)
L.add("u3_rev", "③ 売上高", lambda c, p, m: f"={pc('u1_rev',c)}+{pc('u2_fee',c)}", bold=True)
L.add("u3_eb", "③ EBITDA", lambda c, p, m: f"={pc('u1_eb',c)}+{pc('u2_op',c)}", bold=True)
L.add("u3_dep", "③ 減価償却費", lambda c, p, m: f"={pc('u1_dep',c)}")
L.add("u3_op", "③ 営業利益", lambda c, p, m: f"={pc('u3_eb',c)}-{pc('u3_dep',c)}", bold=True, fill=FL3)
L.add("u3_int1", "　支払利息（家主の分割払い）", lambda c, p, m: f"={A1('instb',c)}*{P['inst_rate']}/12")
L.add("u3_int2", "　支払利息（追加借入）", lambda c, p, m: f"=IF({c}$3>={P['ln_month']},{P['ln_amt']},0)*{P['ln_rate']}/12")
L.add("u3_ord", "③ 経常利益（税引前）", lambda c, p, m: f"={pc('u3_op',c)}-{pc('u3_int1',c)}-{pc('u3_int2',c)}", bold=True, fill=FL3)
L.add("u3_wb", "（参考）WineBank帰属の経常利益（①×81.3%＋②）",
      lambda c, p, m: f"=({pc('u1_op',c)}-{pc('u3_int1',c)}-{pc('u3_int2',c)})*{P['own']}+{pc('u2_op',c)}")
wp.cell(row=L.r + 1, column=1, value="※ 法人税等は含まない。②のフィーの計上会社（WineBankかBrasserie Thierry Marxか）は要確定。参考行は②をWineBank（100%）で計上した場合。").font = F_NT
wp.freeze_panes = wp.cell(row=6, column=C0)
PLK = L.k

# =====================================================================
# 月次CF（③）
# =====================================================================
wc = wb.create_sheet("月次CF")
wc.sheet_view.showGridLines = False
wc.column_dimensions["A"].width = 42
wc.column_dimensions["B"].width = 4
band(wc, 1, "月次キャッシュフロー　③ティエリーマルクス事業（百万円）", 10)
month_header(wc, 3, P['start'])
Cf = Rows(wc, 7)
def plc(k, c): return f"'月次PL'!{c}{PLK[k]}"
def cc(k, c): return f"{c}{Cf.k[k]}"
Cf.sec("■ ③ ティエリーマルクス事業（①＋②）", FL3)
Cf.add("eb", "EBITDA", lambda c, p, m: f"={plc('u3_eb',c)}")
Cf.add("int", "支払利息（家主の分割払い・追加借入）", lambda c, p, m: f"=-{plc('u3_int1',c)}-{plc('u3_int2',c)}")
Cf.add("ocf", "③ 営業CF", lambda c, p, m: f"=SUM({c}{Cf.k['eb']}:{c}{Cf.k['int']})", bold=True, fill=FL_T)
Cf.add("b_cash", "ブラッスリー 開業時現金支出（初期投資−分割対象）", lambda c, p, m: f"=-{A1('cash',c)}")
Cf.add("b_inst", "ブラッスリー 分割弁済（内装120回・保証金84回）", lambda c, p, m: f"=-{A1('inst',c)}")
Cf.add("bk_inv", "ブーランジェリー 開業投資（内装・保証金）", lambda c, p, m: f"=-{A1('bk_cash',c)}")
Cf.add("icf", "③ 投資CF", lambda c, p, m: f"=SUM({c}{Cf.k['b_cash']}:{c}{Cf.k['bk_inv']})", bold=True, fill=FL_T)
Cf.add("eq", "WineBankからの資金（現金増資1.5億円を充当）", lambda c, p, m: f"=IF(AND(YEAR({c}$3)=YEAR({P['eq_month']}),MONTH({c}$3)=MONTH({P['eq_month']})),{P['eq_amt']},0)")
Cf.add("ln_in", "追加借入 実行", lambda c, p, m: f"=IF(AND(YEAR({c}$3)=YEAR({P['ln_month']}),MONTH({c}$3)=MONTH({P['ln_month']})),{P['ln_amt']},0)")
Cf.add("fcf_", "③ 財務CF", lambda c, p, m: f"=SUM({c}{Cf.k['eq']}:{c}{Cf.k['ln_in']})", bold=True, fill=FL_T)
Cf.add("net3", "③ 現金増減", lambda c, p, m: f"={cc('ocf',c)}+{cc('icf',c)}+{cc('fcf_',c)}", bold=True)
E3 = Cf.r
Cf.add("end3", "③ 月末現金残高", lambda c, p, m: (f"={P['cash0']}+{cc('net3',c)}" if m == 1 else f"={p}{E3}+{cc('net3',c)}"), bold=True, fill=FL3)
Cf.add("instb", "（参考）家主の分割払い 残高（月初）", lambda c, p, m: f"={A1('instb',c)}")
Cf.add("loan", "（参考）追加借入 残高", lambda c, p, m: f"=IF({c}$3>={P['ln_month']},{P['ln_amt']},0)")
wc.cell(row=Cf.r + 1, column=1, value="※ 法人税等・運転資本の増減は含まない。オーベルジュの開発・分譲・建設資金借入は投資家SPC側のため含めない（【参考】シート）。").font = F_NT
wc.freeze_panes = wc.cell(row=6, column=C0)
CFK = Cf.k

# =====================================================================
# 年次集計（TM決算期＝3月／WineBank決算期＝9月）
# =====================================================================
wa = wb.create_sheet("年次集計")
wa.sheet_view.showGridLines = False
wa.column_dimensions["A"].width = 44
for c in "BCDEFG": wa.column_dimensions[c].width = 12
band(wa, 1, "年次集計　上段＝TM決算期（4月〜翌3月）、下段＝WineBank決算期（10月〜翌9月）に組替え　単位：百万円", 7)
for j, t in enumerate(FY + ["5年累計"]):
    x = wa.cell(row=3, column=2 + j, value=t); x.font = F_TH; x.fill = FL_T; x.border = BOX
    x.alignment = Alignment(horizontal="center")
wa.cell(row=3, column=1, value="項　目（TM決算期：FY2027＝2027/4〜2028/3）").font = F_TH
AR = {}
ar = [4]
def ann(key, label, sheet, srow, kind="sum", bold=False, fill=None, fmt=MM):
    r = ar[0]
    wa.cell(row=r, column=1, value=label).font = F_BD if bold else F_BK
    for j in range(5):
        col = CL(2 + j)
        if kind == "sum":
            f = f"=SUMIF('{sheet}'!$C$4:${LASTC}$4,{col}$3,'{sheet}'!$C${srow}:${LASTC}${srow})"
        elif kind == "end":
            f = f"=INDEX('{sheet}'!$C${srow}:${LASTC}${srow},{12*(j+1)})"
        else:
            f = f"=MIN(INDEX('{sheet}'!$C${srow}:${LASTC}${srow},{12*j+1}):INDEX('{sheet}'!$C${srow}:${LASTC}${srow},{12*(j+1)}))"
        x = wa.cell(row=r, column=2 + j, value=f); x.number_format = fmt; x.border = BOX
        x.font = F_BD if bold else F_BK
        if fill: x.fill = fill
    if kind == "sum":
        x = wa.cell(row=r, column=7, value=f"=SUM(B{r}:F{r})"); x.number_format = fmt; x.border = BOX
        x.font = F_BD if bold else F_BK
        if fill: x.fill = fill
    if fill: wa.cell(row=r, column=1).fill = fill
    AR[key] = r; ar[0] += 1
def asec(t, fill):
    sec(wa, ar[0], t, 7, fill); ar[0] += 1
PLs, CFs = "月次PL", "月次CF"
asec("■ ① ブラッスリー ティエリーマルクス", FL1)
ann("1_n", "期末 ブラッスリー店舗数", PLs, PLK['b_n'], "end", fmt=M0)
ann("1_bn", "期末 ブーランジェリー店舗数", PLs, PLK['bk_n'], "end", fmt=M0)
ann("1_rev", "売上高", PLs, PLK['u1_rev'], bold=True)
ann("1_eb", "EBITDA（本部費控除後）", PLs, PLK['u1_eb'])
ann("1_res", "予備費（地方店：売上下落時のバッファー）", PLs, PLK['b_res'])
ann("1_op", "営業利益", PLs, PLK['u1_op'], bold=True, fill=FL1)
asec("■ ② オーベルジュ 企画・マネジメントフィー", FL2)
ann("2_n", "（参考）期末 営業中のオーベルジュ施設数", PLs, PLK['u2_n'], "end", fmt=M0)
ann("2_fee", "企画・マネジメントフィー", PLs, PLK['u2_fee'], bold=True)
ann("2_op", "営業利益", PLs, PLK['u2_op'], bold=True, fill=FL2)
asec("■ ③ ティエリーマルクス事業 計（①＋②）", FL3)
ann("3_rev", "売上高", PLs, PLK['u3_rev'], bold=True)
ann("3_eb", "EBITDA", PLs, PLK['u3_eb'], bold=True)
ann("3_op", "営業利益", PLs, PLK['u3_op'], bold=True, fill=FL3)
ann("3_int", "支払利息（家主の分割払い）", PLs, PLK['u3_int1'])
ann("3_int2", "支払利息（追加借入）", PLs, PLK['u3_int2'])
ann("3_ord", "経常利益（税引前）", PLs, PLK['u3_ord'], bold=True, fill=FL3)
ann("3_wb", "（参考）WineBank帰属の経常利益", PLs, PLK['u3_wb'])
ann("3_ocf", "営業CF", CFs, CFK['ocf'])
ann("3_icf", "投資CF", CFs, CFK['icf'])
ann("3_fcf", "財務CF", CFs, CFK['fcf_'])
ann("3_end", "期末現金残高", CFs, CFK['end3'], "end", bold=True)
ann("3_min", "期中の最低月末現金残高", CFs, CFK['end3'], "min", fill=FL_K)
ann("3_inst", "期末 家主の分割払い残高（翌月初）", CFs, CFK['instb'], "end")
r = ar[0]
wa.cell(row=r, column=1, value="③ 営業利益率").font = F_BK
for j in range(6):
    col = CL(2 + j)
    x = wa.cell(row=r, column=2 + j, value=f"=IF({col}{AR['3_rev']}=0,0,{col}{AR['3_op']}/{col}{AR['3_rev']})"); x.number_format = PC; x.border = BOX
ar[0] += 2
# ── WineBank決算期（10月〜翌9月）
WFY = [2027, 2028, 2029, 2030, 2031]
WR0 = ar[0]
for j, t in enumerate([f"{y % 100}/9期" for y in WFY]):
    x = wa.cell(row=WR0, column=2 + j, value=t); x.font = F_TH; x.fill = FLW; x.border = BOX
    x.alignment = Alignment(horizontal="center")
wa.cell(row=WR0, column=1, value="WineBank決算期に組替え（27/9期は2027/4〜9の6か月）").font = F_TH
wa.cell(row=WR0, column=1).fill = FLW
ar[0] += 1
WK = {}
def annw(key, label, sheet, srow, kind="sum", bold=False, fill=None, fmt=MM):
    r = ar[0]
    wa.cell(row=r, column=1, value=label).font = F_BD if bold else F_BK
    for j, y in enumerate(WFY):
        rng = f"'{sheet}'!$C${srow}:${LASTC}${srow}"
        if kind == "sum":
            f = f"=SUMPRODUCT(('{sheet}'!$C$3:${LASTC}$3>=DATE({y-1},10,1))*('{sheet}'!$C$3:${LASTC}$3<=DATE({y},9,30))*{rng})"
        else:
            f = f"=INDEX({rng},{6 + 12*j})"
        x = wa.cell(row=r, column=2 + j, value=f); x.number_format = fmt; x.border = BOX
        x.font = F_BD if bold else F_BK
        if fill: x.fill = fill
    if fill: wa.cell(row=r, column=1).fill = fill
    WK[key] = r; ar[0] += 1
annw("n", "9月末 ブラッスリー店舗数", PLs, PLK['b_n'], "end", fmt=M0)
annw("1r", "① ブラッスリー 売上高", PLs, PLK['u1_rev'])
annw("1o", "① ブラッスリー 営業利益（本部費控除後）", PLs, PLK['u1_op'])
annw("2r", "② オーベルジュ 企画・マネジメントフィー", PLs, PLK['u2_fee'])
annw("2o", "② オーベルジュ 営業利益", PLs, PLK['u2_op'])
annw("3r", "③ 売上高", PLs, PLK['u3_rev'], bold=True, fill=FL3)
annw("3o", "③ 営業利益", PLs, PLK['u3_op'], bold=True, fill=FL3)
annw("3i", "　支払利息（家主の分割払い・追加借入）", PLs, PLK['u3_int1'])
ri = WK["3i"]
for j in range(5):
    col = CL(2 + j); y = WFY[j]
    wa.cell(row=ri, column=2 + j).value = (f"=SUMPRODUCT(('{PLs}'!$C$3:${LASTC}$3>=DATE({y-1},10,1))*('{PLs}'!$C$3:${LASTC}$3<=DATE({y},9,30))"
                                           f"*('{PLs}'!$C${PLK['u3_int1']}:${LASTC}${PLK['u3_int1']}+'{PLs}'!$C${PLK['u3_int2']}:${LASTC}${PLK['u3_int2']}))")
annw("3c", "③ 経常利益（税引前）", PLs, PLK['u3_ord'], bold=True)
ar[0] += 1
wa.cell(row=ar[0], column=1, value="照合：リカバリープラン（3案比較の③・会社紹介p.43）のブラッスリー（WineBank期）＝売上 2.1／4.3／9.6／16.7／24.3億円、営業利益 0.1／0.2／0.5／1.2／2.0億円。オーベルジュのフィー＝29/9期〜31/9期 各1.0億円（直接費10%控除後0.9億円）。").font = F_NT
wa.freeze_panes = "B4"

# =====================================================================
# サマリー
# =====================================================================
su = wb.create_sheet("サマリー", 0)
su.sheet_view.showGridLines = False
su.column_dimensions["A"].width = 46
for c in "BCDEFG": su.column_dimensions[c].width = 12
band(su, 1, "ティエリーマルクス事業　5か年事業計画サマリー（2027/4〜2032/3）　単位：百万円", 7)
su["A2"] = "① ブラッスリー9店（2027/4 六本木ミッドタウン〜2032/3）＋② オーベルジュ3施設の企画・マネジメントフィー＝③。上段＝TM決算期（4月〜翌3月）、下段＝WineBank決算期。"
su["A2"].font = F_NT
for j, t in enumerate(FY + ["5年累計"]):
    x = su.cell(row=4, column=2 + j, value=t); x.font = F_TH; x.fill = FL_T; x.border = BOX
    x.alignment = Alignment(horizontal="center")
sr = [5]
def srow(label, key, fmt=MM, bold=False, fill=None, total=True, W=False):
    r = sr[0]
    su.cell(row=r, column=1, value=label).font = F_BD if bold else F_BK
    for j in range((6 if total else 5) if not W else 5):
        col = CL(2 + j)
        x = su.cell(row=r, column=2 + j, value=f"='年次集計'!{col}{(WK if W else AR)[key]}")
        x.number_format = fmt; x.border = BOX; x.font = F_BD if bold else F_GR
        if fill: x.fill = fill
    sr[0] += 1
def ssec(t, fill):
    sec(su, sr[0], t, 7, fill); sr[0] += 1
ssec("■ 店舗・施設数（期末）", FL_S)
srow("① ブラッスリー", "1_n", M0, total=False)
srow("（参考）② オーベルジュ 営業中の施設", "2_n", M0, total=False)
ssec("■ 売上高", FL_S)
srow("① ブラッスリー（＋ブーランジェリー）", "1_rev")
srow("② オーベルジュ 企画・マネジメントフィー", "2_fee")
srow("③ ティエリーマルクス事業 計", "3_rev", bold=True, fill=FL3)
ssec("■ 営業利益", FL_S)
srow("① ブラッスリー（本部費控除後）", "1_op")
srow("　うち ① 予備費（地方店のバッファー・費用計上済み）", "1_res")
srow("② オーベルジュ（直接費控除後）", "2_op")
srow("③ ティエリーマルクス事業 計", "3_op", bold=True, fill=FL3)
srow("③ 経常利益（家主の分割払い・追加借入の金利控除後）", "3_ord", bold=True)
ssec("■ 資金", FL_S)
srow("③ 期末現金残高", "3_end", total=False)
srow("③ 期中の最低月末現金残高", "3_min", fill=FL_K, total=False)
srow("期末 家主の分割払い残高", "3_inst", total=False)
sr[0] += 1
r = sr[0]
for j, y in enumerate(WFY):
    x = su.cell(row=r, column=2 + j, value=f"{y % 100}/9期"); x.font = F_TH; x.fill = FLW; x.border = BOX
    x.alignment = Alignment(horizontal="center")
su.cell(row=r, column=1, value="■ WineBank決算期（10月〜翌9月）に組替え").font = F_H2
sr[0] += 1
srow("9月末 ブラッスリー店舗数", "n", M0, W=True)
srow("③ 売上高", "3r", W=True, bold=True, fill=FL3)
srow("③ 営業利益", "3o", W=True, bold=True, fill=FL3)
srow("　うち② オーベルジュのフィー（営業利益）", "2o", W=True)
sr[0] += 1
notes = [
    "■ 前提の出所",
    "　・① ブラッスリー：六本木ミッドタウン 2026/8/3提出P&L（満年度460百万円、55.5坪・123席、昼4,000円・夜15,000円）、立上り90/98/100%、テラス有無別の季節変動。9店の出店時期は11/29版どおり",
    "　・① 初期投資：1店 約2.4億円（内装・設計1.94億円＋保証金0.39億円＋開業準備・契約金）。うち内装1.00億円（120回）と保証金0.389億円（84回）は家主の分割払い",
    "　・② オーベルジュ：開発資金は投資家にお願いし、WineBankグループは企画・マネジメントフィー（1施設1億円・保守的）を開業の1年前のWineBank決算期に計上",
    "　・③ 資金：期首現金（払込資本からDESを除いた額、要確認）＋WineBankの現金増資1.5億円の充当。追加借入1億円（2029/7、ワイン・美術品在庫の分）。最低月末残高 約26百万円（2028/10）",
    "　・① 地方店（2号店以降、12/4改定）：客単価79.75%（料理85%・ワイン70%）、稼働率60%（六本木80%）で同じ席数ならひらまつ並みの2.75億円。面積を約1.1倍（136席・約61坪）にして満年度売上3.04億円。原価率は同じ、人件費率×0.8、固定家賃は坪単価7掛け×面積。内装費・保証金は横ばい（面積増はデベロッパー負担）",
    "■ 11/29版（HD）からの修正点は『修正点・確認事項』シート",
]
for n in notes:
    su.cell(row=sr[0], column=1, value=n).font = F_H2 if n.startswith("■") else F_BK
    sr[0] += 1

# =====================================================================
# 修正点・確認事項（戸髙さんダブルチェック用）
# =====================================================================
wq = wb.create_sheet("修正点・確認事項", 1)
wq.sheet_view.showGridLines = False
wq.column_dimensions["A"].width = 5; wq.column_dimensions["B"].width = 34; wq.column_dimensions["C"].width = 70; wq.column_dimensions["D"].width = 50
band(wq, 1, "11/29版（フレンチイノベーティブHD 5か年計画）からの修正点と、ダブルチェックをお願いしたい点", 4)
def table_(r0, title, head_, rows_):
    sec(wq, r0, title, 4); r0 += 1
    for j, h in enumerate(head_):
        x = wq.cell(row=r0, column=1 + j, value=h); x.font = F_TH; x.fill = FL_T; x.border = BOX
    r0 += 1
    for row_ in rows_:
        for j, v in enumerate(row_):
            x = wq.cell(row=r0, column=1 + j, value=v); x.font = F_BK; x.border = BOX
            x.alignment = Alignment(wrap_text=True, vertical="top")
        wq.row_dimensions[r0].height = 15 * max(2, max(len(str(v)) for v in row_) // 34 + 1)
        r0 += 1
    return r0 + 1
r = table_(3, "■ 修正点（リカバリープラン：WineBank＋ティエリーマルクス＋ワイナートの決定事項を反映）", ["No", "項目", "修正内容", "根拠"], [
    (1, "対象範囲", "アピシウス（④）とHD連結を外し、ティエリーマルクス事業（ブラッスリー＋オーベルジュ）に絞った", "アピシウスは今回の計画・評価に含めない（将来の合流はAppendix）"),
    (2, "オーベルジュの扱い", "開発・分譲・建設資金借入・運営を連結から外し、企画・マネジメントフィー（1施設1億円、直接費10%）のみ計上。施設の収支は【参考・連結外】シートとして残した", "開発資金は投資家にお願いする（11/29決定）。フィーは保守的に1施設1億円"),
    (3, "フィーの計上時期", "開業の1年前のWineBank決算期に月割り：余市（2030/7開業）→29/9期、軽井沢or熱海（2031/7）→30/9期、京都or箱根（2032/3）→31/9期", "11/29 中野指示（1年前倒し）"),
    (4, "資金", "期首現金400（WineBank 2億＋第三者割当2億）とシリーズA 5億円（2028/10）を、期首現金111.4（要確認）＋WineBankの現金増資1.5億円（2027/4充当）に変更。追加借入は1億円（2029/7、12/4にワイン・美術品在庫を戻したため）", "TMは株式交付で取得（81.3%）。現金の増資は1.5億円に絞る"),
    (5, "家主の分割払いの金利", "分割払いの月初残高×3%を支払利息として追加（11/29版は元本の弁済のみ）", "リカバリープランの当期純利益の前提と合わせた"),
    (6, "WineBank決算期への組替え", "年次集計・サマリーに、9月決算（27/9期〜31/9期）の組替えを追加", "WineBank連結に取り込むため（v2.8への依頼事項②）"),
    (7, "持分", "WineBankの持分81.3%（外部株主18.7%は交換義務なし・残る前提）を前提条件に追加。参考行でWineBank帰属の経常利益を表示", "11/29 株主名簿・資本政策"),
    (8, "客単価", "前提の注記に客単価 昼4,000円・夜15,000円を明記（満年度売上460百万円は変更なし）", "3案比較の修正（夜15,000円）"),
    (9, "地方店の前提（12/2追加）", "2号店以降は料理単価85%・ワイン単価70%（客単価79.75%）、席数123→155席で売上は六本木と同額。内装・保証金は横ばい。賃料×0.7・人件費×0.8とし、差額を予備費として計上（売上・原価・販管費総額は変更なし）", "戸髙さんご指摘（地方は客単価が下がる）"),
    (10, "ワイン・美術品在庫／地方店売上の感応度（12/4追加）", "10/29版にあった初期投資のワイン・美術品在庫（1号店50、2号店以降10百万円）を戻した（償却なし、開業時の現金支出）。資金不足に対し追加借入1億円（2029/7）。前提条件に「地方店の満年度売上（六本木比）」を追加（初期値100%）", "戸髙さんご指摘（在庫の計上漏れ、地方店の売上水準）"),
    (11, "地方店の売上をひらまつ水準に（12/4追加）", "2号店以降は客単価79.75%・稼働率60%（六本木80%）で、同じ席数なら売上2.75億円（ひらまつ平均約2.7億円並み）。面積を約1.1倍（136席・約61坪）にして満年度売上3.04億円（六本木の66%）。原価率・人件費率・その他経費率は売上に比例、固定家賃は坪単価7掛け×面積。予備費のバッファーは置かない。5年累計の営業利益は前回計画と同額（553→555百万円）", "VCに対する蓋然性（戸髙さんご指摘：地方で六本木並みの売上を出せる店はどれくらいあるか）"),
])
r = table_(r, "■ ダブルチェックをお願いしたい点（優先順）", ["No", "項目", "内容", "対応案"], [
    (1, "期首現金（2027年4月初）", "払込資本146.4百万円（12/15増資・2月末P3払込後）からDES 35.0百万円を除いた111.4百万円で仮置き。開業前の支出（設計・契約金・人件費等）は未控除", "2027年3月末の見込み残高に差し替え"),
    (2, "WineBankからの資金1.5億円の形態", "増資か貸付か。増資の場合はWineBankの持分が81.3%から上がる（外部株主が応じない場合）", "形態を決めて持分・利息を反映"),
    (3, "追加借入の要否", "ワイン・美術品在庫を戻した12/4版は、追加借入1億円（2029/7）で最低月末現金残高 約26百万円（2028/10）。地方店の売上が六本木の80%だと2032/3に▲37百万円で、さらに約0.5億円が必要。バリュエーションでは保守的に3.4億円を控除", "期首現金・地方店の売上水準を確定させて金額・時期を決める"),
    (4, "フィーの計上会社", "企画・マネジメントフィーをWineBankとBrasserie Thierry Marxのどちらで受けるか（81.3%か100%か）", "契約の当事者を決める"),
    (5, "本部費・経営指導料", "本部費（年15→55百万円）にWineBankへの経営指導料・コンサル料が含まれる場合、WineBank連結では消去が必要", "内訳を確認"),
    (6, "季節変動", "六本木（テラス有）と2号店以降（テラス無）の指数。年額は満年度に正規化", "実績が出たら差し替え"),
    (7, "法人税等・運転資本", "未反映", "WineBank連結側で反映"),
])
wq.freeze_panes = "A3"

order = ["サマリー", "修正点・確認事項", "年次集計", "月次PL", "月次CF", "①ブラッスリー店舗別", "出店計画", "前提条件",
         "②オーベルジュ合計", "②余市", "②軽井沢・熱海", "②京都・箱根"]
wb._sheets.sort(key=lambda s: order.index(s.title))
for s_ in ("②オーベルジュ合計", "②余市", "②軽井沢・熱海", "②京都・箱根"):
    wb[s_].sheet_properties.tabColor = "BFBFBF"
wb.save(OUT)
print("saved", OUT)
