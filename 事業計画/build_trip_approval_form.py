# -*- coding: utf-8 -*-
"""株式会社Brasserie Thierry Marx 出張・視察 稟議書フォーマット（2タブ）

  ① 一般（日帰りの出張・競合店視察）
  ② 宿泊を伴う出張・視察（出張日程・宿泊数・出張予定金額・目的・結果報告欄は必須）
"""
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "出張・視察稟議書フォーマット_BrasserieThierryMarx.xlsx")
JP = "Meiryo"
COPPER, BEIGE, LIGHT, INPUT = "C68A65", "E3C5B2", "F7EEE8", "FFFDE7"
F_T = Font(name=JP, size=14, bold=True)
F_H = Font(name=JP, size=10, bold=True, color="FFFFFF")
F_L = Font(name=JP, size=9, bold=True)
F_N = Font(name=JP, size=9)
F_S = Font(name=JP, size=8, color="666666")
F_R = Font(name=JP, size=9, bold=True, color="C00000")
thin = Side(style="thin", color="999999")
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
FILL_H = PatternFill("solid", fgColor=COPPER)
FILL_L = PatternFill("solid", fgColor=LIGHT)
FILL_I = PatternFill("solid", fgColor=INPUT)
FILL_K = PatternFill("solid", fgColor=BEIGE)
YEN = '#,##0"円";[Red]-#,##0"円"'
COLS = "ABCDEFGH"   # A:項目 B-H:入力（7列）
WIDTH = [16, 11, 11, 11, 11, 11, 11, 11]

wb = Workbook()


def setup(ws, title, sub):
    for c, w in zip(COLS, WIDTH):
        ws.column_dimensions[c].width = w
    ws.sheet_view.showGridLines = False
    ws.page_setup.paperSize = ws.PAPERSIZE_A4
    ws.page_setup.orientation = "portrait"
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_options.horizontalCentered = True
    ws.page_margins.left = ws.page_margins.right = 0.5
    ws.merge_cells("A1:H1"); ws["A1"] = title; ws["A1"].font = F_T
    ws.merge_cells("A2:H2"); ws["A2"] = sub; ws["A2"].font = F_S
    ws["A2"].alignment = Alignment(wrap_text=True, vertical="top")
    ws.row_dimensions[1].height = 26; ws.row_dimensions[2].height = 26


def box(ws, r, c1, c2, h=None):
    for c in range(c1, c2 + 1):
        ws.cell(r, c).border = BOX
    if h: ws.row_dimensions[r].height = h


def section(ws, r, text):
    ws.merge_cells(f"A{r}:H{r}")
    c = ws.cell(r, 1, text); c.font = F_H; c.fill = FILL_H
    c.alignment = Alignment(vertical="center", indent=1)
    ws.row_dimensions[r].height = 20
    return r + 1


def field(ws, r, label, required=False, h=20, note=None, fmt=None, span=(2, 8), value=None):
    a = ws.cell(r, 1, ("※ " if required else "") + label)
    a.font = F_R if required else F_L; a.fill = FILL_L
    a.alignment = Alignment(vertical="center", wrap_text=True)
    c1, c2 = span
    ws.merge_cells(start_row=r, start_column=c1, end_row=r, end_column=c2)
    v = ws.cell(r, c1, value if value is not None else (note or ""))
    v.font = F_S if (note and value is None) else F_N
    v.fill = FILL_I
    v.alignment = Alignment(vertical="top", wrap_text=True)
    if fmt: v.number_format = fmt
    box(ws, r, 1, 8, h)
    return r + 1


def approval(ws, r):
    r = section(ws, r, "■ 承認（申請時）")
    heads = [("申請者", 2, 3), ("運営責任者（稲葉）", 4, 5), ("代表取締役（中野）", 6, 8)]
    ws.cell(r, 1, "承認欄").font = F_L; ws.cell(r, 1).fill = FILL_L
    for t, a, b in heads:
        ws.merge_cells(start_row=r, start_column=a, end_row=r, end_column=b)
        x = ws.cell(r, a, t); x.font = F_L; x.fill = FILL_K; x.alignment = Alignment(horizontal="center")
    box(ws, r, 1, 8, 18); r += 1
    ws.cell(r, 1, "日付・確認").font = F_L; ws.cell(r, 1).fill = FILL_L
    for t, a, b in heads:
        ws.merge_cells(start_row=r, start_column=a, end_row=r, end_column=b)
        ws.cell(r, a).fill = FILL_I
    box(ws, r, 1, 8, 40); r += 1
    ws.merge_cells(f"A{r}:H{r}")
    ws.cell(r, 1, "結果：□ 承認　□ 条件付き承認（条件：　　　　　　　　　　　　　　　　）　□ 差し戻し").font = F_N
    box(ws, r, 1, 8, 20)
    return r + 2


