# -*- coding: utf-8 -*-
"""ワイナート事業 5か年事業計画（月次・60か月：2026/10〜2031/9＝WineBank 27/9期〜31/9期）2026/12/2

  承継：2027年3月（128号を当社発行で3/5発売）。季刊（3・6・9・12月発売）。
  ① 出版（雑誌販売＝定期購読＋書店・直販、広告）… FY25実績（CCC）から逆算した数量×単価、発売月に計上
  ② 新規事業（ECを除く：店舗連動イベント・日本ワインコンクール・頒布会・ワイナリーツアー）… 施策別の売上×粗利率（12/4改定）
  ③ 日本ワインEC（コンクールを通じた直接仕入れ、将来は輸出も）… 3〜5年後に従来想定の約2倍
  ④ 読者からWineBank自社販売への送客（Webメディア経由）
数値の出所：ワイナート事業譲受 取締役会報告（2026/11）、ワイナート月次実績FY25（CCC、2026/3/13更新）、3案比較の③（model_v2.py）。
全ての前提は青字セル。使い方: python3 build_winart_5year_plan.py <出力xlsx>
"""
import sys, datetime as dt, os, json
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as CL

OUT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "20261127_新戦略_ワイナート・CLUB・TM"))
import model_v2 as V

JP = "Meiryo"; N = 60; C0 = 3; LASTC = CL(C0 + N - 1)
WFY = [2027, 2028, 2029, 2030, 2031]
F_IN = Font(name=JP, size=10, color="0000FF"); F_BK = Font(name=JP, size=10); F_BD = Font(name=JP, size=10, bold=True)
F_H1 = Font(name=JP, size=13, bold=True, color="FFFFFF"); F_H2 = Font(name=JP, size=10, bold=True)
F_NT = Font(name=JP, size=9, color="7F7F7F"); F_TH = Font(name=JP, size=9, bold=True); F_GR = Font(name=JP, size=10, color="008000")
FL_H = PatternFill("solid", fgColor="1F3864"); FL_S = PatternFill("solid", fgColor="D9E2F3"); FL_T = PatternFill("solid", fgColor="F2F2F2")
FL_Y = PatternFill("solid", fgColor="FFF2CC"); FL_K = PatternFill("solid", fgColor="FFFF00")
FL1, FL2, FL3, FL4 = (PatternFill("solid", fgColor=c) for c in ("DDEBF7", "E2EFDA", "FCE4D6", "EDE7F6"))
thin = Side(style="thin", color="BFBFBF"); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
MM = '#,##0.0;(#,##0.0);-'; M2 = '#,##0.00;(#,##0.00);-'; M0 = '#,##0;(#,##0);-'; PC = '0.0%;(0.0%);-'; DT = 'yyyy/m'

wb = openpyxl.Workbook(); wb.remove(wb.active)
def band(ws, row, text, last=8):
    for c in range(1, last + 1): ws.cell(row=row, column=c).fill = FL_H
    ws.cell(row=row, column=1, value=text).font = F_H1
def sec(ws, row, text, last=8, fill=FL_S):
    for c in range(1, last + 1): ws.cell(row=row, column=c).fill = fill
    ws.cell(row=row, column=1, value=text).font = F_H2

# ═══════════ 前提条件 ═══════════
ws = wb.create_sheet("前提条件"); ws.sheet_view.showGridLines = False
ws.column_dimensions["A"].width = 44; ws.column_dimensions["B"].width = 2
for c in "CDEFGH": ws.column_dimensions[c].width = 11
ws.column_dimensions["I"].width = 70
band(ws, 1, "前提条件（ワイナート）　単位：百万円（別記を除く）", 9)
ws["A2"] = "青字＝入力値。運営年度＝承継月（2027年3月）から12か月ごと（1年目＝2027/3〜2028/2）。WineBank決算期＝10月〜翌9月。"; ws["A2"].font = F_NT
P = {}; r = [3]
def head(t):
    r[0] += 1; sec(ws, r[0], t, 9); r[0] += 1
def add(key, label, v, fmt=MM, note="", formula=False):
    rr = r[0]
    ws.cell(row=rr, column=1, value=label).font = F_BK
    c = ws.cell(row=rr, column=3, value=v); c.number_format = fmt; c.border = BOX
    c.font = F_BK if formula else F_IN
    if not formula: c.fill = FL_Y
    if note: ws.cell(row=rr, column=9, value=note).font = F_NT
    P[key] = f"'前提条件'!$C${rr}"; r[0] += 1
def addrow(key, label, vals, fmt=MM, note="", cols=None):
    rr = r[0]
    ws.cell(row=rr, column=1, value=label).font = F_BK
    for j, v in enumerate(vals):
        c = ws.cell(row=rr, column=3 + j, value=v); c.number_format = fmt; c.border = BOX; c.font = F_IN; c.fill = FL_Y
    if note: ws.cell(row=rr, column=9, value=note).font = F_NT
    P[key] = f"'前提条件'!$C${rr}:${CL(2 + len(vals))}${rr}"; r[0] += 1
