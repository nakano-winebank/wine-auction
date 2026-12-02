# -*- coding: utf-8 -*-
"""資本政策：創業（2020/7 有限会社中村の全株式を中野が譲受）から今回のラウンド（2027/3 株式交付＋現金の増資）までの推移シートを、
中野様が整理した資本政策ファイル（プレバリュー・資本政策の2シート）に追加する。
過去の株数・価格は Drive「株式会社WineBank資本政策20260131（投資家様）.xlsx」から。今回のラウンドは「資本政策」シートの数式を参照。
使い方: python3 build_cap_history.py <入力xlsx（中野様整理版）> <出力xlsx>"""
import sys
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L

SRC, OUT = sys.argv[1], sys.argv[2]
wb = openpyxl.load_workbook(SRC)

F = "Meiryo"
NAVY, SAND, ACC, PLAN = "FF36394B", "FFF3EDE6", "FFEAD5C7", "FFFFF7E6"
f_n = Font(name=F, size=10); f_b = Font(name=F, size=10, bold=True)
f_in = Font(name=F, size=10, color="FF0000FF"); f_h = Font(name=F, size=10, bold=True, color="FFFFFFFF")
f_t = Font(name=F, size=13, bold=True); f_note = Font(name=F, size=9, color="FF555555")
fill = lambda c: PatternFill("solid", fgColor=c)
thin = Side(style="thin", color="FFBFBFBF"); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
N0 = '#,##0;"▲"#,##0;"-"'; N1 = '#,##0.00;"▲"#,##0.00;"-"'; PCT = '0.0%;"▲"0.0%;"-"'; YEN = '#,##0'

# ── 株主（SO＝潜在株。発行済には含めない）
SH = [("中野邦人", "創業者・代表取締役", False),
      ("中野邦人（SO）", "創業者・代表取締役", True),
      ("小田垣栄司", "個人", False),
      ("株式会社PrivateBANK", "事業会社", False),
      ("株式会社イノベーション", "事業会社", False),
      ("株式会社ベクトル", "事業会社（東証プライム）", False),
      ("寺田倉庫株式会社", "事業会社", False),
      ("マネーフォワードベンチャーズ（HIRAC FUND 2号）", "VC", False),
      ("株式会社スペースバンク", "事業会社", False),
      ("株式会社スペースバンク（SO）", "事業会社", True),
      ("個人投資家様", "個人", False),
      ("Clown Jewel box LLC（SO）", "外部協力者", True),
      ("戸高薫（SO）", "外部協力者", True),
      ("執行役員・従業員等（SO）", "役職員", True),
      ("アピシウス株主（株式交付）", "今回（株式交付）", False),
      ("本ラウンドの投資家（現金）", "今回（第三者割当）", False)]
IDX = {n: i for i, (n, _, _) in enumerate(SH)}

