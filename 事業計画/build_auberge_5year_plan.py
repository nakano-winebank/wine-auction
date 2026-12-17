# -*- coding: utf-8 -*-
"""オーベルジュ ティエリーマルクス 単独5か年事業計画（FY2027-FY2031・60か月）

フレンチイノベーティブHD計画（build_hd_5year_plan.py）の②オーベルジュだけを切り出したもの。
施設シートはHD計画と同じ関数（build_auberge）で生成するため、前提・計算ロジックはHD計画の②と同一。
単独事業として、期首資本・増資・オーベルジュ本部費の入力を追加している。
"""
import datetime as dt
from pathlib import Path

# HD計画のヘルパー群と build_auberge 関数を、同じソースから読み込む（二重管理を避ける）
_SRC = (Path(__file__).parent / "build_hd_5year_plan.py").read_text(encoding="utf-8")
_head = _SRC[:_SRC.index("# =====================================================================\n# 前提条件（① ")]
_func = _SRC[_SRC.index("def build_auberge("):_SRC.index("\n\nHAKO_SEAS =")]
exec(_head, globals())
OUT = "/home/user/wine-auction/事業計画/オーベルジュ・ティエリーマルクス_5か年事業計画_FY2027-2031.xlsx"
exec(_func, globals())

# =====================================================================
# 前提条件（単独事業として必要なものだけ）
# =====================================================================
ws = wb.create_sheet("前提条件")
ws.sheet_view.showGridLines = False
ws.column_dimensions["A"].width = 44
ws.column_dimensions["B"].width = 2
ws.column_dimensions["C"].width = 12
ws.column_dimensions["D"].width = 70
band(ws, 1, "前提条件（オーベルジュ事業会社）　単位：百万円", 4)
ws["A2"] = "施設ごとの前提（客室・建築費・分譲・配当・運営・季節）は各施設シートの青字セル。ここは事業会社全体の前提のみ。"
ws["A2"].font = F_NT
I = Inputs(ws, 3, vcol=3, ncol=4)
I.head("■ 計画期間")
I.add("start", "計画開始月（月次表の初月）", dt.date(2027, 4, 1), DT, "FY2027〜FY2031の60か月（FY＝4月〜翌3月）")
I.head("■ 事業会社の資金")
I.add("cash0", "期首資本（2027年4月初）", 200.0, MM, "【仮置き】土地取得と建設資金借入の自己負担分（35%）を賄う水準。最低月末現金が0を割らないか確認すること")
I.add("eq_month", "追加増資 実行月", dt.date(2029, 4, 1), DT, "【仮置き】2・3施設目の着工前")
I.add("eq_amt", "追加増資 金額", 0.0, MM, "初期値0。資金が不足する場合に入力")
I.head("■ オーベルジュ本部費（年額・各施設の一般管理費とは別）")
HQ0 = I.r
for i, (f, v) in enumerate(zip(FY, [0.0, 0.0, 0.0, 0.0, 0.0])):
    I.add(f"hq{i}", f"本部費　{f}", v, MM, "【要入力】開発担当・分譲営業・総支配人統括・経理等。HD計画では①の本部費に含めず0としていた" if i == 0 else "")
HQ = f"'前提条件'!$C${HQ0}:$C${HQ0+4}"
P = I.ref

# =====================================================================
# 出店計画（3施設）
# =====================================================================
wo = wb.create_sheet("出店計画")
wo.sheet_view.showGridLines = False
band(wo, 1, "出店計画（オーベルジュ 3施設）", 6)
wo["A2"] = "開業年月（青字）を変えると全シートが連動。施設ごとの土地取得・着工・販売開始は各施設シートで設定。"
wo["A2"].font = F_NT
for j, h in enumerate(["No", "施設名（仮）", "開業年月", "月番号", "会計年度", "前提シート"]):
    c = wo.cell(row=4, column=1 + j, value=h); c.font = F_TH; c.fill = FL_T; c.border = BOX
    c.alignment = Alignment(horizontal="center")