def colhead(labels):
    rr = r[0]
    for j, t in enumerate(labels):
        c = ws.cell(row=rr, column=3 + j, value=t); c.font = F_TH; c.fill = FL_T; c.border = BOX; c.alignment = Alignment(horizontal="center", wrap_text=True)
    r[0] += 1
head("■ 期間")
add("start", "月次表の初月", dt.date(2026, 10, 1), DT, "WineBank 27/9期の期首。承継前の5か月はゼロ")
add("acq", "承継月（当社発行の初号＝128号の発売月）", dt.date(2027, 3, 1), DT, "事業譲渡の実行 2027年2月末、128号は2027/3/5発売")
add("price", "事業譲受対価", 1.5, MM, "150万円（仲介手数料は売主負担）。資金繰りのみ（承継月）")
head("■ ① 出版：雑誌（季刊、3・6・9・12月発売）")
add("issue_m", "発売月（3・6・9・12月）", "3,6,9,12", "@", "月次PLの発売フラグに使用（MONTH÷3の余り＝0）")
add("print", "発行部数（1号あたり）", 6000, M0, "定期購読 約1,000＋書店・直販1,000〜2,000＋返本 約3,000（CCC DD資料）")
colhead(["1年目", "2年目", "3年目", "4年目", "5年目"])
addrow("subs", "定期購読者数（人、紙＋デジタル）", [1100, 1100, 1150, 1200, 1250], M0, "3年目以降はWebメディア・店舗連動から年50名増（仮置き）")
add("sub_px", "定期購読 1号あたり実収入（円）", 1300, M0, "【逆算・要確認】FY25の雑誌販売1,025万円を定期購読と書店に配分")
add("shop_n", "書店・直販の実売部数（冊/号）", 1250, M0, "【逆算・要確認】")
add("shop_px", "書店・直販 1冊あたり正味（円）", 900, M0, "【逆算・要確認】取次・書店マージン控除後")
add("shop_1", "書店・直販の計上：発売月", 0.70, PC, "FY25実績：発売月に約7割、翌月以降に残り")
add("shop_2", "書店・直販の計上：翌月", 0.20, PC)
add("shop_3", "書店・直販の計上：翌々月", 0.10, PC)
addrow("ad", "広告売上（1号あたり、百万円）", [5.94, 6.44, 6.44, 6.44, 6.44], M2, "FY25実績2,377万円÷4号＝594万円。2年目は売上3,600万円目標（取締役会報告）。12/4：3年目以降は横ばい（Web連動・タイアップの上振れは見込まない）")
add("cost_r", "制作原価率（出版売上に対する率、発売月に計上）", 0.597, PC, "FY25は67.1%。自社店舗での撮影・社内執筆で削減し、初年度目標の粗利1,370万円（売上3,400万円）に合わせた")
head("■ ② 新規事業（ECを除く。ECは③に一本化）　12/4改定：施策別の売上×粗利率")
colhead(["1年目", "2年目", "3年目", "4年目", "5年目", "粗利率"])
NEWS = [("ev", "店舗連動イベント（有料試飲会・メーカーズディナー・講座）", [6.0, 8.0, 10.0, 11.0, 12.0], 0.40, "アピシウス・Terrace等で開催。粗利率は会場・料理・ワイン・人員の原価控除後"),
        ("cc", "日本ワインコンクール（出品料・協賛金）", [2.0, 4.0, 5.0, 6.0, 6.0], 0.50, "2027年度下期開始。上位ワインの販売は③EC側に計上"),
        ("hp", "頒布会・サブスク（毎月2本＋希少ワインの購入権）", [0.0, 6.0, 10.0, 12.0, 14.0], 0.30, "2028年度開始。ワイン販売の粗利率"),
        ("tr", "ワイナリーツアー（旅行会社と連携、手数料で計上）", [0.0, 1.0, 2.0, 2.5, 3.0], 1.00, "2028年度開始。売上＝手数料（純額）")]
for key, lab, vals, gp, note in NEWS:
    rr = r[0]
    ws.cell(row=rr, column=1, value=lab).font = F_BK
    for j, v in enumerate(vals + [gp]):
        c = ws.cell(row=rr, column=3 + j, value=v); c.font = F_IN; c.fill = FL_Y; c.border = BOX
        c.number_format = PC if j == 5 else MM
    ws.cell(row=rr, column=9, value=note).font = F_NT
    P[key] = f"'前提条件'!$C${rr}:$G${rr}"; P[key + "_gp"] = f"'前提条件'!$H${rr}"; r[0] += 1