# ── 異動（株数）。今回分は「資本政策」シートを参照する数式
EV = [dict(date="2020年7月1日", kind="全株式の譲受", px=50000, cash=0, mv={"中野邦人": 3000},
           note="有限会社中村（1970年10月創業）の全株式3,000株を中野が個人で譲受。資本金300万円"),
      dict(date="2020年7月28日", kind="株式譲渡", px=50000, cash=0, mv={"中野邦人": -200, "小田垣栄司": 200},
           note="中野の200株を小田垣栄司氏に譲渡（1,000万円）"),
      dict(date="2021年12月1日", kind="第三者割当増資", px=50000, cash=1, mv={"株式会社PrivateBANK": 750},
           note="3,750万円を調達。ワインファンド・ワインレンタルスペース（Wine Cave Roppongi）の開業資金"),
      dict(date="2022年2月1日", kind="SO付与・株式移転", px=50000, cash=0,
           mv={"株式会社PrivateBANK": -375, "中野邦人": 375, "中野邦人（SO）": 170, "Clown Jewel box LLC（SO）": 153,
               "戸高薫（SO）": 46, "株式会社スペースバンク（SO）": 46},
           note="SOを前回ラウンドと同条件で発行（潜在株10%以内。行使は上場または直近ラウンドを超えるM&Aの時）。PrivateBANK社との合意で375株を中野に移転"),
      dict(date="2022年10月", kind="第三者割当増資", px=192000, cash=1,
           mv={"中野邦人": -75, "株式会社イノベーション": 313, "株式会社ベクトル": 157, "寺田倉庫株式会社": 52},
           note="新株447株で8,582万円を調達（＋中野から75株を譲渡）。株式会社WineBankに商号変更、ワインファンドの私募運用開始、アプリ・公募運用に向けた資本業務提携"),
      dict(date="2023年9月", kind="第三者割当増資（種類株式）", px=285000, cash=1,
           mv={"マネーフォワードベンチャーズ（HIRAC FUND 2号）": 527, "株式会社イノベーション": -313, "中野邦人": 313},
           note="種類株式527株で約1.5億円を調達。株式会社イノベーションの持分を中野が譲受。ワイン在庫の拡充、アプリ・MarketPlaceのための資本業務提携"),
      dict(date="2025年9月", kind="SO付与", px=285000, cash=0,
           mv={"Clown Jewel box LLC（SO）": 134, "戸高薫（SO）": 154, "執行役員・従業員等（SO）": 6},
           note="SOを前回ラウンドと同条件で発行（潜在株15%以内）"),
      dict(date="2026年1月", kind="第三者割当増資", px=450000, cash=1,
           mv={"株式会社スペースバンク": 45, "マネーフォワードベンチャーズ（HIRAC FUND 2号）": 222, "個人投資家様": 90},
           note="357株で1億6,065万円を調達。ワイン預かり残高 約26億円（前回の2.5倍強）、MarketPlace・SBI証券アライアンス・ワインSTへの投資"),
      dict(date="2027年3月（予定）", kind="株式交付（TM取得）", px="=資本政策!$B$11", cash=0, plan=True,
           mv={"アピシウス株主（株式交付）": "=資本政策!$E$26"},
           note="ティエリーマルクス運営会社のアピシウス株主の持分81.3%（取得対価2.05億円）をWineBank株式で取得。現金の支出なし。中野を除く取締役会で承認し、交付比率は第三者が算定"),
      dict(date="2027年3月（予定）", kind="第三者割当増資（今回）", px="=資本政策!$B$11", cash=1, plan=True,
           mv={"本ラウンドの投資家（現金）": "=ROUND(資本政策!$B$7*100000000/資本政策!$B$11,0)"},
           note="現金の増資（資本政策シートの青字、基本1.5億円）。ティエリーマルクスの出店資金とCLUB・ワイナートの立上げに充てる")]

NAME = "資本政策（創業から）"
if NAME in wb.sheetnames:
    del wb[NAME]
ws = wb.create_sheet(NAME, 0)
ws.sheet_view.showGridLines = False
ws["A1"] = "資本政策（創業から今回のラウンドまで）　株式会社WineBank"; ws["A1"].font = f_t
ws["A2"] = ("2020年7月に有限会社中村の全株式を中野が譲受（現 株式会社WineBank）。2026年1月までは実績（資本政策20260131）、2027年3月は予定（「資本政策」シートと連動）。"
            "SO（ストックオプション）は潜在株として「潜在込み」にのみ含める。評価額は潜在株込みの株数×1株価格。")
ws["A2"].font = f_note; ws["A2"].alignment = Alignment(wrap_text=True, vertical="top")
ws.merge_cells("A2:N2"); ws.row_dimensions[2].height = 30

C0 = 3; W = 5
R_DATE, R_KIND, R_SUB = 4, 5, 6
R0 = 7; RN = R0 + len(SH) - 1          # 株主行 7〜22
R_ISS, R_SO, R_TOT = RN + 1, RN + 2, RN + 3   # 23 発行済合計, 24 潜在株, 25 潜在込み合計
R_PX, R_NEW, R_SOG, R_CASH, R_XCH, R_PRE, R_POST, R_NOTE = R_TOT + 2, R_TOT + 3, R_TOT + 4, R_TOT + 5, R_TOT + 6, R_TOT + 7, R_TOT + 8, R_TOT + 9

for c, v in ((1, "株主"), (2, "属性")):
    for r in (R_DATE, R_KIND, R_SUB):
        cell = ws.cell(r, c); cell.fill = fill(NAVY); cell.font = f_h
    ws.cell(R_DATE, c, v).alignment = Alignment(horizontal="center", vertical="center")
    ws.merge_cells(start_row=R_DATE, start_column=c, end_row=R_SUB, end_column=c)