AUB = [("A1", "函館（上ノ国）", dt.date(2030, 7, 1), "函館・上ノ国"), ("A2", "軽井沢 or 熱海", dt.date(2031, 7, 1), "軽井沢・熱海"),
       ("A3", "京都 or 箱根", dt.date(2032, 3, 1), "京都・箱根")]
AOPEN = {}
for i, (no, name, d, sh) in enumerate(AUB):
    r = 5 + i
    wo.cell(row=r, column=1, value=no); wo.cell(row=r, column=2, value=f"オーベルジュ {name}")
    x = wo.cell(row=r, column=3, value=d); x.font = F_IN; x.fill = FL_Y; x.number_format = DT
    wo.cell(row=r, column=4, value=mnum(f"C{r}", P['start']))
    wo.cell(row=r, column=5, value=f'="FY"&IF(MONTH(C{r})>=4,YEAR(C{r}),YEAR(C{r})-1)')
    wo.cell(row=r, column=6, value=f"『{sh}』シート")
    for cc in range(1, 7):
        wo.cell(row=r, column=cc).border = BOX
        if wo.cell(row=r, column=cc).font != F_IN:
            wo.cell(row=r, column=cc).font = F_BK
    AOPEN[sh] = f"'出店計画'!$D${r}"
wo["A9"] = "※ 京都・箱根は2032年開業を5か年（〜2032年3月）に収めるため2032年3月開業。"
wo["A9"].font = F_RD
for c, w in zip("ABCDEF", [5, 22, 10, 8, 9, 16]):
    wo.column_dimensions[c].width = w

# =====================================================================
# 施設シート（HD計画と同じ関数・同じ初期値）
# =====================================================================
HAKO_SEAS = [0.60, 0.65, 0.80, 0.90, 1.05, 1.10, 1.30, 1.40, 1.25, 1.20, 0.85, 0.90]
FLAT = [1.00] * 12
AUBS = [
    build_auberge("函館・上ノ国", "函館（上ノ国）", AOPEN["函館・上ノ国"], dt.date(2027, 10, 1), dt.date(2028, 7, 1), dt.date(2028, 7, 1),
                  HAKO_SEAS, "【仮置き】道南の日本海側。夏（7〜8月）と収穫・仕込み期（9〜10月）が繁忙、1〜3月が閑散（スキー需要なし）。平均1.00",
                  "【仮置き】取得済み圃場の一部転用＋旧湯ノ岱小学校周辺の組合せ。約2,500坪×4,000円/坪＋転用・測量等。圃場の取得実績は約1,500円/坪（9.69haで44.9百万円）。農振除外・農地転用の可否と期間を要確認",
                  land=10.0, s_unit=800, s_note="【決定】ヴィラ30坪＝2.4億、ホテル客室20坪＝1.6億。損益ゼロの単価は約660万/坪", snow=5.0),
    build_auberge("軽井沢・熱海", "軽井沢 or 熱海", AOPEN["軽井沢・熱海"], dt.date(2028, 10, 1), dt.date(2029, 7, 1), dt.date(2029, 7, 1),
                  FLAT, "【立地確定後に設定】軽井沢は夏に極端に偏り、熱海は通年型。初期値は平準（全月1.00）",
                  "【仮置き】軽井沢を想定。約2,500坪×30万円/坪（南ヶ丘・新軽井沢の別荘地20〜40万、旧軽60万〜）。熱海の場合は要再設定",
                  land=750.0, s_unit=1200, s_note="【仮置き】軽井沢を想定。ホテルコンドの計画で坪1,000万超の事例あり（野村不動産ソリューションズ 2025/8）。ヴィラ30坪＝3.6億"),
    build_auberge("京都・箱根", "京都 or 箱根", AOPEN["京都・箱根"], dt.date(2029, 7, 1), dt.date(2030, 3, 1), dt.date(2030, 3, 1),
                  FLAT, "【立地確定後に設定】京都は春・秋、箱根は通年型。初期値は平準（全月1.00）",
                  "【仮置き】箱根を想定。約2,500坪×20万円/坪（強羅の住宅地公示は約10万/坪、温泉権付き・旅館用地を見込んで倍）。京都市内の場合は1桁上がるため要再設定",
                  land=500.0, s_unit=1500, s_note="【仮置き】箱根を想定。星野リゾート箱根強羅は専有坪1,945〜2,492万。TMは宿泊ブランドの実績がないため割り引いて1,500万。ヴィラ30坪＝4.5億"),
]
def AS(key, c):
    return "+".join(f"'{a['sheet']}'!{c}{a['ROW'][key]}" for a in AUBS)

