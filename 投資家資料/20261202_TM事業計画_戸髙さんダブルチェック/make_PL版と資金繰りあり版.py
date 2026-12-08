# -*- coding: utf-8 -*-
"""v3.7 -> v3.8（上乗せ案件をその他に集約）と、VC向けPLのみ版（値のみ・資金繰り関連なし）を作る。
LibreOffice (UNO) で行削除するので、式の参照はLOが自動で直す。
使い方: python3 make_v38.py <v37.xlsx> <out_v38.xlsx> <out_pl.xlsx>"""
import sys, re, time, subprocess, os
import uno
from com.sun.star.beans import PropertyValue

SRC, OUT_FULL, OUT_PL = [os.path.abspath(p) for p in sys.argv[1:4]]


def pv(n, v):
    p = PropertyValue(); p.Name = n; p.Value = v; return p


proc = subprocess.Popen(["soffice", "--headless", "--invisible", "--norestore",
                         "--accept=socket,host=localhost,port=2002;urp;"])
ctx = None
for _ in range(60):
    try:
        local = uno.getComponentContext()
        resolver = local.ServiceManager.createInstanceWithContext("com.sun.star.bridge.UnoUrlResolver", local)
        ctx = resolver.resolve("uno:socket,host=localhost,port=2002;urp;StarOffice.ComponentContext")
        break
    except Exception:
        time.sleep(1)
smgr = ctx.ServiceManager
desktop = smgr.createInstanceWithContext("com.sun.star.frame.Desktop", ctx)


def load(path):
    return desktop.loadComponentFromURL(uno.systemPathToFileUrl(path), "_blank", 0, (pv("Hidden", True),))


def save(doc, path):
    doc.storeToURL(uno.systemPathToFileUrl(path), (pv("FilterName", "Calc MS Excel 2007 XML"),))


def col(n):  # 0-based -> letters
    s = ""
    n += 1
    while n:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s


def replace_text(doc, a, b, sheets=None):
    for i in range(doc.Sheets.Count):
        sh = doc.Sheets.getByIndex(i)
        if sheets and sh.Name not in sheets:
            continue
        rd = sh.createReplaceDescriptor()
        rd.SearchString = a; rd.ReplaceString = b
        rd.SearchRegularExpression = False
        sh.replaceAll(rd)


def check_errors(doc, label):
    bad = []
    for i in range(doc.Sheets.Count):
        sh = doc.Sheets.getByIndex(i)
        cur = sh.createCursor(); cur.gotoEndOfUsedArea(False)
        er, ec = cur.RangeAddress.EndRow, cur.RangeAddress.EndColumn
        rng = sh.getCellRangeByPosition(0, 0, ec, er)
        for r, row in enumerate(rng.getDataArray()):
            for c, v in enumerate(row):
                if isinstance(v, str) and (v.startswith("#REF") or v.startswith("Err:") or v.startswith("#NAME")):
                    bad.append((sh.Name, col(c) + str(r + 1), v))
        # 式の結果がエラーのセル
        for r in range(er + 1):
            pass
    print(label, "error cells:", len(bad), bad[:10])
    return bad


def formula_errors(doc, label):
    bad = []
    for i in range(doc.Sheets.Count):
        sh = doc.Sheets.getByIndex(i)
        cur = sh.createCursor(); cur.gotoEndOfUsedArea(False)
        er, ec = cur.RangeAddress.EndRow, cur.RangeAddress.EndColumn
        rng = sh.getCellRangeByPosition(0, 0, ec, er)
        fa = rng.getFormulaArray()
        for r, row in enumerate(fa):
            for c, f in enumerate(row):
                if isinstance(f, str) and "#REF" in f:
                    bad.append((sh.Name, col(c) + str(r + 1), f[:60]))
    print(label, "formulas with #REF:", len(bad), bad[:10])
    return bad


def key_numbers(doc):
    out = {}
    for n in ("5か年サマリー", "連結（年次）"):
        s = doc.Sheets.getByName(n)
        for r in range(0, 80):
            for c in range(2, 7):
                cell = s.getCellByPosition(c, r)
                if cell.Type.value in ("VALUE", "FORMULA") and cell.getError() == 0 and not cell.String == "":
                    out[(n, r, c)] = round(cell.Value, 4)
    return out


# ═══════════ 1. 内部用 v3.8 ═══════════
doc = load(SRC)
# 12/8 中野さん：グループ経営指導料は27/9期だけ2,000万円、28/9期以降は8,000万円
pz = doc.Sheets.getByName("前提")
assert pz.getCellRangeByName("A11").String.startswith("グループ経営指導料")
pz.getCellRangeByName("C11").Value = 20000000
for a in ("D11", "E11", "F11", "G11"):
    pz.getCellRangeByName(a).Value = 80000000
