# -*- coding: utf-8 -*-
"""NOTA様ご依頼の財務資料 3枚（2026/12/2）
1 事業別損益（26/9期 実績・27/9期 予算）  2 貸借対照表（2026年10月末）とワイン在庫  3 今後の伸びしろ
出典：取締役会資料（2026/11/27）・Y取締役会資料（全社・EC・テック・本部）・3か年計画v16（試算表10/30版）・ワインファンドST提案（11/27）・3案比較の③
使い方: python3 build_nota_pack.py <会社案内テンプレートpptx> <出力pptx>"""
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

# ── 26/9期 実績（百万円）：取締役会資料の部門別累計（管理会計）
EC26 = dict(rev=185.8, gp=38.9, op=-6.5)
TE26 = dict(rev=422.4, gp=143.0, op=67.2)
HQ26 = dict(rev=26.8, gp=25.6, op=-60.9)
TOT26 = dict(rev=822.6, gp=360.4, op=0.2)
OT26 = {k: TOT26[k] - EC26[k] - TE26[k] - HQ26[k] for k in TOT26}
# 決算（試算表10/30版）
FIN26 = dict(rev=757.6, gp=360.4, op=0.6, nonop=-12.0, ord=-11.5, ext=-41.5, ni=-53.0)
# ── 27/9期 予算（3か年計画v16）
B27 = {"EC・酒販店卸": (220.1, 52.4, 7.5), "ワインテック（私募ファンド含む）": (678.6, 65.8, -22.7),
       "その他（テラス・店舗・賃貸・経営指導料等）": (301.2, 271.2, 146.7), "本部": (0.0, 0.0, -76.7)}
B27T = dict(rev=1200.0, gp=389.5, op=54.9, nonop=-15.0, ord=39.9, ext=0.0, ni=39.9)

def f1(v, nd=1):
    if v is None: return "―"
    s_ = f"{abs(v):,.{nd}f}"
    return ("▲" + s_) if v < -0.05 else s_

# ═══════════ 1. 事業別損益 ═══════════
s = new_slide("事業別損益（26/9期 実績・27/9期 予算）",
              "26/9期は営業利益ほぼ±0。27/9期は売上12億円・営業利益0.55億円の予算（私募ファンド5億円を含む）", band_size=11.5)
rows = [["百万円", "26/9期 実績\n売上高", "売上総利益", "営業利益", "27/9期 予算\n売上高", "売上総利益", "営業利益\n（本部費配賦前）"],
        ["EC・酒販店卸", f1(EC26["rev"]), f1(EC26["gp"]), f1(EC26["op"]), *[f1(x) for x in B27["EC・酒販店卸"]]],
        ["ワインテック（私募ファンド含む）", f1(TE26["rev"]), f1(TE26["gp"]), f1(TE26["op"]), *[f1(x) for x in B27["ワインテック（私募ファンド含む）"]]],
        ["その他（テラス・店舗・賃貸・\n経営指導料等）", f1(OT26["rev"]), f1(OT26["gp"]), f1(OT26["op"]), *[f1(x) for x in B27["その他（テラス・店舗・賃貸・経営指導料等）"]]],
        ["本部", f1(HQ26["rev"]), f1(HQ26["gp"]), f1(HQ26["op"]), *[f1(x) for x in B27["本部"]]],
        ["合計（管理会計）", f1(TOT26["rev"]), f1(TOT26["gp"]), f1(TOT26["op"]), f1(B27T["rev"]), f1(B27T["gp"]), f1(B27T["op"])]]
styles = {(i, 0): dict(bold=True, color=NAVY2, fill=CARD, align=PP_ALIGN.LEFT, size=7.0) for i in range(1, 5)}
styles[(5, None)] = dict(fill=NAVY2, color=WHITE, bold=True); styles[(5, 0)] = dict(fill=NAVY2, color=WHITE, bold=True, align=PP_ALIGN.LEFT)
for i in range(1, 5):
    for j in (4, 5, 6): styles[(i, j)] = dict(fill=BEIGE)