ws.cell(row=r[0], column=1, value="季節指数（1〜12月、平均1.00に正規化）").font = F_BK
SEAS_NEW = [0.70, 0.70, 1.00, 1.00, 1.00, 1.30, 1.00, 0.90, 1.10, 1.00, 1.00, 1.30]
r0 = r[0]
for blk in range(2):
    rr = r[0]
    for j in range(6):
        mo = blk * 6 + j
        c = ws.cell(row=rr, column=3 + j, value=SEAS_NEW[mo]); c.font = F_IN; c.fill = FL_Y; c.border = BOX; c.number_format = '0.00'
    ws.cell(row=rr, column=1, value=f"　{blk*6+1}〜{blk*6+6}月").font = F_BK
    r[0] += 1
P["seas_new"] = (r0, r0 + 1)
ws.cell(row=r0, column=9, value="6月（ジューンブライド・お中元）・12月（贈答・年末）を高め、1・2月を低めに（仮置き）。コンクールは9月発売号と連動").font = F_NT
head("■ ③ 日本ワインEC（コンクールを通じた生産者からの直接仕入れ、将来は輸出も）")
colhead(["27/9期", "28/9期", "29/9期", "30/9期", "31/9期"])
addrow("ec", "売上（WineBank決算期の年額、ECはすべて③）", [round(V.WEC_R[y], 1) for y in WFY], MM, "3〜5年後に従来想定（読者送客＋新規事業）の約2倍の売上（11/29 中野指示）")
add("ec_gp", "粗利率", 0.35, PC)
addrow("ec_ox", "EC運営費率（送料・決済・販促・倉庫・運営人件費の配賦、対売上）", [0.35, 0.35, 0.25, 0.25, 0.25], PC, "立上げの28/9期は粗利と同率（営業利益ゼロ）、29/9期以降は営業利益率10%。運営はWineBankのECチームが担い、人件費は配賦でここに含む")
add("ec_px", "平均注文単価（円、KPI表示用）", 12000, M0, "日本ワイン2本前後（仮置き）")
add("ec_btl", "1本あたり単価（円、KPI表示用）", 6000, M0, "販売本数の換算用")
add("ec_lbl", "1銘柄あたりの年間販売本数（本、KPI表示用）", 200, M0, "小規模生産者から確保できる量の目安。必要銘柄数＝販売本数÷この値")
ws.cell(row=r[0], column=1, value="季節指数（1〜12月、平均1.00に正規化）").font = F_BK
SEAS_EC = [0.80, 0.80, 0.90, 0.90, 0.90, 1.00, 1.00, 0.80, 0.90, 1.00, 1.20, 1.80]
r1 = r[0]
for blk in range(2):
    rr = r[0]
    for j in range(6):
        mo = blk * 6 + j
        c = ws.cell(row=rr, column=3 + j, value=SEAS_EC[mo]); c.font = F_IN; c.fill = FL_Y; c.border = BOX; c.number_format = '0.00'
    ws.cell(row=rr, column=1, value=f"　{blk*6+1}〜{blk*6+6}月").font = F_BK
    r[0] += 1
P["seas_ec"] = (r1, r1 + 1)
ws.cell(row=r1, column=9, value="12月（贈答）を高く、夏（8月）を低く（仮置き）").font = F_NT
head("■ ④ 読者からWineBank自社販売への送客（Webメディア経由）")
colhead(["27/9期", "28/9期", "29/9期", "30/9期", "31/9期"])
addrow("syn", "WineBank自社販売の増分（年額）", [V.U.SYN_R[y] if hasattr(V, "U") else 0 for y in WFY], MM,
       "取締役会報告：自社売上への寄与108万（2027年）・365万（2028年）・423万（2029年）（D2Cマーケティング提案）。月4万PV・送客月2,400件")
add("syn_gp", "粗利率", 0.30, PC)
head("■ 費用")
colhead(["1年目", "2年目", "3年目", "4年目", "5年目"])
addrow("lab", "人件費（運営年度の年額）", [15.0, 15.0, 15.0, 15.0, 15.0], MM, "小松編集長 約800万円＋新編集長700万円（仮置き、成果連動型）")
addrow("oth", "その他販管費（年額）", [13.3, 13.5, 13.5, 13.5, 13.5], MM, "取締役会報告（発売・物流の美術出版社 年80万円、倉庫・営業代行は実費を含む）")
add("web", "Webメディア立ち上げ費", 3.7, MM, "概算370万円（D2Cマーケティング提案）。承継月から4か月で均等に計上")
add("web_n", "　計上月数", 4, M0)
PR = P

# ═══════════ 月次PL ═══════════
wp = wb.create_sheet("月次PL"); wp.sheet_view.showGridLines = False
wp.column_dimensions["A"].width = 42; wp.column_dimensions["B"].width = 3
band(wp, 1, "ワイナート 月次損益（2026/10〜2031/9、百万円）　発売月＝3・6・9・12月", 10)
H, FYR, NR, YR, IR = 3, 4, 5, 6, 7
for lab, rr in (("年月", H), ("WineBank決算期", FYR), ("運営月数（承継月＝1）", NR), ("運営年次", YR), ("発売月フラグ", IR)):
    wp.cell(row=rr, column=1, value=lab).font = F_TH if rr == H else F_NT