doc.calculateAll()
before = key_numbers(doc)
print("before n=", len(before), "OP row sample", [v for k, v in before.items() if k[0]=="連結（年次）"][:3])


FIX = {("部門別PL（年次）", "A4"): "■ 27/9期", ("部門別PL（年次）", "A36"): "■ 28/9期", ("部門別PL（年次）", "A68"): "■ 29/9期",
       ("部門別PL（年次）", "A100"): "■ 30/9期", ("部門別PL（年次）", "A132"): "■ 31/9期",
       ("TM_サマリー", "A1"): "ティエリーマルクス事業　5か年事業計画サマリー（2027/4〜2032/3）　単位：百万円",
       ("TM_サマリー", "A2"): "① ブラッスリー9店（2027/4 六本木ミッドタウン〜2032/3）＋② オーベルジュ3施設の企画・マネジメントフィー＝③。上段＝TM決算期（4月〜翌3月）、下段＝WineBank決算期。",
       ("TM_年次集計", "A3"): "項　目（TM決算期：FY2027＝2027/4〜2028/3）",
       ("WA_前提条件", "A2"): "青字＝入力値。運営年度＝承継月（2027年3月）から12か月ごと（1年目＝2027/3〜2028/2）。WineBank決算期＝10月〜翌9月。"}
for (sn, addr), txt in FIX.items():
    doc.Sheets.getByName(sn).getCellRangeByName(addr).String = txt
# --- 部門別PL（年次）：上乗せ案件の行をその他の既存事業に寄せて削除 ---
bp = doc.Sheets.getByName("部門別PL（年次）")
for b in (134, 102, 70, 38, 6):          # 1-based の各期ブロックの「既存事業 売上」行。下から処理
    r_sales, r_gp, r_tot = b - 1, b + 3, b + 8   # 0-based: 売上, 粗利（積み上げ）, 粗利 計
    for r in (r_sales, r_gp):
        c = bp.getCellByPosition(4, r)    # E列＝その他
        f = c.Formula
        m = re.search(r"月次モデル\.?\$?([A-Z]+)\$?\d+", f) or re.search(r"月次モデル!([A-Z]+)\d+", f)
        yc = re.search(r"([A-Z]{2})\d+/1000000", f).group(1)
        c.Formula = f + "+$月次モデル.%s132/1000000" % yc
    for ci in range(1, 6):                # B..F「粗利 計」から上乗せの粗利（b+8行目）を外す
        c = bp.getCellByPosition(ci, r_tot)
        L = col(ci)
        c.Formula = "=%s%d+%s%d" % (L, b + 6, L, b + 7)
    bp.Rows.removeByIndex(b + 7, 1)       # 「上乗せ案件の粗利」(1-based b+8)
    bp.Rows.removeByIndex(b + 1, 1)       # 「上乗せ案件」(1-based b+2)
bp.getCellByPosition(0, 1).String = bp.getCellByPosition(0, 1).String.replace("上乗せ案件はその他に計上", "経営指導料はその他の既存事業に含めて計上")

# --- 月次モデル：上乗せ案件4行を「経営指導料」1行にまとめ、その他の区分に ---
mm = doc.Sheets.getByName("月次モデル")
mm.getCellByPosition(0, 126).String = "■ その他：経営指導料（原価なし）"
mm.getCellByPosition(0, 127).String = "その他"
mm.getCellByPosition(1, 127).String = "経営指導料"
mm.getCellByPosition(2, 127).String = "年額÷12（前提の経営指導料の合計）"
for ci in range(3, 63):                    # D..BK（60か月）
    L = col(ci)
    mm.getCellByPosition(ci, 127).Formula = "=SUM(INDEX($前提.$C$11:$G$14;0;INT((%s$5-1)/12)+1))/12" % L
mm.Rows.removeByIndex(128, 3)              # 129〜131行目（TMコンサル・Apiciusコンサル・クルーザー）
mm.getCellByPosition(0, 128).String = "その他"
mm.getCellByPosition(1, 128).String = "経営指導料 計（売上＝粗利）"

# --- 文言（全シート） ---
for a, b in [("上乗せ案件", "経営指導料"), ("上乗せ除く", "経営指導料除く"), ("（上乗せ）", "（経営指導料）")]:
    replace_text(doc, a, b)

doc.calculateAll()
after = key_numbers(doc)
diff = [(k, before[k], after.get(k)) for k in before if before[k] != after.get(k)]
print("after  n=", len(after), "diffs", diff[:5])
assert not diff, "数字が変わった"
formula_errors(doc, "v3.8")
check_errors(doc, "v3.8")
save(doc, OUT_FULL)
doc.close(True)
print("saved", OUT_FULL)