table(s, 0.40, 1.20, [2.40, 1.08, 1.08, 1.08, 1.08, 1.08, 1.20], [0.38, 0.27, 0.27, 0.36, 0.27, 0.27], rows, size=7.6, styles=styles)
rows = [["百万円（全社）", "26/9期 実績\n（決算・試算表10/30版）", "27/9期 予算"],
        ["売上高", f1(FIN26["rev"]), f1(B27T["rev"])],
        ["売上総利益", f1(FIN26["gp"]), f1(B27T["gp"])],
        ["営業利益", f1(FIN26["op"]), f1(B27T["op"])],
        ["営業外損益", f1(FIN26["nonop"]), f1(B27T["nonop"])],
        ["経常利益", f1(FIN26["ord"]), f1(B27T["ord"])],
        ["特別損益", f1(FIN26["ext"]), "―"],
        ["当期純利益", f1(FIN26["ni"]), f1(B27T["ni"])]]
styles = {(i, 0): dict(bold=True, color=NAVY2, fill=CARD, align=PP_ALIGN.LEFT) for i in range(1, 8)}
for i in range(1, 8):
    styles[(i, 1)] = dict(align=PP_ALIGN.CENTER); styles[(i, 2)] = dict(align=PP_ALIGN.CENTER, fill=BEIGE)
for i in (3, 7):
    styles[(i, 1)] = dict(align=PP_ALIGN.CENTER, bold=True); styles[(i, 2)] = dict(align=PP_ALIGN.CENTER, fill=BEIGE, bold=True, color=COPPER)
table(s, 0.40, 3.08, [1.50, 1.70, 1.30], [0.32] + [0.19] * 7, rows, size=7.2, styles=styles)
callout(s, 5.20, 3.12, 4.40, 1.70, "読み方",
        "26/9期は、9月に私募ファンドへの販売等で利益を計上し、通期の営業利益はほぼ±0。"
        "当期純利益の赤字は特別損失（41.5百万円）によるもの。"
        "27/9期の予算は、既存事業5.9億円＋私募ファンド5億円＋その他1.1億円。繰越欠損金（1.8億円）があるため法人税はほぼかからない。")
tb(s, 0.40, 4.92, 9.20, 0.46,
   "事業別（上表）は取締役会資料の管理会計（部門別累計）。全社（下表）の26/9期は決算の試算表（2026/10/30版）で、管理会計との売上の差（65百万円）は9月の計上方法の違いで、"
   "売上総利益は同額。27/9期は取締役会で承認した予算。部門利益は本部費の配賦前。ティエリーマルクス・ワイナート等の新規事業は含まない（3枚目）。",
   size=6.0, color=GREY, space=1.1)

# ═══════════ 2. 貸借対照表とワイン在庫 ═══════════
s = new_slide("貸借対照表とワイン在庫（2026年9月末）",
              "自己資本3.2億円に、ワイン在庫の含み益3.8億円。有利子負債5.0億円は在庫で十分に裏付けられている", band_size=11.5)
rows = [["資産（百万円）", "", "負債・純資産（百万円）", ""],
        ["現金及び預金", "51", "買掛金", "150"],
        ["売上債権", "213", "借入金（短期105・長期398）", "503"],
        ["商品（ワイン在庫）", "741", "預り金", "228"],
        ["その他流動資産", "104", "その他負債", "160"],
        ["有形固定資産", "98", "負債合計", "1,041"],
        ["無形固定資産", "84", "資本金・資本準備金", "437"],
        ["投資その他の資産", "67", "利益剰余金", "▲119"],
        ["資産合計", "1,358", "純資産合計", "318"]]
styles = {}
for i in range(1, 9):
    styles[(i, 0)] = dict(align=PP_ALIGN.LEFT); styles[(i, 2)] = dict(align=PP_ALIGN.LEFT)
for i in (3,):
    styles[(i, 0)] = dict(align=PP_ALIGN.LEFT, bold=True, color=COPPER); styles[(i, 1)] = dict(bold=True, color=COPPER)
for i in (2,):
    styles[(i, 2)] = dict(align=PP_ALIGN.LEFT, bold=True, color=COPPER); styles[(i, 3)] = dict(bold=True, color=COPPER)