for m in range(1, N + 1):
    c = C0 + m - 1; a = CL(c)
    d = wp.cell(row=H, column=c, value=f"={PR['start']}" if m == 1 else f"=EDATE({CL(c-1)}{H},1)"); d.number_format = DT; d.font = F_TH; d.fill = FL_T; d.border = BOX
    wp.cell(row=FYR, column=c, value=f'=TEXT(MOD(YEAR({a}{H})+IF(MONTH({a}{H})>=10,1,0),100),"00")&"/9期"').font = F_NT
    wp.cell(row=NR, column=c, value=f"=MAX(0,(YEAR({a}{H})-YEAR({PR['acq']}))*12+MONTH({a}{H})-MONTH({PR['acq']})+1)").font = F_NT
    wp.cell(row=YR, column=c, value=f"=IF({a}{NR}=0,0,MIN(5,INT(({a}{NR}-1)/12)+1))").font = F_NT
    wp.cell(row=IR, column=c, value=f"=IF(AND({a}{NR}>0,MOD(MONTH({a}{H}),3)=0),1,0)").font = F_NT
    for rr in (FYR, NR, YR, IR): wp.cell(row=rr, column=c).alignment = Alignment(horizontal="center")
    wp.column_dimensions[a].width = 8
K = {}; cur = [9]
def row(key, label, f, fmt=MM, bold=False, fill=None):
    rr = cur[0]
    wp.cell(row=rr, column=1, value=label).font = F_BD if bold else F_BK
    for m in range(1, N + 1):
        c = CL(C0 + m - 1); p = CL(C0 + m - 2) if m > 1 else None; pp = CL(C0 + m - 3) if m > 2 else None
        x = wp.cell(row=rr, column=C0 + m - 1, value=f(c, p, pp, m)); x.number_format = fmt; x.font = F_BD if bold else F_BK
        if fill: x.fill = fill
    if fill: wp.cell(row=rr, column=1).fill = fill
    K[key] = rr; cur[0] += 1
def gap(): cur[0] += 1
def secr(t, fill=FL_S): sec(wp, cur[0], t, 2, fill); cur[0] += 1
def byyr(key, c):   # 運営年次で前提の列を引く
    return f"IF({c}${YR}=0,0,INDEX({PR[key]},{c}${YR}))"
def bywfy(key, c):  # WineBank決算期で前提の列を引く
    return f"INDEX({PR[key]},YEAR({c}${H})+IF(MONTH({c}${H})>=10,1,0)-2026)"
def seas(pair, c):
    a, b = pair
    rng = f"'前提条件'!$C${a}:$H${b}"
    return f"INDEX({rng},INT((MONTH({c}${H})-1)/6)+1,MOD(MONTH({c}${H})-1,6)+1)/AVERAGE({rng})"
secr("■ KPI")
row("subs", "定期購読者数（人）", lambda c, p, pp, m: f"={byyr('subs',c)}", M0)
row("print", "発行部数（発売月）", lambda c, p, pp, m: f"={c}${IR}*{PR['print']}", M0)
row("ec_n", "日本ワインEC 注文件数（件）", lambda c, p, pp, m: f"=ROUND({c}{{ec}}*1000000/{PR['ec_px']},0)", M0)
gap()
secr("■ ① 出版（季刊誌）", FL1)
row("s_sub", "雑誌販売：定期購読（発売月）", lambda c, p, pp, m: f"={c}${IR}*{c}{K['subs']}*{PR['sub_px']}/1000000")
def shop(c, p, pp):
    t = f"{c}${IR}*{PR['shop_n']}*{PR['shop_px']}/1000000*{PR['shop_1']}"
    if p: t += f"+{p}${IR}*{PR['shop_n']}*{PR['shop_px']}/1000000*{PR['shop_2']}"
    if pp: t += f"+{pp}${IR}*{PR['shop_n']}*{PR['shop_px']}/1000000*{PR['shop_3']}"
    return "=" + t
row("s_shop", "雑誌販売：書店・直販（発売月70%・翌月20%・翌々月10%）", lambda c, p, pp, m: shop(c, p, pp))
row("s_ad", "広告（発売月）", lambda c, p, pp, m: f"={c}${IR}*{byyr('ad',c)}")
row("r1", "① 出版 売上", lambda c, p, pp, m: f"={c}{K['s_sub']}+{c}{K['s_shop']}+{c}{K['s_ad']}", bold=True)
row("c1", "　制作原価（発売月に、その号の売上×原価率）",
    lambda c, p, pp, m: f"={c}${IR}*({c}{K['subs']}*{PR['sub_px']}/1000000+{PR['shop_n']}*{PR['shop_px']}/1000000+{byyr('ad',c)})*{PR['cost_r']}")