# ═══════════ 2. VC向け：PLのみ（値のみ、資金繰り関連なし） ═══════════
doc = load(OUT_FULL)
doc.calculateAll()
# 値に変換
for i in range(doc.Sheets.Count):
    sh = doc.Sheets.getByIndex(i)
    cur = sh.createCursor(); cur.gotoEndOfUsedArea(False)
    rng = sh.getCellRangeByPosition(0, 0, cur.RangeAddress.EndColumn, cur.RangeAddress.EndRow)
    rng.setDataArray(rng.getDataArray())

# シートの削除（資金繰り・CF・社内向け・連結外の参考）
replace_text(doc, "■ 資金繰りの前提", "■ 私募ファンド・CLUB等の前提")
for n in ["資金繰り", "TM_月次CF"]:
    if doc.Sheets.hasByName(n):
        doc.Sheets.removeByName(n)


def label(sh, r):
    return " ".join(sh.getCellByPosition(c, r).String for c in range(0, 3))


def delete_rows(sheet, pred, maxr=300):
    sh = doc.Sheets.getByName(sheet)
    rows = [r for r in range(1, maxr) if pred(label(sh, r))]   # 1行目（シートの見出し）は残す
    for r in reversed(rows):
        sh.Rows.removeByIndex(r, 1)
    print(sheet, "deleted rows", [r + 1 for r in rows])


# TM_①ブラッスリー店舗別：削除した見出しの下の明細（店ごとの行）が残るので、見出しごと消す
sh = doc.Sheets.getByName("TM_①ブラッスリー店舗別")
rows, cur_blk = [], None
for r in range(300):
    t = label(sh, r)
    if t.strip().startswith("■"):
        cur_blk = t
    if cur_blk and any(k in cur_blk for k in ("開業時現金支出", "分割弁済", "分割払い", "開業投資")):
        rows.append(r)
for r in reversed(rows):
    sh.Rows.removeByIndex(r, 1)

cashre = re.compile("現預金|現金残高|営業CF|投資CF|財務CF|累計の営業キャッシュ|開業時現金支出|分割弁済|分割払い 月初残高|"
                    "分割払い残高|開業投資|■ 資金|③ 資金|期首現預金|約定返済|私媒用|私募用ワインの立替|仕入れの前倒し|"
                    "つなぎ借入|在庫から充てる|譲受対価の支払|累計営業損益＋譲受対価|追加借入 実行|追加借入 金額|期首現金残高|"
                    "WineBankからの資金")
for n in ["前提", "5か年サマリー", "連結（年次）", "TM_サマリー", "TM_年次集計", "TM_①ブラッスリー店舗別", "TM_前提条件",
          "WA_月次PL", "月次モデル", "私募案件", "TM_月次PL", "TM_出店計画"]:
    if doc.Sheets.hasByName(n):
        delete_rows(n, lambda t: bool(cashre.search(t)))

# TM_出店計画の「開業時現金支出」列は外す
sp = doc.Sheets.getByName("TM_出店計画")
for r in range(0, 30):
    if sp.getCellByPosition(9, r).String == "開業時現金支出":
        sp.Columns.removeByIndex(9, 1)
        break
replace_text(doc, "資金繰りのみ（承継月）", "承継月に支払")
# 表紙：資金繰り・TM_月次CFの行を外し、説明から資金繰りを外す
cv = doc.Sheets.getByName("表紙")
for r in reversed(range(40)):
    if cv.getCellByPosition(1, r).String in ("資金繰り", "TM_月次CF"):
        cv.Rows.removeByIndex(r, 1)

for a, b in [("WineBank本体はこのブックの月次モデル・資金繰り。", "WineBank本体は月次モデル。"), ("資金繰りの法人税", "繰越欠損金を考慮した法人税"),
             ("■ 資金繰りの前提", "■ 私募ファンド・CLUB等の前提"), ("・③ 資金）", "）"), ("計上方法、経営指導料、資金繰り、伸び率などの前提", "計上方法、経営指導料、伸び率などの前提"),
             ("・期末現預金", ""), ("期末現預金と連結", "連結"), ("・③ 資金", ""), ("（使い方〜資金繰り）", "")]:
    replace_text(doc, a, b)
doc.calculateAll()
pl = key_numbers(doc)
print("PL n=", len(pl))
save(doc, OUT_PL)
doc.close(True)
print("saved", OUT_PL)
desktop.terminate()
proc.wait(timeout=30)