for e, ev in enumerate(EV):
    c = C0 + e * W; plan = ev.get("plan", False)
    hdr_fill = "FF8A6A4E" if plan else NAVY
    ws.cell(R_DATE, c, ev["date"]); ws.cell(R_KIND, c, ev["kind"])
    for r in (R_DATE, R_KIND):
        ws.merge_cells(start_row=r, start_column=c, end_row=r, end_column=c + W - 1)
        cell = ws.cell(r, c); cell.font = f_h; cell.fill = fill(hdr_fill)
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        for k in range(1, W): ws.cell(r, c + k).fill = fill(hdr_fill)
    for k, s in enumerate(("異動", "発行済", "比率", "潜在込み", "比率")):
        cell = ws.cell(R_SUB, c + k, s); cell.font = f_h; cell.fill = fill(hdr_fill)
        cell.alignment = Alignment(horizontal="center", vertical="center")
    cm, ci, cip, cp, cpp = (L(c + k) for k in range(5))
    pi = L(c - W + 1) if e else None; pp = L(c - W + 3) if e else None
    for i, (nm, attr, so) in enumerate(SH):
        r = R0 + i
        mv = ev["mv"].get(nm, None)
        cell = ws.cell(r, c, mv if mv is not None else None)
        cell.font = f_in if (mv is not None and not str(mv).startswith("=")) else f_n; cell.number_format = N0
        m = f"N({cm}{r})"
        iss = "0" if so else (f"{pi}{r}+{m}" if e else m)
        pot = f"{pp}{r}+{m}" if e else m
        ws.cell(r, c + 1, f"={iss}").number_format = N0
        ws.cell(r, c + 2, f"=IF({ci}${R_ISS}=0,0,{ci}{r}/{ci}${R_ISS})").number_format = PCT
        ws.cell(r, c + 3, f"={pot}").number_format = N0
        ws.cell(r, c + 4, f"=IF({cp}${R_TOT}=0,0,{cp}{r}/{cp}${R_TOT})").number_format = PCT
        for k in range(1, 5): ws.cell(r, c + k).font = f_n
        if plan:
            for k in range(5): ws.cell(r, c + k).fill = fill(PLAN)
    so_rows = [R0 + i for i, (_, _, so) in enumerate(SH) if so]
    ns_rows = [R0 + i for i, (_, _, so) in enumerate(SH) if not so]
    # 合計行
    ws.cell(R_ISS, c + 1, f"=SUM({ci}{R0}:{ci}{RN})"); ws.cell(R_ISS, c + 2, f"=SUM({cip}{R0}:{cip}{RN})")
    ws.cell(R_SO, c + 3, "=" + "+".join(f"{cp}{r}" for r in so_rows))
    ws.cell(R_TOT, c + 1, f"={ci}{R_ISS}"); ws.cell(R_TOT, c + 3, f"=SUM({cp}{R0}:{cp}{RN})"); ws.cell(R_TOT, c + 4, f"=SUM({cpp}{R0}:{cpp}{RN})")
    ws.cell(R_TOT, c, "=SUM(" + ",".join(f"{cm}{r}" for r in ns_rows) + ")+SUM(" + ",".join(f"{cm}{r}" for r in so_rows) + ")")
    for r in (R_ISS, R_SO, R_TOT):
        for k in range(5):
            cell = ws.cell(r, c + k); cell.font = f_b; cell.fill = fill(SAND)
            cell.number_format = PCT if k in (2, 4) else N0
    # 価格・調達・評価
    px = ev["px"]
    cell = ws.cell(R_PX, c, px); cell.font = f_in if isinstance(px, int) else f_b; cell.number_format = YEN
    ws.cell(R_NEW, c, "=" + "+".join(f"N({cm}{r})" for r in ns_rows)).number_format = N0
    if e == 0: ws.cell(R_NEW, c, "（既存株式）")
    ws.cell(R_SOG, c, "=" + "+".join(f"N({cm}{r})" for r in so_rows)).number_format = N0
    ws.cell(R_CASH, c, f"={cm}{R_NEW}*{cm}{R_PX}/10000*{ev['cash']}").number_format = N0
    ws.cell(R_XCH, c, f"={cm}{R_NEW}*{cm}{R_PX}/10000*{1 - ev['cash']}*{1 if plan else 0}").number_format = N0
    issue = ev["cash"] == 1 or plan
    if issue and e:
        ws.cell(R_PRE, c, f"={pp}{R_TOT}*{cm}{R_PX}/100000000").number_format = N1
        ws.cell(R_POST, c, f"={cp}{R_TOT}*{cm}{R_PX}/100000000").number_format = N1
    for r in (R_NEW, R_SOG, R_CASH, R_XCH, R_PRE, R_POST):
        ws.cell(r, c).font = f_n
    for r in (R_PX, R_NEW, R_SOG, R_CASH, R_XCH, R_PRE, R_POST):
        ws.merge_cells(start_row=r, start_column=c, end_row=r, end_column=c + W - 1)
        ws.cell(r, c).alignment = Alignment(horizontal="center")
    ws.cell(R_POST, c).font = f_b
    if issue and e: ws.cell(R_POST, c).fill = fill(ACC)
    ws.cell(R_NOTE, c, ev["note"]).font = f_note
    ws.merge_cells(start_row=R_NOTE, start_column=c, end_row=R_NOTE, end_column=c + W - 1)
    ws.cell(R_NOTE, c).alignment = Alignment(wrap_text=True, vertical="top")
    for r in range(R_DATE, R_NOTE + 1):
        for k in range(W): ws.cell(r, c + k).border = BOX
    for k, wdt in enumerate((7, 7, 6.5, 8, 6.5)):
        ws.column_dimensions[L(c + k)].width = wdt