def confirm(ws, r):
    ws.cell(r, 1, "結果報告の確認").font = F_L; ws.cell(r, 1).fill = FILL_L
    for t, a, b in [("運営責任者（稲葉）：　　月　　日", 2, 4), ("代表取締役（中野）：　　月　　日", 5, 8)]:
        ws.merge_cells(start_row=r, start_column=a, end_row=r, end_column=b)
        x = ws.cell(r, a, t); x.font = F_N; x.fill = FILL_I
    box(ws, r, 1, 8, 24)
    return r + 1


def cost_table(ws, r, rows, title="■ 費用見積・精算（税込）"):
    r = section(ws, r, title)
    heads = [("費目", 1, 1), ("内容・単価×数量", 2, 4), ("予定額", 5, 5), ("実績額", 6, 6), ("差額", 7, 7), ("領収書", 8, 8)]
    for t, a, b in heads:
        if a != b: ws.merge_cells(start_row=r, start_column=a, end_row=r, end_column=b)
        x = ws.cell(r, a, t); x.font = F_L; x.fill = FILL_K; x.alignment = Alignment(horizontal="center")
    box(ws, r, 1, 8, 18); r += 1
    top = r
    for lab, hint in rows:
        ws.cell(r, 1, lab).font = F_N; ws.cell(r, 1).fill = FILL_L
        ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=4)
        x = ws.cell(r, 2, hint); x.font = F_S; x.fill = FILL_I
        for c in (5, 6):
            y = ws.cell(r, c); y.fill = FILL_I; y.number_format = YEN; y.font = F_N
        ws.cell(r, 7, f'=IF(AND(E{r}="",F{r}=""),"",F{r}-E{r})').number_format = YEN
        ws.cell(r, 8).fill = FILL_I; ws.cell(r, 8).alignment = Alignment(horizontal="center")
        box(ws, r, 1, 8, 20); r += 1
    bot = r - 1
    ws.cell(r, 1, "合計").font = F_L; ws.cell(r, 1).fill = FILL_K
    ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=4)
    for c, col in ((5, "E"), (6, "F")):
        x = ws.cell(r, c, f"=SUM({col}{top}:{col}{bot})"); x.number_format = YEN; x.font = F_L; x.fill = FILL_K
    x = ws.cell(r, 7, f"=F{r}-E{r}"); x.number_format = YEN; x.font = F_L; x.fill = FILL_K
    box(ws, r, 1, 8, 20)
    return r, r + 2


def header_block(ws, r):
    r = section(ws, r, "■ 申請")
    r = field(ws, r, "申請日", True, fmt="yyyy/m/d", span=(2, 4))
    r -= 1
    ws.cell(r, 5, "※ 申請者").font = F_R; ws.cell(r, 5).fill = FILL_L
    ws.merge_cells(start_row=r, start_column=6, end_row=r, end_column=8); ws.cell(r, 6).fill = FILL_I
    ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=4)
    box(ws, r, 1, 8, 20)
    return r + 1


# ═════════════ ① 一般（日帰り・競合店視察） ═════════════
ws = wb.active; ws.title = "①一般（日帰り・競合視察）"
setup(ws, "出張・視察 稟議書（一般：日帰り・競合店視察）",
      "株式会社Brasserie Thierry Marx　｜　日帰りの出張・競合店の視察（食事を伴う視察を含む）で使用。黄色の欄に記入し、実施前に提出。※は必須。")
r = 4
r = header_block(ws, r)
r = section(ws, r, "■ 出張・視察の内容")
r = field(ws, r, "区分", True, note="□ 競合店視察　□ 仕入先・生産者訪問　□ 研修・セミナー　□ その他（　　　　）")
r = field(ws, r, "実施日・時間", True, note="例：2027年1月10日（日）18:00〜21:00")
r = field(ws, r, "訪問先・店名", True, h=34, note="店名・所在地・URL（競合店はブノワ等の店名と業態）")
r = field(ws, r, "参加者・人数", True, note="例：上村・稲葉　計2名")
r = field(ws, r, "目的", True, h=48, note="何を確認するために行くか（例：ディナーのプリフィクス構成と価格、皿の量、サービスの流れ）")
r = field(ws, r, "交通手段", False, note="電車・タクシー等")
tot_row, r = cost_table(ws, r, [
    ("交通費", "例：電車 往復 ○○円×2名"),
    ("視察の飲食代", "例：コース ○○円×2名＋飲み物"),
    ("その他", "資料代・お土産等"),
])
r = approval(ws, r)
from openpyxl.worksheet.pagebreak import Break
ws.row_breaks.append(Break(id=r - 1))
r = section(ws, r, "■ 結果報告（実施後1週間以内に記入して提出）")
r = field(ws, r, "実施日・参加者（実績）", True)
r = field(ws, r, "確認できたこと", True, h=70, note="料理の構成・価格・皿の量・サービス・客層・混み具合など、事実を中心に")
r = field(ws, r, "当店に取り入れること", True, h=56, note="メニュー・価格・サービス・仕入先への反映（具体的に）")
r = field(ws, r, "次のアクション", False, h=34, note="担当・期限")
r = field(ws, r, "添付", False, note="□ 領収書　□ メニュー・写真　□ その他（　　　　）")
r = confirm(ws, r)