row("g1", "① 出版 売上総利益", lambda c, p, pp, m: f"={c}{K['r1']}-{c}{K['c1']}", bold=True, fill=FL1)
gap()
secr("■ ② 新規事業（店舗連動イベント・コンクール・頒布会・ツアー等）", FL2)
for key, lab, vals, gp, note in NEWS:
    row("n_" + key, "　" + lab.split("（")[0], lambda c, p, pp, m, key=key: f"=IF({c}${YR}=0,0,{byyr(key,c)}/12*{seas(PR['seas_new'],c)})")
row("r2", "② 新規事業 売上（施策別の運営年度の年額÷12×季節）", lambda c, p, pp, m: "=" + "+".join(f"{c}{K['n_' + k]}" for k, *_ in NEWS), bold=True)
row("g2", "② 新規事業 売上総利益（施策別の粗利率）", lambda c, p, pp, m: "=" + "+".join(f"{c}{K['n_' + k]}*{PR[k + '_gp']}" for k, *_ in NEWS), bold=True, fill=FL2)
gap()
secr("■ ③ 日本ワインEC", FL3)
row("ec", "③ 日本ワインEC 売上（決算期の年額÷12×季節）", lambda c, p, pp, m: f"=IF({c}${NR}=0,0,{bywfy('ec',c)}/12*{seas(PR['seas_ec'],c)})", bold=True)
row("g3", "③ 日本ワインEC 売上総利益", lambda c, p, pp, m: f"={c}{K['ec']}*{PR['ec_gp']}", bold=True, fill=FL3)
row("ox3", "　EC運営費（送料・決済・販促・倉庫・運営人件費）", lambda c, p, pp, m: f"={c}{K['ec']}*{bywfy('ec_ox',c)}")
row("ec_b", "　KPI：販売本数（1本6,000円換算）", lambda c, p, pp, m: f"=ROUND({c}{K['ec']}*1000000/{PR['ec_btl']},0)", M0)
row("ec_l", "　KPI：必要な取扱銘柄数（年換算、1銘柄年200本）", lambda c, p, pp, m: f"=ROUND({c}{K['ec_b']}*12/{PR['ec_lbl']},0)", M0)
gap()
secr("■ ④ 読者からWineBank自社販売への送客", FL4)
row("r4", "④ WineBank自社販売の増分（決算期の年額を承継後の月数で按分）",
    lambda c, p, pp, m: f"=IF({c}${NR}=0,0,{bywfy('syn',c)}/SUMPRODUCT(($C${FYR}:${LASTC}${FYR}={c}${FYR})*($C${NR}:${LASTC}${NR}>0)))", bold=True)
row("g4", "④ 売上総利益", lambda c, p, pp, m: f"={c}{K['r4']}*{PR['syn_gp']}", bold=True, fill=FL4)
gap()
# 注文件数の式を差し替え（ec行の確定後）
for m in range(1, N + 1):
    c = CL(C0 + m - 1)
    wp.cell(row=K['ec_n'], column=C0 + m - 1, value=f"=ROUND({c}{K['ec']}*1000000/{PR['ec_px']},0)")
secr("■ 合計")
row("rev", "売上高 計", lambda c, p, pp, m: f"={c}{K['r1']}+{c}{K['r2']}+{c}{K['ec']}+{c}{K['r4']}", bold=True, fill=FL_T)
row("gp", "売上総利益 計", lambda c, p, pp, m: f"={c}{K['g1']}+{c}{K['g2']}+{c}{K['g3']}+{c}{K['g4']}", bold=True)
row("lab", "　人件費", lambda c, p, pp, m: f"=IF({c}${YR}=0,0,{byyr('lab',c)}/12)")
row("oth", "　その他販管費", lambda c, p, pp, m: f"=IF({c}${YR}=0,0,{byyr('oth',c)}/12)")
row("web", "　Webメディア立ち上げ費", lambda c, p, pp, m: f"=IF(AND({c}${NR}>=1,{c}${NR}<={PR['web_n']}),{PR['web']}/{PR['web_n']},0)")
row("ox", "　EC運営費", lambda c, p, pp, m: f"={c}{K['ox3']}")
row("sga", "販管費 計", lambda c, p, pp, m: f"=SUM({c}{K['lab']}:{c}{K['ox']})", bold=True)
row("op", "営業利益", lambda c, p, pp, m: f"={c}{K['gp']}-{c}{K['sga']}", bold=True, fill=FL_K)
gap()
row("cf", "（参考）事業譲受対価の支払（資金繰り）", lambda c, p, pp, m: f"=IF({c}${NR}=1,-{PR['price']},0)")
CU = cur[0]
row("cum", "（参考）累計営業損益＋譲受対価", lambda c, p, pp, m: (f"={c}{K['op']}+{c}{K['cf']}" if m == 1 else f"={p}{CU}+{c}{K['op']}+{c}{K['cf']}"))
wp.cell(row=cur[0] + 1, column=1, value="※ 法人税等・運転資本は含まない。④はWineBankの既存EC等で計上される売上（ワイナート経由の増分）。返本・在庫（約17,000冊、簿価ゼロ）の処分益は見込まない。").font = F_NT
wp.freeze_panes = wp.cell(row=9, column=C0)