# =====================================================================
# 月次PL
# =====================================================================
wp = wb.create_sheet("月次PL")
wp.sheet_view.showGridLines = False
wp.column_dimensions["A"].width = 42
wp.column_dimensions["B"].width = 4
band(wp, 1, "オーベルジュ ティエリーマルクス　月次損益計算書（3施設合計・百万円）", 10)
month_header(wp, 3, P['start'])
L = Rows(wp, 7)
def pc(k, c): return f"{c}{L.k[k]}"
L.sec("■ 施設数")
L.add("n", "営業施設数", lambda c, p, m: f"={AS('a_open', c)}", M0, True)
L.gap()
L.sec("■ 施設別 運営売上（宿泊＋外来レストラン）")
for a in AUBS:
    L.add("rev_" + a['sheet'], a['sheet'], (lambda a=a: (lambda c, p, m: f"='{a['sheet']}'!{c}{a['ROW']['y_rev']}"))())
L.gap()
L.sec("■ 運営損益")
L.add("h_rev", "宿泊売上（食事込み）", lambda c, p, m: f"={AS('h_rev', c)}")
L.add("r_rev", "外来レストラン売上", lambda c, p, m: f"={AS('r_rev', c)}")
L.add("rev", "運営売上 計", lambda c, p, m: f"={pc('h_rev',c)}+{pc('r_rev',c)}", bold=True, fill=FL_T)
L.add("h_op", "宿泊部門 営業利益（配当前）", lambda c, p, m: f"={AS('h_op', c)}")
L.add("o_pay", "オーナー配当（営業利益1/3と販売価格1%の高い方）", lambda c, p, m: f"={AS('o_pay', c)}")
L.add("r_eb", "外来レストランEBITDA", lambda c, p, m: f"={AS('r_eb', c)}")
L.add("ops", "運営EBITDA（配当後）", lambda c, p, m: f"={pc('h_op',c)}-{pc('o_pay',c)}+{pc('r_eb',c)}", bold=True, fill=FL_T)
L.add("hq", "オーベルジュ本部費", lambda c, p, m: f"=INDEX({HQ},VALUE(RIGHT({c}$4,4))-2026)/12")
L.add("eb", "EBITDA（経常：分譲除く）", lambda c, p, m: f"={pc('ops',c)}-{pc('hq',c)}", bold=True, fill=FL_T)
L.gap()
L.sec("■ ホテルコンド分譲")
L.add("s_rev", "分譲売上", lambda c, p, m: f"={AS('s_rev', c)}")
L.add("s_cogs", "分譲原価", lambda c, p, m: f"={AS('s_cogs', c)}")
L.add("s_fee", "販売経費", lambda c, p, m: f"={AS('s_fee', c)}")
L.add("s_pl", "分譲損益", lambda c, p, m: f"={pc('s_rev',c)}-{pc('s_cogs',c)}-{pc('s_fee',c)}", bold=True, fill=FL_T)
L.gap()
L.sec("■ 合計")
L.add("rev_all", "売上高（分譲含む）", lambda c, p, m: f"={pc('rev',c)}+{pc('s_rev',c)}", bold=True)
L.add("op", "営業利益（分譲含む）", lambda c, p, m: f"={pc('eb',c)}+{pc('s_pl',c)}", bold=True, fill=FL_Y)
L.add("int", "支払利息（建設資金借入）", lambda c, p, m: f"={AS('l_int', c)}")
L.add("ord", "経常利益（税引前）", lambda c, p, m: f"={pc('op',c)}-{pc('int',c)}", bold=True, fill=FL_Y)
L.add("ordx", "経常利益（分譲除く）", lambda c, p, m: f"={pc('ord',c)}-{pc('s_pl',c)}")
wp.cell(row=L.r + 1, column=1, value="※ 建物は分譲で売却するため減価償却費は計上していない。法人税等は含まない。分譲損益は各施設の引渡月に一括計上。").font = F_NT
wp.freeze_panes = wp.cell(row=6, column=C0)
PLK = L.k