# ═════════════ ② 宿泊を伴う出張・視察 ═════════════
ws2 = wb.create_sheet("②宿泊を伴う出張・視察")
setup(ws2, "出張・視察 稟議書（宿泊を伴う出張・視察）",
      "株式会社Brasserie Thierry Marx　｜　宿泊を伴う出張・視察で使用。※の項目（出張日程・宿泊数・出張予定金額・目的・結果報告）は必須。原則、出発の2週間前までに提出。")
r = 4
r = header_block(ws2, r)
r = section(ws2, r, "■ 出張の内容")
r = field(ws2, r, "出張先", True, h=34, note="都道府県・市町村、主な訪問先（例：新潟県 新潟市・燕三条）")
r = field(ws2, r, "出張日程", True, h=34, note="出発日時〜帰着日時（例：2027年1月16日（土）7:00 東京発 〜 1月17日（日）20:00 東京着）")
# 宿泊数（数値）と宿泊先
ws2.cell(r, 1, "※ 宿泊数").font = F_R; ws2.cell(r, 1).fill = FILL_L
ws2.merge_cells(start_row=r, start_column=2, end_row=r, end_column=3)
x = ws2.cell(r, 2); x.fill = FILL_I; x.number_format = '0"泊"'; x.font = F_N
ws2.cell(r, 4, "宿泊先").font = F_L; ws2.cell(r, 4).fill = FILL_L
ws2.merge_cells(start_row=r, start_column=5, end_row=r, end_column=8)
y = ws2.cell(r, 5, "ホテル名・1泊あたりの金額"); y.font = F_S; y.fill = FILL_I
box(ws2, r, 1, 8, 20); NIGHTS = r; r += 1
r = field(ws2, r, "参加者", True, h=34, note="氏名と参加日（例：上村 1/16〜17、稲葉 1/17のみ合流）")
r = field(ws2, r, "目的", True, h=60, note="何のために行き、何を持ち帰るか（例：新潟の食材・生産者の開拓、燕三条のカトラリー・器の選定、米粉・麹・酒粕の商品開発）")
r = field(ws2, r, "日程表（行程）", False, h=70, note="日ごとの訪問先・時間・面会者（紹介元：にいがた産業創造機構 等）")
r = field(ws2, r, "交通手段", False, note="新幹線・在来線・レンタカー等")
tot_row2, r = cost_table(ws2, r, [
    ("交通費", "例：新幹線 往復 ○○円×1名、現地交通費"),
    ("宿泊費", "例：○○円×1泊×1名"),
    ("食事・視察飲食代", "例：生産者との会食、地元店の視察"),
    ("サンプル購入費", "例：カトラリー・器・食材サンプル"),
    ("その他", "お土産・資料代等"),
], title="■ 出張予定金額（税込）　※必須：予定額を記入")
# 出張予定金額（必須）を明示
ws2.cell(r, 1, "※ 出張予定金額").font = F_R; ws2.cell(r, 1).fill = FILL_L
ws2.merge_cells(start_row=r, start_column=2, end_row=r, end_column=4)
x = ws2.cell(r, 2, f"=E{tot_row2}"); x.number_format = YEN; x.font = F_L; x.fill = FILL_K
ws2.cell(r, 5, "仮払い").font = F_L; ws2.cell(r, 5).fill = FILL_L
ws2.merge_cells(start_row=r, start_column=6, end_row=r, end_column=8)
y = ws2.cell(r, 6, "□ 不要　□ 必要（　　　　円）"); y.font = F_N; y.fill = FILL_I
box(ws2, r, 1, 8, 20); r += 2
r = approval(ws2, r)
from openpyxl.worksheet.pagebreak import Break
ws2.row_breaks.append(Break(id=r - 1))
r = section(ws2, r, "■ 結果報告（帰着後1週間以内に記入して提出）※必須")
r = field(ws2, r, "実施日程・参加者（実績）", True, h=34)
r = field(ws2, r, "訪問先と面会者", True, h=56, note="訪問先ごとに、会った方・話した内容")
r = field(ws2, r, "成果", True, h=70, note="見つかった食材・生産者・器・カトラリー、取引の条件（価格・ロット・納期）など")
r = field(ws2, r, "メニュー・仕入への反映", True, h=56, note="いつ・どのメニューに使うか、サンプル手配・試作の予定")
r = field(ws2, r, "次のアクション", True, h=34, note="担当・期限（例：○○さんにサンプル依頼 1/31まで）")
r = field(ws2, r, "精算", True, note="予定額と実績額の差額と理由（上の表の実績額・差額を記入）")
r = field(ws2, r, "添付", False, note="□ 領収書　□ 名刺・資料　□ 写真　□ その他（　　　　）")
r = confirm(ws2, r)

for w in (ws, ws2):
    dv = DataValidation(type="whole", operator="between", formula1="0", formula2="30", allow_blank=True)
    if w is ws2:
        dv.add(f"B{NIGHTS}"); w.add_data_validation(dv)
    w.freeze_panes = "A4"

wb.save(OUT)
print("saved", OUT)