styles[(8, None)] = dict(fill=NAVY2, color=WHITE, bold=True); styles[(8, 0)] = styles[(8, 2)] = dict(fill=NAVY2, color=WHITE, bold=True, align=PP_ALIGN.LEFT)
styles[(5, 2)] = dict(align=PP_ALIGN.LEFT, bold=True); styles[(5, 3)] = dict(bold=True)
table(s, 0.40, 1.20, [1.55, 0.60, 2.15, 0.60], [0.24] + [0.22] * 8, rows, size=7.3, merges=[(0, 0, 0, 1), (0, 2, 0, 3)], styles=styles)
# 主要指標
KP = [("キャッシュ", "0.51", "億円", "月次で変動（10月末は0.39億円）"),
      ("有利子負債", "5.0", "億円", "短期1.05・長期3.98。ネット4.5億円"),
      ("自己資本", "3.2", "億円", "自己資本比率 23.4%")]
for k, (lab, val, unit, sub) in enumerate(KP):
    y = 1.20 + k * 0.62
    rect(s, 5.55, y, 4.05, 0.56, fill=CARD); rect(s, 5.55, y, 0.05, 0.56, fill=COPPER)
    tb(s, 5.70, y + 0.05, 1.20, 0.20, lab, size=8, bold=True, color=NAVY2)
    tb(s, 5.70, y + 0.22, 1.40, 0.30, [[(val, {"sz": 16, "b": True, "c": COPPER}), (" " + unit, {"sz": 8, "b": True, "c": NAVY2})]])
    tb(s, 7.10, y + 0.10, 2.45, 0.40, sub, size=6.8, color=GREY, space=1.1, anchor=MSO_ANCHOR.MIDDLE)
tb(s, 0.40, 3.30, 5.00, 0.20, "ワイン在庫の簿価と時価（億円・税抜）", size=8.5, bold=True, color=NAVY2)
rows = [["", "簿価", "時価", "含み益", "BS計上"],
        ["WineBank自社在庫", "7.4", "11.2", "3.8", "あり"],
        ["アピシウス在庫（グループ会社）", "3.7", "6.3", "2.6", "なし"],
        ["お客様の預かりワイン", "10.4", "13.3", "2.9", "なし"],
        ["合計（管理を含む）", "21.5", "30.7", "9.2", ""]]
styles = {(i, 0): dict(align=PP_ALIGN.LEFT, bold=True, color=NAVY2, fill=CARD) for i in range(1, 5)}
for j in (1, 2, 3, 4): styles[(1, j)] = dict(bold=True, color=COPPER, fill=BEIGE)
styles[(4, None)] = dict(bold=True)
table(s, 0.40, 3.50, [2.10, 0.70, 0.70, 0.70, 0.70], [0.21] * 5, rows, size=7.0, styles=styles)
callout(s, 5.55, 3.18, 4.05, 1.62, "実質的な純資産",
        "自社在庫は簿価7.4億円に対し、時価は約11.2億円で、含み益は約3.8億円。"
        "純資産3.2億円＋含み益3.8億円＝約7.0億円（税効果前）。")
tb(s, 0.40, 4.86, 5.00, 0.50,
   "BSは2026年9月末（決算の試算表ベース、確定前）。時価は市場の販売価格による社内推計（税抜）。アピシウス在庫・預かりワインはWineBankのBS外（管理のみ）。"
   "26/9期末の繰越欠損金は約1.8億円（税務上の加減算は未反映）。", size=6.0, color=GREY, space=1.1)

# ═══════════ 3. 今後の伸びしろ ═══════════
s = new_slide("今後の伸びしろ：WineBank本体の予算に上乗せする5つの柱",
              f"本体の予算（2030年度 売上{SN['wb_r'][4]/100:.0f}億円・営業利益{SN['wb_o'][4]/100:.1f}億円）に、新しい柱を加えて売上{SN['rev'][4]/100:.0f}億円・営業利益{SN['op'][4]/100:.1f}億円へ", band_size=11)