# =====================================================================
# 月次CF
# =====================================================================
wc = wb.create_sheet("月次CF")
wc.sheet_view.showGridLines = False
wc.column_dimensions["A"].width = 42
wc.column_dimensions["B"].width = 4
band(wc, 1, "オーベルジュ ティエリーマルクス　月次キャッシュフロー（百万円）", 10)
month_header(wc, 3, P['start'])
Cf = Rows(wc, 7)
def plc(k, c): return f"'月次PL'!{c}{PLK[k]}"
def cc(k, c): return f"{c}{Cf.k[k]}"
Cf.sec("■ 営業活動")
Cf.add("eb", "EBITDA（経常：分譲除く）", lambda c, p, m: f"={plc('eb',c)}")
Cf.add("dep_in", "分譲 手付金受領", lambda c, p, m: f"={AS('s_depcash', c)}")
Cf.add("bal_in", "分譲 残金受領（引渡）", lambda c, p, m: f"={AS('s_balcash', c)}")
Cf.add("fee", "分譲 販売経費支払", lambda c, p, m: f"=-{plc('s_fee',c)}")
Cf.add("int", "支払利息", lambda c, p, m: f"=-{plc('int',c)}")
Cf.add("ocf", "営業CF 計", lambda c, p, m: f"=SUM({c}{Cf.k['eb']}:{c}{Cf.k['int']})", bold=True, fill=FL_T)
Cf.gap()
Cf.sec("■ 投資活動")
Cf.add("land", "土地取得", lambda c, p, m: f"=-({AS('d_land', c)})")
Cf.add("dev", "開発支出（建設・FF&E・開業前）", lambda c, p, m: f"=-({AS('d_dev', c)})")
Cf.add("icf", "投資CF 計", lambda c, p, m: f"={cc('land',c)}+{cc('dev',c)}", bold=True, fill=FL_T)
Cf.gap()
Cf.sec("■ 財務活動")
Cf.add("eq", "増資", lambda c, p, m: f"=IF(AND(YEAR({c}$3)=YEAR({P['eq_month']}),MONTH({c}$3)=MONTH({P['eq_month']})),{P['eq_amt']},0)")
Cf.add("ln_in", "建設資金借入 実行", lambda c, p, m: f"={AS('l_draw', c)}")
Cf.add("ln_out", "建設資金借入 返済", lambda c, p, m: f"=-({AS('l_rep', c)})")
Cf.add("fcf_", "財務CF 計", lambda c, p, m: f"=SUM({c}{Cf.k['eq']}:{c}{Cf.k['ln_out']})", bold=True, fill=FL_T)
Cf.gap()
Cf.add("net", "現金増減", lambda c, p, m: f"={cc('ocf',c)}+{cc('icf',c)}+{cc('fcf_',c)}", bold=True)
E = Cf.r
Cf.add("end", "月末現金残高", lambda c, p, m: (f"={P['cash0']}+{cc('net',c)}" if m == 1 else f"={p}{E}+{cc('net',c)}"), bold=True, fill=FL_Y)
Cf.add("loan", "（参考）建設資金借入 残高", lambda c, p, m: f"={AS('l_bal', c)}")
wc.cell(row=Cf.r + 1, column=1, value="※ 法人税等・運転資本の増減は含まない。手付金は引渡まで前受金（負債）としてCFのみ計上。").font = F_NT
wc.freeze_panes = wc.cell(row=6, column=C0)
CFK = Cf.k