for i, (nm, attr, so) in enumerate(SH):
    r = R0 + i
    ws.cell(r, 1, nm).font = f_n; ws.cell(r, 2, attr).font = f_note
    ws.cell(r, 1).alignment = Alignment(wrap_text=True, vertical="center")
for r, lab in ((R_ISS, "発行済株式 合計"), (R_SO, "うち潜在株（SO）"), (R_TOT, "潜在株込み 合計"),
               (R_PX, "1株価格（円）※SOは行使価格"), (R_NEW, "新株の発行数（株）"), (R_SOG, "SOの付与数（株）"),
               (R_CASH, "現金の調達額（万円）"), (R_XCH, "株式交付の対価（万円）"),
               (R_PRE, "プレバリュー（億円、潜在込み）"), (R_POST, "ポストバリュー（億円、潜在込み）"), (R_NOTE, "備考")):
    ws.cell(r, 1, lab).font = f_b
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=2)
    for c in (1, 2):
        ws.cell(r, c).fill = fill(SAND); ws.cell(r, c).border = BOX
for r in range(R0, RN + 1):
    for c in (1, 2): ws.cell(r, c).border = BOX
ws.row_dimensions[R_NOTE].height = 150
ws.row_dimensions[R_KIND].height = 30
ws.column_dimensions["A"].width = 30; ws.column_dimensions["B"].width = 14
lastc = C0 + len(EV) * W - 1
# 検算
rc = R_NOTE + 2
ws.cell(rc, 1, "検算：2026年1月後の潜在込み株数（資本政策シートの現状と一致）").font = f_note
ws.cell(rc, 3, f"={L(C0 + 7 * W + 3)}{R_TOT}-資本政策!$C$28").number_format = N0
ws.cell(rc + 1, 1, "検算：今回のラウンド後の潜在込み株数（資本政策シートの合計と一致）").font = f_note
ws.cell(rc + 1, 3, f"={L(C0 + 9 * W + 3)}{R_TOT}-資本政策!$F$28").number_format = N0
ws.cell(rc + 3, 1, "青字：実績の入力値。茶色の見出し：今回のラウンド（予定）。「資本政策」シートの現金の増資額（青字）を変えると連動する。"
                   "2022年10月の中野からの75株と、2023年9月のイノベーション社からの313株は、株主間の譲渡（新株ではない）。").font = f_note
ws.freeze_panes = ws.cell(R0, C0)
ws.sheet_properties.tabColor = "8A6A4E"

# ── 既存の資本政策シート：①（組織再編）を削除済みのため、表題と説明を合わせる
wc = wb["資本政策"]
wc["A1"] = "資本政策（案）　リカバリープラン：株式交付（ティエリーマルクス取得）＋現金の増資"
wc["A2"] = ("現状は2026年1月ラウンド後（資本政策20260131、創業からの推移は「資本政策（創業から）」シート）。1株価格はプレバリュー÷潜在株式込み株数。"
            "ティエリーマルクス運営会社の株式（81.3%）は、アピシウス株主に同じ株価でWineBank株式を交付して取得する（株式交付）。"
            "現金の増資は出店資金とCLUB・ワイナートの立上げに充てる。")
wb.active = 0
wb.save(OUT); print("saved", OUT, "rows", R0, RN, R_TOT, R_POST, "lastcol", L(lastc))