# ═══════════ 年次集計 ═══════════
wa = wb.create_sheet("年次集計"); wa.sheet_view.showGridLines = False
wa.column_dimensions["A"].width = 44
for c in "BCDEFG": wa.column_dimensions[c].width = 12
band(wa, 1, "年次集計　上段＝WineBank決算期（10月〜翌9月）、下段＝ワイナート運営年度（承継月3月〜翌2月）　単位：百万円", 7)
AR = {}
def table(r0, title, labels, kind):
    for j, t in enumerate(labels + ["5年計"]):
        x = wa.cell(row=r0, column=2 + j, value=t); x.font = F_TH; x.fill = FL_T; x.border = BOX; x.alignment = Alignment(horizontal="center")
    wa.cell(row=r0, column=1, value=title).font = F_TH
    rr = r0 + 1
    items = [("subs", "期末 定期購読者数（人）", "end", M0), ("r1", "① 出版 売上", "sum", MM), ("s_ad", "　うち広告", "sum", MM),
             ("g1", "① 出版 売上総利益", "sum", MM), ("r2", "② 新規事業 売上", "sum", MM), ("ec", "③ 日本ワインEC 売上", "sum", MM),
             ("ec_n", "　注文件数（件）", "sum", M0), ("ec_b", "　販売本数（本）", "sum", M0), ("r4", "④ WineBank自社販売の増分", "sum", MM),
             ("rev", "売上高 計", "sum", MM), ("gp", "売上総利益 計", "sum", MM), ("lab", "人件費", "sum", MM), ("oth", "その他販管費", "sum", MM),
             ("web", "Webメディア立ち上げ費", "sum", MM), ("ox", "EC運営費", "sum", MM), ("op", "営業利益", "sum", MM)]
    for key, lab, how, fmt in items:
        wa.cell(row=rr, column=1, value=lab).font = F_BD if key in ("rev", "op") else F_BK
        src = f"'月次PL'!$C${K[key]}:${LASTC}${K[key]}"
        for j in range(5):
            if kind == "wb":
                crit = f"'月次PL'!$C${FYR}:${LASTC}${FYR}"; val = labels[j]
                f = (f'=SUMIF({crit},"{val}",{src})' if how == "sum" else f"=INDEX({src},{12*(j+1)})")
            else:
                crit = f"'月次PL'!$C${YR}:${LASTC}${YR}"
                f = (f"=SUMIF({crit},{j+1},{src})" if how == "sum" else f"=INDEX({src},{17 + 12*j if 17 + 12*j <= N else N})")
            x = wa.cell(row=rr, column=2 + j, value=f); x.number_format = fmt; x.border = BOX
            x.font = F_BD if key in ("rev", "op") else F_BK
            if key == "op": x.fill = FL_K
        if how == "sum":
            x = wa.cell(row=rr, column=7, value=f"=SUM(B{rr}:F{rr})"); x.number_format = fmt; x.border = BOX
        AR[(kind, key)] = rr; rr += 1
    return rr
WL = [f"{y % 100}/9期" for y in WFY]
nxt = table(3, "WineBank決算期（27/9期は承継後の2027/3〜9の7か月）", WL, "wb")
# 照合
nxt += 1
sec(wa, nxt, "照合：投資家資料（3案比較の③・会社紹介p.43「ワイナート・新CLUB他」のうちワイナート分）", 7); nxt += 1
for lab, ser, key in (("売上（投資家資料）", "wi_r", "rev"), ("営業利益（投資家資料）", "wi_o", "op")):
    wa.cell(row=nxt, column=1, value=lab).font = F_BK
    for j in range(5):
        x = wa.cell(row=nxt, column=2 + j, value=round(V.SN[ser][j], 1)); x.number_format = MM; x.border = BOX; x.font = F_IN
    nxt += 1
    wa.cell(row=nxt, column=1, value=f"　差（本計画−投資家資料）").font = F_NT
    for j in range(5):
        x = wa.cell(row=nxt, column=2 + j, value=f"={CL(2+j)}{AR[('wb', key)]}-{CL(2+j)}{nxt-1}"); x.number_format = MM; x.border = BOX
    nxt += 1
nxt += 1
nxt = table(nxt, "ワイナート運営年度（1年目＝2027/3〜2028/2。5年目は2031/3〜9の7か月のみ）", ["1年目", "2年目", "3年目", "4年目", "5年目"], "op")
wa.cell(row=nxt + 1, column=1, value="取締役会報告の目標：1年目 売上3,400万円＋新規事業、営業損益▲1,080万円／2年目 ±0（新規事業の粗利＋1,400万円）。").font = F_NT
wa.freeze_panes = "B4"