# =====================================================================
# 年次集計・サマリー
# =====================================================================
wa = wb.create_sheet("年次集計")
wa.sheet_view.showGridLines = False
wa.column_dimensions["A"].width = 42
for c in "BCDEFG": wa.column_dimensions[c].width = 12
band(wa, 1, "年次集計（月次PL・CFのFY合計）　単位：百万円", 7)
for j, t in enumerate(FY + ["5年累計"]):
    x = wa.cell(row=3, column=2 + j, value=t); x.font = F_TH; x.fill = FL_T; x.border = BOX
    x.alignment = Alignment(horizontal="center")
wa.cell(row=3, column=1, value="項　目").font = F_TH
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
def asec(t):
    sec(wa, ar[0], t, 7); ar[0] += 1
asec("■ 損益計算書")
ann("n", "期末 営業施設数", "月次PL", PLK['n'], "end", fmt=M0)
for a in AUBS:
    ann("rev_" + a['sheet'], f"運営売上　{a['sheet']}", "月次PL", PLK["rev_" + a['sheet']])
ann("rev", "運営売上 計", "月次PL", PLK['rev'], bold=True)
ann("h_op", "宿泊部門 営業利益（配当前）", "月次PL", PLK['h_op'])
ann("o_pay", "オーナー配当", "月次PL", PLK['o_pay'])
ann("r_eb", "外来レストランEBITDA", "月次PL", PLK['r_eb'])
ann("hq", "オーベルジュ本部費", "月次PL", PLK['hq'])
ann("eb", "EBITDA（経常：分譲除く）", "月次PL", PLK['eb'], bold=True, fill=FL_T)
ann("s_rev", "分譲売上", "月次PL", PLK['s_rev'])
ann("s_pl", "分譲損益", "月次PL", PLK['s_pl'], bold=True)
ann("op", "営業利益（分譲含む）", "月次PL", PLK['op'], bold=True, fill=FL_Y)
ann("int", "支払利息", "月次PL", PLK['int'])
ann("ord", "経常利益（税引前）", "月次PL", PLK['ord'], bold=True, fill=FL_Y)
ann("ordx", "経常利益（分譲除く）", "月次PL", PLK['ordx'])
asec("■ キャッシュフロー")
ann("ocf", "営業CF", "月次CF", CFK['ocf'], bold=True)
ann("icf", "投資CF", "月次CF", CFK['icf'], bold=True)
ann("fcf", "財務CF", "月次CF", CFK['fcf_'], bold=True)
ann("end", "期末現金残高", "月次CF", CFK['end'], "end", bold=True, fill=FL_Y)
ann("min", "期中の最低月末現金残高", "月次CF", CFK['end'], "min", fill=FL_K)
ann("loan", "期末 建設資金借入残高", "月次CF", CFK['loan'], "end")
wa.freeze_panes = "B4"

su = wb.create_sheet("サマリー", 0)
su.sheet_view.showGridLines = False
su.column_dimensions["A"].width = 46
for c in "BCDEFG": su.column_dimensions[c].width = 12
band(su, 1, "オーベルジュ ティエリーマルクス　5か年事業計画サマリー（FY2027〜FY2031）　単位：百万円", 7)
su["A2"] = "2030年7月 函館（上ノ国）→ 2031年7月 軽井沢 or 熱海 → 2032年3月 京都 or 箱根。各施設20室・延床900坪、ホテルコンド分譲（函館800万・軽井沢1,200万・箱根1,500万／坪）＋業績連動配当。FY＝4月〜翌3月。"
su["A2"].font = F_NT
for j, t in enumerate(FY + ["5年累計"]):
    x = su.cell(row=4, column=2 + j, value=t); x.font = F_TH; x.fill = FL_T; x.border = BOX
    x.alignment = Alignment(horizontal="center")