P = [("① ワインファンド（ST）の公募化", "30億円規模",
      "大手証券会社と、ワインを裏付けとするセキュリティ・トークンの組成を協議中。私募ファンドの実績を土台に公募化を目指す。"
      "WineBankはワインの供給と運用を担い、ワインの販売粗利と運用報酬を得る。"),
     ("② ブラッスリー ティエリーマルクス", f"2030年度 売上{SN['tm_r'][4]/100:.1f}億円",
      "都心での1号店から多店舗展開へ。シェフ個人に依存しない、ブランドと仕組みで伸ばせる業態。"
      "飲料の比率が高く、WineBankのワインの出口になる。"),
     ("③ ワイナート（ワイン専門誌）", f"2030年度 売上{SN['wi_r'][4]/100:.1f}億円",
      "事業承継を予定。専門誌のメディア力に日本ワインのEC（将来は輸出も）を組み合わせる。"
      "ワイン好きの読者を、WineBankの会員・ファンドにつなげる。"),
     ("④ オーベルジュ ティエリーマルクス", "1施設1億円のフィー",
      "余市・軽井沢・京都で構想中。開発資金は外部の投資家に依頼し、"
      "WineBankは企画・マネジメントを担ってフィーを得る（1施設1億円を想定）。"),
     ("⑤ 高級ケータリング（ティエリーマルクス）", "構想段階",
      "クルーズ船を運航するパートナー企業と組み、東京湾のクルージングを皮切りに、ティエリーマルクスブランドの高級ケータリングを展開。"
      "船上・イベントの場もWineBankのワインの出口にする。")]
BOX = [(0.40, 1.18, 2.98), (3.51, 1.18, 2.98), (6.62, 1.18, 2.98), (0.40, 2.56, 4.53), (5.07, 2.56, 4.53)]
for (h_, big, body), (x, y, w) in zip(P, BOX):
    rect(s, x, y, w, 1.30, fill=CARD); rect(s, x, y, 0.05, 1.30, fill=COPPER)
    tb(s, x + 0.15, y + 0.05, w - 0.25, 0.22, h_, size=9, bold=True, color=NAVY2)
    tb(s, x + 0.15, y + 0.27, w - 0.25, 0.22, big, size=9, bold=True, color=COPPER)
    tb(s, x + 0.15, y + 0.52, w - 0.25, 0.76, body, size=6.9, color=NAVY, space=1.15)
rows = [["億円", "2026年度（27/9期）", "2027年度", "2028年度", "2029年度", "2030年度（31/9期）"],
        ["WineBank本体（予算） 売上／営業利益"] + [f"{SN['wb_r'][i]/100:.1f}／{SN['wb_o'][i]/100:.1f}" for i in range(5)],
        ["新計画（②③④等を加算） 売上／営業利益"] + [f"{SN['rev'][i]/100:.1f}／{SN['op'][i]/100:.1f}" for i in range(5)]]
st = {(2, None): dict(fill=BEIGE, bold=True, color=COPPER), (2, 0): dict(fill=BEIGE, bold=True, color=NAVY2, align=PP_ALIGN.LEFT),
      (1, 0): dict(bold=True, color=NAVY2, fill=CARD, align=PP_ALIGN.LEFT)}
table(s, 0.40, 4.02, [2.95, 1.25, 1.25, 1.25, 1.25, 1.25], [0.26, 0.22, 0.22], rows, size=7.3, styles=st)
tb(s, 0.40, 4.78, 9.20, 0.40,
   "年度＝WineBank決算期（10月〜翌9月）。2029・2030年度の本体は予算の伸びで延長した仮置き。新計画は①の公募化を含まない。"
   "②〜④は構想段階の試算、⑤は数値に含まない。条件は協議・検討中。",
   size=5.8, color=GREY, space=1.1)

lst = pr.slides._sldIdLst
for el in list(lst)[:N_ORIG]:
    pr.part.drop_rel(el.get(R + "id")); lst.remove(el)
pr.core_properties.author = pr.core_properties.last_modified_by = "株式会社WineBank"
pr.core_properties.title = "WineBank 財務資料"
pr.save(OUT); print("saved", OUT, len(pr.slides), "OT26", {k: round(v, 1) for k, v in OT26.items()})