# ═══════════ 参考：FY25実績（CCC） ═══════════
wr = wb.create_sheet("参考_FY25実績"); wr.sheet_view.showGridLines = False
wr.column_dimensions["A"].width = 30
band(wr, 1, "【参考】ワイナート FY25 月次実績（CCC、2025/4〜2026/3。2・3月は見込み）　単位：百万円", 15)
MO = ["2025/4", "5", "6", "7", "8", "9", "10", "11", "12", "2026/1", "2", "3", "FY25計"]
RS = [("雑誌販売（アート売上）", [0.659, -0.241, 2.016, 0.828, -0.202, 2.708, 0.159, -0.206, 2.169, 0.356, 0.0, 2.000]),
      ("広告等（その他営業収入）", [1.068, 0.0, 6.721, -1.650, 0.0, 4.115, -0.190, 0.413, 7.940, 0.356, 0.0, 5.000]),
      ("売上高", [1.727, -0.241, 8.737, -0.822, -0.202, 6.823, -0.031, 0.207, 10.109, 0.712, 0.0, 7.000]),
      ("売上総利益", [2.227, 0.158, 4.980, -2.616, -0.300, 7.204, -0.926, -0.851, 2.333, 4.711, 0.0, 1.000]),
      ("販管費", [2.490, 2.133, 2.455, 2.795, 2.454, 2.215, 2.818, 2.251, 2.164, 2.408, 2.223, 2.253]),
      ("営業利益", [-0.262, -1.975, 2.525, -5.411, -2.356, -2.595, -1.923, -1.193, 5.612, -6.407, -2.223, -1.253])]
for j, t in enumerate(MO):
    x = wr.cell(row=3, column=2 + j, value=t); x.font = F_TH; x.fill = FL_T; x.border = BOX; x.alignment = Alignment(horizontal="center")
    wr.column_dimensions[CL(2 + j)].width = 9
for i, (lab, vals) in enumerate(RS):
    rr = 4 + i
    wr.cell(row=rr, column=1, value=lab).font = F_BD if lab in ("売上高", "営業利益") else F_BK
    for j, v in enumerate(vals):
        x = wr.cell(row=rr, column=2 + j, value=v); x.number_format = M2; x.border = BOX; x.font = F_IN
    x = wr.cell(row=rr, column=14, value=f"=SUM(B{rr}:M{rr})"); x.number_format = M2; x.border = BOX; x.font = F_BD
wr.cell(row=11, column=1, value="出所：36.ワイナート月次実績_2025（20260313更新）。発売月（6・9・12・3月）に雑誌販売と広告が集中し、翌月に返品調整・広告の戻りが出る。販管費は月220〜280万円でほぼ一定（12月は賞与等で増）。").font = F_NT
wr.cell(row=12, column=1, value="本計画では、広告・定期購読・制作原価を発売月に、書店・直販を発売月70%・翌月20%・翌々月10%に計上している。").font = F_NT