sr = [5]
def srow(label, key, fmt=MM, bold=False, fill=None, total=True):
    r = sr[0]
    su.cell(row=r, column=1, value=label).font = F_BD if bold else F_BK
    for j in range(6 if total else 5):
        col = CL(2 + j)
        x = su.cell(row=r, column=2 + j, value=f"='年次集計'!{col}{AR[key]}")
        x.number_format = fmt; x.border = BOX; x.font = F_BD if bold else F_GR
        if fill: x.fill = fill
    sr[0] += 1
srow("期末 営業施設数", "n", M0, total=False)
srow("運営売上（宿泊＋外来レストラン）", "rev", bold=True)
srow("オーナー配当", "o_pay")
srow("EBITDA（経常：分譲除く）", "eb", bold=True)
srow("分譲売上", "s_rev")
srow("分譲損益", "s_pl", bold=True)
srow("営業利益（分譲含む）", "op", bold=True, fill=FL_Y)
srow("経常利益（税引前）", "ord", bold=True, fill=FL_Y)
srow("経常利益（分譲除く）", "ordx")
srow("期末現金残高", "end", bold=True, total=False)
srow("期中の最低月末現金残高", "min", fill=FL_K, total=False)
sr[0] += 1
sec(su, sr[0], "■ 施設別 主要数値（満年度・各施設シートより）", 7); sr[0] += 1
for j, t in enumerate(["函館・上ノ国", "軽井沢・熱海", "京都・箱根"]):
    x = su.cell(row=sr[0], column=2 + j, value=t); x.font = F_TH; x.fill = FL_T; x.border = BOX
    x.alignment = Alignment(horizontal="center")
sr[0] += 1
for lab, key, fmt in [("総事業費", "tpc", MM), ("分譲総額", "s_total", MM), ("分譲損益（引渡時）", "fy_pl", MM),
                      ("宿泊売上（食事込み）", "fy_hrev", MM), ("運営EBITDA（配当後・レストラン含む）", "fy_ops", MM),
                      ("損益分岐の稼働率", "fy_be", PC)]:
    su.cell(row=sr[0], column=1, value=lab).font = F_BK
    for j, a in enumerate(AUBS):
        x = su.cell(row=sr[0], column=2 + j, value=f"={a['YR'][key]}"); x.number_format = fmt; x.font = F_GR; x.border = BOX
    sr[0] += 1
sr[0] += 1
for n in ["■ 出所：フレンチイノベーティブHD 5か年事業計画（build_hd_5year_plan.py）の②を切り出し。施設シートは同一の関数・同一の初期値で生成",
          "■ 単独事業として追加した前提：期首資本200（仮置き）、追加増資（初期値0）、オーベルジュ本部費（初期値0・要入力）",
          "■ 要差し替え：軽井沢・箱根の土地代・分譲単価は仮置き（各施設シートの注記に根拠）。宿泊料金・季節変動は函館と同一の仮置き",
          "■ 留意：法人税等は含まない。分譲益（3施設計 約60億円）に係る法人税は概算で約18億円"]:
    su.cell(row=sr[0], column=1, value=n).font = F_BK
    sr[0] += 1

order = ["サマリー", "年次集計", "月次PL", "月次CF", "函館・上ノ国", "軽井沢・熱海", "京都・箱根", "出店計画", "前提条件"]
wb._sheets.sort(key=lambda s: order.index(s.title))
wb.save(OUT)
print("saved", OUT)