# ═══════════ 計算ロジック ═══════════
wl = wb.create_sheet("計算ロジック", 0); wl.sheet_view.showGridLines = False
wl.column_dimensions["A"].width = 4; wl.column_dimensions["B"].width = 30; wl.column_dimensions["C"].width = 110
band(wl, 1, "ワイナート 5か年事業計画（月次）　計算ロジックと確認事項", 3)
LOGIC = [
    ("■ 構成", None),
    ("期間", "2026年10月〜2031年9月の60か月（WineBank 27/9期〜31/9期）。承継月の2027年3月から計上し、それ以前はゼロ"),
    ("発売月", "季刊（3・6・9・12月）。月次PLの「発売月フラグ」＝承継後かつ月が3の倍数"),
    ("■ ① 出版", None),
    ("定期購読", "定期購読者数×1号あたり実収入1,300円を発売月に計上。購読者数は1〜2年目1,100名、3年目以降は年50名増（仮置き）"),
    ("書店・直販", "実売1,250冊×正味900円＝1号112.5万円を、発売月70%・翌月20%・翌々月10%で計上（FY25実績の形）"),
    ("広告", "1号あたり594万円（FY25実績2,377万円÷4号）を発売月に計上。2年目は644万円（年3,600万円目標）、3年目以降は横ばい（12/4改定）"),
    ("制作原価", "発売月に、その号の売上（定期購読＋書店・直販＋広告）×59.7%。FY25の67.1%から、自社店舗での撮影・社内執筆で削減（取締役会報告の初年度目標 粗利1,370万円）"),
    ("■ ② 新規事業", None),
    ("定義", "ECを除く（12/4改定：日本ワインECは③に一本化し、二重計上を解消）"),
    ("売上・粗利", "施策別の運営年度の年額÷12×季節指数。店舗連動イベント6→12百万円（粗利率40%）、コンクール2→6（50%）、頒布会0→14（30%）、ツアー0→3（手数料、100%）"),
    ("■ ③ 日本ワインEC", None),
    ("売上", "WineBank決算期の年額（28/9期15→29/9期49.5→30/9期78.0→31/9期83.3百万円）÷12×季節指数（12月1.8）。3〜5年後に従来想定の約2倍"),
    ("利益", "粗利率35%−EC運営費率（28/9期35%、29/9期以降25%。運営人件費の配賦を含む）＝営業利益率0%→10%"),
    ("KPI", "販売本数＝売上÷6,000円（31/9期 約13,900本）、必要な取扱銘柄数＝本数÷1銘柄200本（31/9期 約70銘柄）。コンクール上位20〜30本だけでなく、出品・推薦ワインのセット販売・頒布会で広げる"),
    ("■ ④ 読者からの送客", None),
    ("売上", "Webメディア経由のWineBank自社販売の増分（27/9期0.6→2.6→4.0→4.5→5.0百万円）、粗利率30%。WineBankの既存ECで計上される売上"),
    ("■ 費用", None),
    ("人件費", "年1,500万円（小松編集長 約800万円＋新編集長700万円）。EC・イベントの運営はWineBankのEC・店舗チームが担い、EC運営費率・イベントの粗利率に含めている"),
    ("その他販管費", "1年目1,330万円、2年目以降1,350万円（取締役会報告）"),
    ("Webメディア立ち上げ費", "370万円を承継月から4か月で計上（2027年3〜6月）"),
    ("■ 照合", None),
    ("投資家資料との差", "年次集計に、3案比較の③（会社紹介p.43）のワイナート分との差を表示。差は主に季節性（発売月・EC 12月）と、3年目以降の広告・購読者の伸びの置き方による"),
    ("■ 確認していただきたい点", None),
    ("1. 定期購読・書店の単価", "FY25の雑誌販売1,025万円からの逆算（定期購読1,300円/号、書店正味900円/冊×1,250冊）。CCCの購読料・掛率で確認"),
    ("2. 広告の計上月", "FY25は発売月計上で、翌月に戻り（▲165万円等）がある。年間契約の計上方法"),
    ("3. 新編集長の人件費", "条件提示前のため700万円で仮置き（成果連動型）"),
    ("4. 日本ワインECの計上会社", "ワイナート事業（WineBank）内か、WineBankのEC事業か。④とあわせて部門の切り分け"),
    ("5. コンクール・頒布会・ツアーの開始時期", "コンクール2027年度下期、頒布会・ツアー2028年度（取締役会報告）。②に施策別で計上"),
    ("6. 撤退ライン", "承継12か月後（2028年2月）に見直し。未達ならWeb中心へ縮小（取締役会報告）"),
]
rr = 3
for a, b in LOGIC:
    if b is None:
        sec(wl, rr, a, 3)
    else:
        wl.cell(row=rr, column=2, value=a).font = F_BD
        x = wl.cell(row=rr, column=3, value=b); x.font = F_BK; x.alignment = Alignment(wrap_text=True, vertical="top")
        wl.row_dimensions[rr].height = 15 * max(1, len(b) // 60 + 1)
    rr += 1

# ═══════════ サマリー ═══════════
su = wb.create_sheet("サマリー", 0); su.sheet_view.showGridLines = False
su.column_dimensions["A"].width = 44
for c in "BCDEFG": su.column_dimensions[c].width = 12
band(su, 1, "ワイナート事業　5か年事業計画サマリー（WineBank決算期）　単位：百万円", 7)
su["A2"] = "2027年3月承継（128号から当社発行）。① 出版＋② 新規事業＋③ 日本ワインEC＋④ 読者からWineBank自社販売への送客。月次は『月次PL』、ロジックは『計算ロジック』。"; su["A2"].font = F_NT
for j, t in enumerate(WL + ["5年計"]):
    x = su.cell(row=4, column=2 + j, value=t); x.font = F_TH; x.fill = FL_T; x.border = BOX; x.alignment = Alignment(horizontal="center")
for i, (key, lab, fmt, bold) in enumerate([("subs", "期末 定期購読者数（人）", M0, False), ("r1", "① 出版 売上", MM, False), ("r2", "② 新規事業 売上", MM, False),
                                           ("ec", "③ 日本ワインEC 売上", MM, False), ("r4", "④ WineBank自社販売の増分", MM, False),
                                           ("rev", "売上高 計", MM, True), ("gp", "売上総利益 計", MM, False), ("op", "営業利益", MM, True)]):
    rr = 5 + i
    su.cell(row=rr, column=1, value=lab).font = F_BD if bold else F_BK
    for j in range(6 if key != "subs" else 5):
        x = su.cell(row=rr, column=2 + j, value=f"='年次集計'!{CL(2+j)}{AR[('wb', key)]}"); x.number_format = fmt; x.border = BOX
        x.font = F_BD if bold else F_GR
        if key == "op": x.fill = FL_K
su.cell(row=14, column=1, value="27/9期は承継後の7か月（2027/3〜9）。投資家資料（3案比較の③）との差は『年次集計』の照合欄。").font = F_NT

order = ["サマリー", "計算ロジック", "年次集計", "月次PL", "前提条件", "参考_FY25実績"]
wb._sheets.sort(key=lambda s: order.index(s.title))
wb.save(OUT); print("saved", OUT)
