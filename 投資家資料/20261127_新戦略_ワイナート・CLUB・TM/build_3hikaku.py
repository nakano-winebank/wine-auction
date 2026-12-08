# -*- coding: utf-8 -*-
"""3案比較 v2（2026/11/29更新）：①現状／②カンテサンス案（これまでの増資案）／③WineBank＋ティエリーマルクス＋ワイナート（＋新CLUB）
・TMは11/29のフレンチイノベーティブHD 5か年計画（ブラッスリー9店、六本木2027/4〜）に更新。オーベルジュはベース外の上振れオプション
・ワインを売る事業から見た比較（投下資本と、来店客がWineBankの顧客になる割合）を追加
使い方: python3 build_3hikaku.py <会社案内テンプレートpptx> <出力pptx> <出力xlsx>"""
import os, sys
import openpyxl
from openpyxl.styles import Font, PatternFill
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_LABEL_POSITION
HERE = os.path.dirname(os.path.abspath(__file__))
SIMPLE = os.path.join(HERE, "..", "20261115_シンプル版_WineBank＋カンテサンス")
TPL, OUT, XLS = sys.argv[1], sys.argv[2], sys.argv[3]
import model_v2 as V
import build_chokuei as C
import build_upside as U

src = open(os.path.join(SIMPLE, "build_slides_simple.py"), encoding="utf-8").read()
argv0 = sys.argv; sys.argv = ["x", TPL, os.path.join(SIMPLE, "model_simple.json"), OUT]
exec(src[:src.index("\nNY = 5")]); sys.argv = argv0
MA = M

YL = ["27/9期", "28/9期", "29/9期", "30/9期", "31/9期"]
# ① 現状
S0 = dict(rev=[C.WB[y][0] for y in V.YRS], op=[C.WB[y][1] for y in V.YRS])
S0["ni"] = [(S0["op"][i] - C.WB_NONOP[y]) * (1 - C.TAX) for i, y in enumerate(V.YRS)]
if V.FINAL:   # 12/8 最終版：①現状＝5か年事業計画のWineBank単体（売上・営業利益・当期純利益）
    S0 = dict(rev=V.F["wb_rev"], op=V.F["wb_op"], ni=V.WB_NI_FINAL)
mc0 = S0["ni"][4] / 100 * 20
# ② カンテサンス案（11/15シンプル版）
p2 = MA["p2"]
SA = dict(rev=p2["rev"], op=p2["op"], ni=MA["scn"]["r5"]["p2"]["attrib_ni"], ni10=MA["scn"]["r10"]["p2"]["attrib_ni"])
def caseA(raise_, sh, ni):
    post = 57 * (5790 + sh) / 1e4; own = sh / (5790 + sh); mc = ni / 100 * 20; mult = mc * own / raise_
    return dict(post=post, mc=mc, mult=mult, irr=mult ** (1 / 4.5) - 1)
A5, A10 = caseA(5, 877, SA["ni"][4]), caseA(10, 1754, SA["ni10"][4])
# ③ 新計画
SN, N5, CR, CU = V.SN, V.N5, V.CR, V.CUST
o = lambda v: oku(v)
rng = lambda a, b: f"{o(a)}→{o(b)}億円"
q, t, w = CR["q"], CR["t"], CR["w"]
qc, tc = q["gp_c"] + q["gp_s"], t["gp_c"] + t["gp_s"]

def chart(s, kind, x, y, w_, h, cats, series, colors, title=None, fmt='0.0', legend=True, labels=True, size=7):
    cd = CategoryChartData(); cd.categories = cats
    for n, vals in series: cd.add_series(n, vals)
    ch = s.shapes.add_chart(kind, I(x), I(y), I(w_), I(h), cd).chart
    ch.font.size = Pt(size); ch.font.name = F
    ch.has_legend = legend
    if legend:
        ch.legend.position = XL_LEGEND_POSITION.TOP; ch.legend.include_in_layout = False; ch.legend.font.size = Pt(size)
    if title:
        ch.has_title = True; ch.chart_title.text_frame.text = title
        r = ch.chart_title.text_frame.paragraphs[0].runs[0]; r.font.size = Pt(size + 1); r.font.bold = True; r.font.name = F
    else:
        ch.has_title = False
    pl = ch.plots[0]
    for ser, col in zip(pl.series, colors):
        ser.format.fill.solid(); ser.format.fill.fore_color.rgb = RGBColor.from_string(col)
    if labels:
        pl.has_data_labels = True; dl = pl.data_labels; dl.font.size = Pt(size - 0.5)
        dl.number_format = fmt; dl.number_format_is_linked = False; dl.position = XL_LABEL_POSITION.OUTSIDE_END
    ch.value_axis.has_major_gridlines = False; ch.value_axis.visible = False
    ch.category_axis.tick_labels.font.size = Pt(size)
    ch.category_axis.tick_labels.font.name = F
    try:
        pl.gap_width = 60; pl.overlap = 0
    except Exception:
        pass
    _meiryo(ch)
    return ch
GREYC = "A6A6A6"
def _meiryo(ch):
    """グラフ内の全テキスト（凡例・軸・ラベル・タイトル）の欧文・和文フォントをメイリオに"""
    cs = ch._chartSpace
    for el in list(cs.iter(A + "defRPr")) + list(cs.iter(A + "rPr")):
        for tag in ("latin", "ea", "cs"):
            f_ = el.find(A + tag)
            if f_ is None:
                f_ = etree.SubElement(el, A + tag)
            f_.set("typeface", F)

# ───────── 1. 3案の比較
s = new_slide("事業計画と増資案の比較（①現状／②カンテサンス案／③新計画）",
              "③ 新計画：WineBank＋ティエリーマルクス（子会社81%）＋ワイナート＋新WineBank CLUB")
hd = ["", "① 現状\n（WineBank単体）", "② カンテサンス案\n（これまでの増資案）", "③ 新計画\n（TM＋ワイナート＋CLUB）"]
rows = [hd,
    ["事業の組み合わせ", "ワイン販売・WineTech", "①＋カンテサンス（三つ星1店）\n持分51%→64〜77%", "①＋TM 9店（81.3%）＋ワイナート（日本ワインEC）\n＋新CLUB＋オーベルジュの企画・マネジメント"],
    ["売上高（27/9期→29/9期）", rng(S0["rev"][0], S0["rev"][2]), rng(SA["rev"][0], SA["rev"][2]), rng(SN["rev"][0], SN["rev"][2])],
    ["営業利益（27/9期→29/9期）", rng(S0["op"][0], S0["op"][2]), rng(SA["op"][0], SA["op"][2]), rng(SN["op"][0], SN["op"][2])],
    ["2030年度（31/9期）売上／営業利益", f"{o(S0['rev'][4])}／{o(S0['op'][4])}億円", f"{o(SA['rev'][4])}／{o(SA['op'][4])}億円", f"{o(SN['rev'][4])}／{o(SN['op'][4])}億円"],
    ["2030年度 純利益（WineBank帰属）", f"{o(S0['ni'][4])}億円", f"{o(SA['ni'][4])}億円", f"{o(SN['ni'][4])}億円"],
    ["WineBankの投下資本", "―", f"約{CU['q']['capital']:.0f}億円（うち借入15億円）", f"TM 現金{V.RAISE:.1f}億円＋株式交付{V.BUY:.2f}億円\n＋ワイナート{CU['w']['capital']:.1f}億円"],
    ["ワインを売る事業への寄与（成熟時・年）", "―", f"約{qc/100:.1f}億円（顧客化{q['gp_c']/100:.2f}＋供給{q['gp_s']/100:.2f}）",
     f"TM 約{tc/100:.1f}億円（顧客化{t['gp_c']/100:.2f}＋供給{t['gp_s']/100:.2f}）\n＋ワイナート 約{(w['gp_c']+w['gp_s'])/100:.1f}億円（日本ワインEC含む）"],
    ["借入・保証", "既存の借入のみ", "みずほLBO15億円（WineBank連帯保証）\nアーンアウト最大6.8億円", "新たな借入なし（出店は家主の分割払い、\nオーベルジュの開発資金は投資家）"],
    ["増資額／1株価格／プレ／ポスト", "―／45万円／26.1億円／―", f"5億円／57万円／33.0億円／{A5['post']:.1f}億円", f"現金{V.RAISE:.1f}億＋株式交付{V.BUY:.2f}億／{V.PX}万円\n／{V.PRE:.1f}億円／{N5['post']:.1f}億円"],
    ["時価総額（PER20倍）／投資倍率", f"{mc0:.0f}億円／―", f"{A5['mc']:.0f}億円／{A5['mult']:.1f}倍", f"{N5['mc']:.0f}億円／{N5['mult']:.1f}倍"],
    ["主なリスク", "規模と成長の説明力", "シェフ個人への依存・借入と保証\n1店への集中・決済期限", "1号店の実績（2027年4月開業）\n出店の実行・ブランド契約の期間"]]
rh = [0.32, 0.32, 0.20, 0.20, 0.20, 0.20, 0.30, 0.30, 0.30, 0.30, 0.20, 0.30]
st = {(i, 3): dict(fill=BEIGE, bold=True) for i in range(1, len(rows))}
st[(0, 3)] = dict(fill=COPPER, color=WHITE, bold=True, align=PP_ALIGN.CENTER)
for i in range(1, len(rows)):
    for j in (1, 2, 3): st.setdefault((i, j), {}).update(align=PP_ALIGN.CENTER)
table(s, 0.30, 1.18, [2.10, 1.75, 2.65, 2.90], rh, rows, size=6.6, styles=st)
tb(s, 0.30, 4.31, 9.40, 0.62,
   f"③のプレ{V.PRE:.1f}億円の根拠：WineBank単体{V.WB_PRE:.1f}億円（前回ラウンドのポスト）＋TM運営会社のアピシウス株主の持分81.3%の評価{V.TM_V:.1f}〜{V.TM_V_LAST:.1f}億円"
   f"［2031年度EBITDA {V.TM_EBITDA31:.2f}億円×5倍−家主の分割払い残{V.INST_31:.1f}億円＋保証金{V.DEPOSIT:.1f}億円−追加借入{V.ADD_DEBT:.1f}億円"
   f"＝{V.TM_EBITDA31*5-V.INST_31+V.DEPOSIT-V.ADD_DEBT:.1f}億円を年25%・5年で割戻し×81.3%／直近の第三者価格16万円ベース］"
   f"−取得対価{V.BUY:.2f}億円（アピシウス株主にWineBank株を割当＝株式交付）"
   f"＝{V.PRE_LO:.1f}〜{V.PRE_HI:.1f}億円 → 1株{V.PX}万円×5,790株（潜在株込み）＝{V.PRE:.1f}億円。"
   f"ポスト＝株式交付{V.XCH_SH}株（{V.BUY:.2f}億円）＋現金の増資{V.CASH_SH}株（{V.RAISE:.1f}億円）を加えた{V.TOT_SH:,}株×{V.PX}万円＝{V.POST:.1f}億円。",
   size=6.0, color="C00000", bold=True, space=1.1)
tb(s, 0.30, 4.95, 9.40, 0.50,
   "年度＝WineBank決算期（10月〜翌9月）。①③は5か年事業計画（12/8最終版）。②は11/15シンプル版（カンテサンスは12か月プロフォーマ、5億円調達時）。"
   "③のTMは11/29のフレンチイノベーティブHD 5か年計画のブラッスリー9店（3月決算を月次でWB期に組替え）。オーベルジュは企画・マネジメントフィー（1施設1億円、開業の1年前の期に計上：29/9〜31/9期）のみで、運営損益・分譲益は含めない（開発資金は投資家）。"
   f"TMの外部株主（{(1-V.TM_OWN)*100:.1f}%）は既に投資が決まっており、株式交換（交付）に応じる義務はない。"
   "本計画は外部株主が残る前提（WineBankの持分81.3%、TMの利益の18.7%は少数株主）で作成。ワイン事業への寄与は仮定を置いた試算（4枚目）。",
   size=5.6, color=GREY, space=1.08)

# ───────── 2. PLの優劣
s = new_slide("PLの比較：②カンテサンス案 対 ③TM＋ワイナート＋CLUB",
              f"売上は30/9期に③が②を上回る。営業利益は②が上回り、31/9期で約{SA['op'][4]/SN['op'][4]:.1f}倍の差")
cats = YL
chart(s, XL_CHART_TYPE.COLUMN_CLUSTERED, 0.25, 1.18, 4.75, 2.55, cats,
      [("① 現状", [v / 100 for v in S0["rev"]]), ("② カンテサンス案", [v / 100 for v in SA["rev"]]), ("③ 新計画", [v / 100 for v in SN["rev"]])],
      [GREYC, NAVY, COPPER], title="売上高（億円）")
chart(s, XL_CHART_TYPE.COLUMN_CLUSTERED, 5.05, 1.18, 4.75, 2.55, cats,
      [("① 現状", [v / 100 for v in S0["op"]]), ("② カンテサンス案", [v / 100 for v in SA["op"]]), ("③ 新計画", [v / 100 for v in SN["op"]])],
      [GREYC, NAVY, COPPER], title="営業利益（億円）")
rows = [["億円"] + YL]
for name, d in (("② 純利益（WineBank帰属）", SA["ni"]), ("③ 純利益（WineBank帰属）", SN["ni"])):
    rows.append([name] + [o(v) for v in d])
rows.append(["③ うちTMブラッスリー 営業利益"] + [o(v) for v in SN["tm_o"]])
rows.append(["③ TM店舗数（期末）"] + [f"{V.STORES[y]:.0f}店" for y in V.YRS])
st = {(2, None): dict(fill=BEIGE, bold=True)}
table(s, 0.30, 3.82, [2.10, 0.56, 0.56, 0.56, 0.56, 0.56], [0.21] * 5, rows, size=6.6, styles=st)
callout(s, 5.40, 3.82, 4.30, 1.10, "読み方",
        "②は三つ星1店の高い利益率（約50%）で、初年度から利益が大きい。③は出店とCLUB・ワイナートの積上げで伸び、"
        "利益の厚みは②に届かない。ただし③は少数株主がなく利益がすべてWineBankに帰属し、借入・保証もないため、純利益の差は営業利益の差より小さい。")

# ───────── 3. 新計画の3か年
s = new_slide("新計画の3か年（2026〜2028年度）", "知る・読む（ワイナート）→ 消費・飲む（アピシウス・ティエリーマルクス・CLUB）⇔ 保管・投資（WineTech）", band_size=11.5)
EC = [210.60, 232.53, 242.95, 253.90, 265.40]
TECH = [212.96 + 500, 275.00 + 675, 314.96 + 990, 366.57 + 1335, 415.05 + 1775]
OTH = [90 + 163.89] * 5; OTH[0] = 110 + 163.89
r5 = lambda lab, vals: [lab] + [mil(v) for v in vals]
rows = [["百万円", "2026年度\n27/9期", "2027年度\n28/9期", "2028年度\n29/9期", "参考\n30/9期", "参考\n31/9期"],
    r5("ワイン販売（EC・卸）", EC), r5("WineTech（私募ファンド含む）", TECH), r5("その他ワイン関連売上", OTH),
    r5("メディア：ワイナート（日本ワインEC含む）", SN["wi_r"]), r5("会員：新WineBank CLUB", SN["cl_r"]), r5("レストラン：TMブラッスリー", SN["tm_r"]),
    r5("オーベルジュ 企画・マネジメントフィー", SN["af_r"]),
    r5("連結 売上高", SN["rev"]),
    r5("WineBank本体（既存3部門）", SN["wb_o"]), r5("ワイナート（日本ワインEC含む）", SN["wi_o"]), r5("新WineBank CLUB", SN["cl_o"]),
    r5("TMブラッスリー", SN["tm_o"]), r5("オーベルジュ 企画・マネジメントフィー", SN["af_o"]), r5("直営シナジー（本部共通化・直輸入ワイン）", SN["syn"]),
    r5("連結 営業利益", SN["op"]), r5("当期純利益（WineBank帰属）", SN["ni"]),
    ["TM店舗数（期末）"] + [f"{V.STORES[y]:.0f}店" for y in V.YRS],
    ["CLUB有料会員（増分・期末）", "137人", "453人", "923人", "―", "―"]]
st = {(8, None): dict(fill=BEIGE, bold=True), (15, None): dict(fill=BEIGE, bold=True), (16, None): dict(bold=True)}
for i in range(1, len(rows)):
    for j in (4, 5): st.setdefault((i, j), {}).update(color=GREY)
st[(0, 4)] = st[(0, 5)] = dict(fill="8A8D99", color=WHITE, bold=True, align=PP_ALIGN.CENTER)
rh = [0.32] + [0.183] * 18
table(s, 0.30, 1.15, [2.30, 0.66, 0.66, 0.66, 0.60, 0.60], rh, rows, size=6.5, styles=st)
cx = 6.05
callout(s, cx, 1.18, 3.65, 1.12, "TMは最新の出店計画に更新",
        "六本木（2027年4月）→ 札幌（2028年10月）→ 大阪・首都圏（2029年）→ 2032年3月に9店。満年度の売上は1店4.6億円。"
        "WineBankの持分は81.3%（外部株主18.7%は残る前提）。")
callout(s, cx, 2.38, 3.65, 1.20, "ワイナート：日本ワインECで売上2倍",
        "日本ワインコンクールを通じて生産者から直接仕入れ、日本ワインECを展開（将来は輸出も視野）。"
        "ワイナート事業の売上は30/9期以降、従来想定の200%（EC粗利35%・営業利益率10%で仮置き）。")
callout(s, cx, 3.66, 3.65, 1.20, "オーベルジュ：企画・マネジメントフィー",
        "余市・軽井沢or熱海・京都or箱根の3施設。フィーは保守的に1施設1億円、開業の1年前の期（29/9期〜各1億円）に計上。"
        "開発資金は投資家に依頼するため、WineBankの投下資本・借入はなし。運営損益・分譲益は計画に含めない。")

# ───────── 4. ワインを売る事業から見た比較
s = new_slide(f"ワインを売る事業から見た比較：1店に約{CU['q']['capital']:.0f}億円 対 TMを手堅く＋メディア",
              f"TMは投下資本が約1/{CU['q']['capital']/CU['t']['capital']:.0f}で、顧客化の効果はカンテサンスの約{t['gp_c']/q['gp_c']*100:.0f}%。ワインの供給まで含めるとほぼ同水準")
pc = lambda v: f"{v*100:.1f}%".replace(".0%", "%")
rows = [["", "カンテサンス\n（1店）", "TMブラッスリー\n（9店・成熟時）", "ワイナート\n（現状）"],
    ["年間の来店・接点", f"延べ{CU['q']['visits']/1e4:.1f}万人", f"延べ{CU['t']['visits']/1e4:.0f}万人", f"読者{CU['w']['subs']:,}人＋Web送客{CU['w']['web_ref']/1e4:.1f}万件"],
    ["客単価／顧客像", "約7万円／美食の富裕層", "夜1.5万円・昼4千円\n／富裕層〜アッパーミドル", "―／ワイン愛好家（50〜60代）"],
    ["ユニーク顧客（年2回来店と仮定）", f"{q['unique']:,.0f}人", f"{t['unique']/1e4:.0f}万人", "―"],
    ["うちワイン好き・富裕層の割合", "100%", pc(CU['t']['share']), "100%"],
    ["WineBankの顧客になる割合（仮定）", pc(CU['q']['conv']), pc(CU['t']['conv']), f"読者{pc(CU['w']['conv_sub'])}・送客{pc(CU['w']['conv_web'])}"],
    ["新たなWineBank顧客（年）", f"{q['n']:.0f}人", f"{t['n']:.0f}人", f"{w['n']:.0f}人"],
    ["1人あたりのWineBank粗利（年）", f"{CU['q']['gp']:.0f}万円（大口・ファンド）", f"{CU['t']['gp']:.0f}万円（CLUB・EC・マイル）", f"{CU['w']['gp']:.0f}万円（EC・CLUB）"],
    ["① 顧客化による粗利（年）", f"{q['gp_c']/100:.2f}億円", f"{t['gp_c']/100:.2f}億円", f"{w['gp_c']/100:.2f}億円"],
    ["② ワイン供給／日本ワインECの粗利（年）", f"{q['gp_s']/100:.2f}億円", f"{t['gp_s']/100:.2f}億円", f"{w['gp_s']/100:.2f}億円（EC）"],
    ["ワインを売る事業への寄与（①＋②）", f"{qc/100:.2f}億円", f"{tc/100:.2f}億円", f"{(w['gp_c']+w['gp_s'])/100:.2f}億円"],
    ["WineBankの投下資本", f"約{CU['q']['capital']:.0f}億円", f"約{CU['t']['capital']:.1f}億円", f"約{CU['w']['capital']:.1f}億円"]]
st = {(10, None): dict(fill=BEIGE, bold=True), (11, None): dict(bold=True)}
for i in range(1, len(rows)):
    for j in (1, 2, 3): st.setdefault((i, j), {}).update(align=PP_ALIGN.CENTER)
table(s, 0.30, 1.18, [1.95, 1.25, 1.45, 1.55], [0.32, 0.215, 0.30] + [0.215] * 9, rows, size=6.3, styles=st)
chart(s, XL_CHART_TYPE.BAR_CLUSTERED, 6.65, 1.12, 3.15, 1.55, ["ワイナート", "TM（9店）", "カンテサンス"],
      [("投下資本（億円）", [CU['w']['capital'], CU['t']['capital'], CU['q']['capital']])], [NAVY], title="WineBankの投下資本（億円）", legend=False)
chart(s, XL_CHART_TYPE.BAR_CLUSTERED, 6.65, 2.70, 3.15, 1.55, ["ワイナート", "TM（9店）", "カンテサンス"],
      [("寄与（億円/年）", [(w['gp_c'] + w['gp_s']) / 100, tc / 100, qc / 100])], [COPPER], title="ワインを売る事業への寄与（億円/年）", fmt='0.00', legend=False)
tb(s, 0.30, 3.95, 6.2, 1.0,
   [[("ポイント", {"b": True, "sz": 7.4, "c": BLACK})],
    [("・カンテサンスは顧客の質が高いが、1店で延べ1.4万人。来店客は美食の富裕層で、ワインの大口顧客になるのはその一部。", {})],
    [("・TMは1人あたりは小さいが、9店で延べ約60万人。うち1割のワイン好きの1%が顧客になれば、カンテサンスの約半分を代替できる。", {})],
    [("・店舗へのワイン供給は、席数と飲料比率の高いTMの方が大きい（ワイン売上は9店で約9億円）。", {})],
    [("・ワイナートは日本ワインECの粗利が加わり、投下資本0.3億円でTMの約半分の寄与。", {})],
    [("・顧客化の割合・粗利は仮定。5枚目で、どの水準なら同等になるかを示す。", {"c": GREY})]], size=6.8, color=NAVY, space=1.15)
tb(s, 6.65, 4.30, 3.15, 0.6, "投下資本：カンテサンスは取得資金30億円（LBO15億円＋増資15億円）＋アーンアウト等で約36億円。"
   "TMは現金の増資1.5億円＋株式交付2.05億円（アピシウス株主の持分81.3%）。9店の総投資は約22億円（うち家主の分割払い12.5億円）。ワイナートのECは31/9期の粗利。", size=5.6, color=GREY, space=1.1)

# ───────── 5. 感応度と、事業そのものの利益
s = new_slide("顧客化の割合を変えると：TMはどこまでカンテサンスを代替できるか",
              "TMの顧客化率1%で約半分、2%で同等。投下資本あたりの利益は③が上回る")
CONV = [0.005, 0.01, 0.02]; GP = [5.0, 10.0, 15.0]
rows = [["TMの顧客化率＼1人あたり粗利"] + [f"{g:.0f}万円" for g in GP]]
st = {}
for i, cv in enumerate(CONV, start=1):
    r_ = [f"{cv*100:.1f}%（{t['target']*cv:.0f}人）"]
    for j, g in enumerate(GP, start=1):
        val = t["target"] * cv * g / 100
        r_.append(f"{val/100:.2f}億円（{val/q['gp_c']*100:.0f}%）")
        ratio = val / q["gp_c"]
        st[(i, j)] = dict(align=PP_ALIGN.CENTER, fill=(BEIGE if 0.4 <= ratio <= 0.6 else ("E2EFDA" if ratio > 0.6 else WHITE)),
                          bold=(cv == 0.01 and g == 10.0))
    rows.append(r_)
table(s, 0.30, 1.18, [1.85, 1.35, 1.35, 1.35], [0.26, 0.30, 0.30, 0.30], rows, size=6.8, styles=st)
tb(s, 0.30, 2.40, 5.9, 0.55,
   f"かっこ内はカンテサンスの顧客化効果（{q['gp_c']/100:.2f}億円＝ユニーク{q['unique']:,.0f}人×{CU['q']['conv']*100:.0f}%×{CU['q']['gp']:.0f}万円）に対する割合。"
   "ベージュ＝約半分（40〜60%）、緑＝それ以上。太字が4枚目の前提。", size=6.0, color=GREY, space=1.1)
rows = [["事業そのものの利益（成熟時）", "② カンテサンス", "③ TMブラッスリー9店"],
        ["営業利益（年）", f"{CU['q']['own_op']:.1f}億円", f"{CU['t']['own_op']:.1f}億円（ランレート）"],
        ["WineBankに帰属する営業利益", f"{CU['q']['own_op']*CU['q']['own_share']:.1f}億円（持分64%）", f"{CU['t']['own_op']*CU['t']['own_share']:.1f}億円（持分81%）"],
        ["＋ワインを売る事業への寄与", f"{qc/100:.1f}億円", f"{tc/100:.1f}億円"],
        ["WineBankに入る利益 計", f"{CU['q']['own_op']*CU['q']['own_share']+qc/100:.1f}億円", f"{CU['t']['own_op']*CU['t']['own_share']+tc/100:.1f}億円"],
        ["WineBankの投下資本", f"約{CU['q']['capital']:.0f}億円", f"約{CU['t']['capital']:.1f}億円（総投資22億円）"],
        ["投下資本に対する利益率", f"{(CU['q']['own_op']*CU['q']['own_share']+qc/100)/CU['q']['capital']*100:.0f}%",
         f"総投資比 {(CU['t']['own_op']*CU['t']['own_share']+tc/100)/22*100:.0f}%（投下資本比 {(CU['t']['own_op']*CU['t']['own_share']+tc/100)/CU['t']['capital']*100:.0f}%）"]]
st = {(4, None): dict(fill=BEIGE, bold=True), (6, None): dict(bold=True)}
for i in range(1, len(rows)):
    for j in (1, 2): st.setdefault((i, j), {}).update(align=PP_ALIGN.CENTER)
table(s, 0.30, 3.05, [1.95, 1.90, 2.30], [0.24] + [0.22] * 6, rows, size=6.6, styles=st)
callout(s, 6.40, 1.18, 3.30, 1.75, "結論（仮説の確認）",
        "TMのワイン好き層の1%が顧客になれば、カンテサンスの顧客化効果の約半分を代替できる。"
        "2%まで上がれば同等（1人15万円なら約1.4%で同等）。店舗へのワイン供給を含めると、TMはすでにほぼ同水準。")
callout(s, 6.40, 3.02, 3.30, 1.85, "36億円の価値をどう見るか",
        "カンテサンスの約36億円は、主に三つ星1店の利益（年5.6億円）を買う投資で、ワインを売る事業への効果は年0.7億円程度。"
        "利益の大きさでは②が上だが、借入15億円・保証・シェフ個人への依存を伴う。TMは投下資本が小さく、店を増やすほど顧客の母数が増える。")

# ───────── 6. ワイナート（別軸）
s = new_slide("別軸：ワイナートでワイン好きに直接届く", "美食の顧客を1店で買うより、ワイン好きが集まるメディアを広げる方が、WineBankの顧客づくりには近道")
rows = [["", "現状（承継時）", "3年後の目標（案）"],
        ["季刊誌", "6,000部（返本約3,000部）", "部数は維持、定期購読を伸ばす"],
        ["定期購読者（50〜60代のワイン愛好家）", "約1,100人", "2,000人"],
        ["Webメディア", "60記事・月4万PV", "月20万PV"],
        ["WineBankへの送客", "月2,400件", "月12,000件"],
        ["WineBankの新規顧客（年）", f"{w['n']:.0f}人", f"{2000*CU['w']['conv_sub'] + 12000*12*CU['w']['conv_web']:.0f}人"],
        ["読者からのWineBank粗利（年）", f"{w['gp_c']/100:.2f}億円", f"{(2000*CU['w']['conv_sub'] + 12000*12*CU['w']['conv_web'])*CU['w']['gp']/1e4:.2f}億円"],
        ["日本ワインEC 売上／粗利", "―", f"{V.WEC_R[2031]/100:.2f}億円／{V.WEC_GP[2031]/100:.2f}億円（31/9期）"],
        ["ワイナート事業の売上", f"従来想定 {V.WIN_BASE[2031]/100:.2f}億円（31/9期）", f"{SN['wi_r'][4]/100:.2f}億円（従来想定の200%）"],
        ["ワイナート事業の営業利益", "▲1,080万円（1年目）", f"±0（2年目）→ {SN['wi_o'][4]/100:.2f}億円（31/9期）"]]
st = {(6, None): dict(fill=BEIGE, bold=True), (8, None): dict(fill=BEIGE, bold=True)}
for i in range(1, len(rows)):
    for j in (1, 2): st.setdefault((i, j), {}).update(align=PP_ALIGN.CENTER)
table(s, 0.30, 1.15, [2.10, 1.95, 2.05], [0.24] + [0.215] * 9, rows, size=6.6, styles=st)
tb(s, 0.30, 3.40, 6.0, 1.45,
   [[("ワイナートを広げる打ち手", {"b": True, "sz": 7.4, "c": BLACK})],
    [("・日本ワインEC：日本ワインコンクール（2027年下期）を通じて生産者から直接仕入れ。将来は輸出も視野に。", {})],
    [("・年間広告契約、頒布会（2028年）、ワイナリーツアー（2028年）。売上は3〜5年で従来想定の200%が最低ライン。", {})],
    [("・読者をCLUB・ワインマイル・セラーに案内し、TM・CLUB提携店での体験につなげる。", {})],
    [("・リスク：広告の約7割が既存顧客。3割減ると営業利益▲700万円。新規事業で分散する。", {"c": GREY})]], size=6.8, color=NAVY, space=1.2)
callout(s, 6.45, 1.18, 3.25, 1.70, "なぜ「別軸」で必要か",
        "カンテサンス・TMの顧客は「食べに来る人」。ワイナートの読者は最初から「ワインにお金を使う人」で、"
        "WineBankのファンド・セラー・ECに最も近い。投下資本は約0.3億円と小さい。")
callout(s, 6.45, 2.96, 3.25, 1.85, "カンテサンスとも同時並行できた施策",
        "ワイナートと日本ワインECは、カンテサンスの取得とも同時に進められた「別軸」の打ち手。"
        "店舗の選択（②か③か）に関係なく、ワイン好きに届くメディアは持つべきもので、③ではTM・アピシウス・CLUBの店舗と組み合わせて顧客の流れを自社でつくる。")
tb(s, 0.30, 4.90, 9.4, 0.3, "3年後の目標は案（Web送客の0.5%・読者の5%がWineBankの顧客になり、1人あたり年5万円の粗利と仮定）。日本ワインECは粗利35%・営業利益率10%で仮置き。", size=5.8, color=GREY)

# ───────── 7. リターンとリスク
p31 = V.P[2031]
def scen(ni): return V.rnd(V.RAISE, ni)
SC = [("上振れ", "TMの店舗利益率を改善（直輸入ワイン・CLUB送客）、出店を前倒し（営業利益＋1.5億円）", scen(p31["ni"] + 150 * (1 - V.TAX))),
      ("基本", "計画どおり（TM 9店、CLUB 923人、日本ワインEC、オーベルジュのフィー3施設）", scen(p31["ni"])),
      ("下振れ", "1号店の席効率・回転が想定を下回り、出店を年1店に抑制（営業利益▲1.5億円）", scen(p31["ni"] - 150 * (1 - V.TAX))),
      ("TM撤退", "1号店の実績で出店を止める（オーベルジュのフィーもなし）。WineBank本体＋CLUB＋ワイナートのみ",
       scen((p31["wb_o"] + p31["cl_o"] + p31["wi_o"] - C.WB_NONOP[2031]) * (1 - V.TAX)))]
s = new_slide("投資家様から見たリターンとリスク（②カンテサンス案 対 ③新計画）",
              f"③は時価総額・投資倍率（{N5['mult']:.1f}倍）とも②にやや届かないが、借入・属人性・集中のリスクを外す")
rows = [["シナリオ（③）", "前提", "時価総額\nPER20倍", "投資\n倍率", "IRR\n4.5年"]]
for n_, d_, r_ in SC:
    rows.append([n_, d_, f"{r_['mc']:.0f}億円", f"{r_['mult']:.1f}倍", f"{r_['irr']*100:.0f}%"])
rows.append(["参考：② 基本", "カンテサンス案（5億円調達、11/15シンプル版）", f"{A5['mc']:.0f}億円", f"{A5['mult']:.1f}倍", f"{A5['irr']*100:.0f}%"])
st = {(2, None): dict(fill=BEIGE, bold=True), (5, None): dict(color=GREY)}
for i in range(1, 6):
    st.setdefault((i, 1), {}).update(align=PP_ALIGN.LEFT, size=6.2)
    for j in (2, 3, 4): st.setdefault((i, j), {}).update(align=PP_ALIGN.CENTER)
table(s, 0.30, 1.18, [1.05, 2.70, 0.70, 0.55, 0.55], [0.32] + [0.36] * 5, rows, size=6.7, styles=st)
rk = [["リスク", "② カンテサンス", "③ 新計画"],
      ["人への依存", "高い（岸田シェフ＝三つ星）", "低い（標準化した業態）"],
      ["借入・保証", "LBO15億円・連帯保証", "なし（オーベルジュは投資家資金）"],
      ["投下資本", "約36億円を一度に", "現金1.5億円＋株式交付"],
      ["集中", "1店", "9店に分散"],
      ["実行", "低い（既存の店）", "高い（未開業・出店）"],
      ["期限・条件", "12月末決済・条件の変更", "自社で時期を調整できる"],
      ["契約", "株主間契約・アーンアウト", "ブランド契約5年（延長交渉）"]]
st = {(i, 0): dict(bold=True) for i in range(1, len(rk))}
for i in range(1, len(rk)):
    st[(i, 1)] = dict(align=PP_ALIGN.CENTER); st[(i, 2)] = dict(align=PP_ALIGN.CENTER, fill=BEIGE)
table(s, 6.05, 1.18, [0.95, 1.40, 1.35], [0.26] + [0.29] * 7, rk, size=6.5, styles=st)
tb(s, 0.30, 3.50, 5.6, 1.35,
   [[("下値の支えと、残る課題", {"b": True, "sz": 7.4, "c": BLACK})],
    [("・TMを止めてもWineBank本体は3か年予算どおりの成長を見込む。ワイン在庫の含み益 約6.4億円。", {})],
    [("・出店は1号店（2027年4月）の実績を見て判断する段階制。家主の分割払いで初期の現金を抑える。", {})],
    [(f"・現金の増資は1.5億円に絞る。基本ケースのIRRは約{N5['irr']*100:.0f}%で、VCの目安（25%前後）にやや届かない。", {})],
    [("・上値：オーベルジュのフィー（4施設目以降）、日本ワインECの輸出、大手金融機関とのワインファンド。", {})]], size=6.8, color=NAVY, space=1.15)
tb(s, 6.05, 3.62, 3.70, 1.2, f"③の投資家持分 {N5['own']*100:.1f}%（現金1.5億円÷ポスト{N5['post']:.1f}億円、株式交付{V.XCH_SH}株を含む）。IRRは保有4.5年。②は5億円調達。②はシェフの後継が決まるまでの3年間、星の維持が最大の論点。",
   size=6.0, color=GREY, space=1.1)

# ───────── 8. 総括：実現の蓋然性
s = new_slide("総括：実現の蓋然性はどちらが高いか（②カンテサンス案 対 ③新計画）",
              "③は資金・人・仕組み・不動産のいずれでも当社がコントロールでき、実現の蓋然性が高い", band_size=12)
rows = [["観点", "② カンテサンス案", "③ 新計画（TM＋ワイナート＋CLUB）"],
        ["同時並行できたこと", "ワイナート・日本ワインEC・新CLUB・WineTechは、②でも並行できた「別軸」", "同じ施策を、③では店舗と組み合わせて主軸に据える"],
        ["社内リソース", "M&A・LBO・PMIに経営陣の時間が集中し、TM・オーベルジュとの両立は難しい", "現金の増資1.5億円・借入なし。今の体制のまま段階的に進められる"],
        ["事業を伸ばす担い手", "成長の柱はスイーツ（ガトー・オ・コンテの拡大、一品スイーツ店）。中野は未経験で、経験者は宇佐美", "属人性が低く、標準店・本部の仕組みで業績を伸ばせる"],
        ["成功のカギ", "岸田シェフの関与（3年）と後継者、三つ星の維持", "良い物件を見つけること"],
        ["立地", "目的来店型で、場所にはこだわらない", "目的来店に加えて一般客も多く、アクセスと立地はブランディング上も重要"],
        ["不動産", "―", "オーベルジュは不動産の企画力が鍵。中野はトランプタワー・ワイキキ（ギネスブックに載る販売）で経験済み"],
        ["資金とリスク", f"約{CU['q']['capital']:.0f}億円・借入15億円・連帯保証・12月末の決済", "現金1.5億円＋株式交付2.05億円・借入なし・オーベルジュの開発資金は投資家"]]
st = {(i, 0): dict(bold=True) for i in range(1, len(rows))}
for i in range(1, len(rows)):
    st[(i, 1)] = dict(align=PP_ALIGN.LEFT); st[(i, 2)] = dict(align=PP_ALIGN.LEFT, fill=BEIGE)
st[(0, 2)] = dict(fill=COPPER, color=WHITE, bold=True, align=PP_ALIGN.CENTER)
table(s, 0.30, 1.18, [1.20, 2.45, 2.55], [0.26] + [0.44] * 7, rows, size=6.5, styles=st)
callout(s, 6.65, 1.18, 3.05, 2.30, "結論：③の方が実現の蓋然性が高い",
        "②は利益の大きさで勝るが、資金（借入・期限）、人（シェフとスイーツの専門性）、相手方の条件という、"
        "当社がコントロールしにくい要素に左右される。③は、不動産・ワイン・メディアという当社が経験を持つ領域と仕組みで伸ばす事業で、"
        "カギは物件選び。1号店の実績を見て出店を判断でき、うまくいかなくても損失は限られる。")
callout(s, 6.65, 3.56, 3.05, 1.30, "次の一手",
        "① 六本木1号店（2027年4月）の立上げ、② 2号店以降の物件の候補づくり、③ ブランド契約の延長と日本での独占、"
        "④ オーベルジュの投資家、⑤ ワイナートの承継（2027年3月）と日本ワインEC。")
tb(s, 0.30, 4.62, 6.2, 0.3, "②の利益（31/9期 営業利益11.3億円）は③（6.3億円）より大きい。蓋然性で③を選び、上値はTMの出店・オーベルジュ・日本ワインEC・ワインファンドで積み上げる。",
   size=6.2, color=GREY, space=1.1)
s.notes_slide.notes_text_frame.text = "2026/11/29 総括。蓋然性の比較。"

lst = pr.slides._sldIdLst
for el in list(lst)[:N_ORIG]:
    pr.part.drop_rel(el.get(R + "id")); lst.remove(el)
pr.save(OUT); print("saved", OUT, len(pr.slides))

# ───────── Excel（顧客化の試算は数式で、仮定を変えると再計算）
wb = openpyxl.Workbook(); B = Font(bold=True); HF = PatternFill("solid", fgColor="DDE4EE")
BL = Font(color="0000FF"); YF = PatternFill("solid", fgColor="FFF2CC")
ws = wb.active; ws.title = "3案比較_推移"
ws.append(["3案比較（億円、WineBank決算期）2026/11/29更新"]); ws["A1"].font = Font(bold=True, size=12)
ws.append(["案・項目"] + YL)
for c in ws[2]: c.font = B; c.fill = HF
for name, d in (("①現状", S0), ("②カンテサンス案（11/15シンプル版・12か月プロフォーマ・5億円調達）", SA), ("③新計画（TMブラッスリー9店＋ワイナート＋CLUB）", SN)):
    for lab, k in (("売上高", "rev"), ("営業利益", "op"), ("純利益（帰属）", "ni")):
        ws.append([f"{name} {lab}"] + [round(v / 100, 2) for v in d[k]])
ws.append([]); ws.append(["バリュエーション", "①現状", "②カンテサンス 5億", "②カンテサンス 10億", "③新計画 現金1.5億＋株式交付2.05億"])
for c in ws[ws.max_row]: c.font = B; c.fill = HF
for lab, vals in (("1株価格（万円）", [45, 57, 57, V.PX]), ("プレ", [26.1, 33.0, 33.0, round(V.PRE, 1)]),
                  ("ポスト", ["", round(A5["post"], 1), round(A10["post"], 1), round(N5["post"], 1)]),
                  ("時価総額（PER20）", [round(mc0, 1), round(A5["mc"], 1), round(A10["mc"], 1), round(N5["mc"], 1)]),
                  ("投資倍率", ["", round(A5["mult"], 2), round(A10["mult"], 2), round(N5["mult"], 2)]),
                  ("IRR（4.5年）", ["", round(A5["irr"], 3), round(A10["irr"], 3), round(N5["irr"], 3)])):
    ws.append([lab] + vals)
ws.column_dimensions["A"].width = 60
for col in "BCDEF": ws.column_dimensions[col].width = 16

w2 = wb.create_sheet("新計画_5か年")
w2.append(["新計画 事業別（百万円）"]); w2["A1"].font = Font(bold=True, size=12)
w2.append(["項目"] + YL)
for c in w2[2]: c.font = B; c.fill = HF
for lab, vals in (("ワイン販売（EC・卸）", EC), ("WineTech（私募含む）", TECH), ("その他", OTH), ("ワイナート 売上", SN["wi_r"]),
                  ("新CLUB 売上", SN["cl_r"]), ("TMブラッスリー 売上", SN["tm_r"]), ("連結 売上高", SN["rev"]),
                  ("WineBank本体 営業利益", SN["wb_o"]), ("ワイナート 営業利益", SN["wi_o"]), ("新CLUB 営業利益", SN["cl_o"]),
                  ("TMブラッスリー 営業利益", SN["tm_o"]), ("直営シナジー", SN["syn"]), ("連結 営業利益", SN["op"]),
                  ("経常利益（家主分割の金利3%控除後）", SN["pre"]), ("当期純利益（WineBank帰属）", SN["ni"]), ("うち少数株主（TM外部株主18.7%）", SN["nci"])):
    w2.append([lab] + [round(v, 1) for v in vals])
w2.append(["うち 日本ワインEC 売上"] + [round(V.WEC_R[y], 1) for y in V.YRS])
w2.append(["オーベルジュ 企画・マネジメントフィー（1施設1億円、開業1年前の期）"] + [round(V.AF_R[y], 1) for y in V.YRS])
w2.append(["TM店舗数（期末）"] + [V.STORES[y] for y in V.YRS])
w2.append(["参考：オーベルジュ 運営売上（ベース外）"] + [round(V.AB_R[y], 1) for y in V.YRS])
w2.append(["参考：オーベルジュ 分譲損益（ベース外・一時）"] + [round(V.AB_G[y], 1) for y in V.YRS])
w2.column_dimensions["A"].width = 44

w3 = wb.create_sheet("顧客化の試算")
w3.append(["ワインを売る事業から見た比較（青字＝仮定。変えると再計算）"]); w3["A1"].font = Font(bold=True, size=12)
w3.append(["項目", "カンテサンス", "TMブラッスリー9店", "単位・備考"])
for c in w3[2]: c.font = B; c.fill = HF
inp = [("年間の延べ来店", CU["q"]["visits"], round(CU["t"]["visits"]), "人。TM＝9店×4.6億円÷平均客単価6,800円（夜1.5万円・昼4千円・カフェ・テラスの加重平均）"),
       ("1人あたりの年間来店回数", CU["q"]["rpt"], CU["t"]["rpt"], "回"),
       ("ワイン好き・富裕層の割合", CU["q"]["share"], CU["t"]["share"], ""),
       ("WineBankの顧客になる割合", CU["q"]["conv"], CU["t"]["conv"], ""),
       ("1人あたりのWineBank粗利（年）", CU["q"]["gp"], CU["t"]["gp"], "万円"),
       ("店舗の売上", CU["q"]["sales"], CU["t"]["sales"], "百万円"),
       ("飲料比率", CU["q"]["bev"], CU["t"]["bev"], ""),
       ("飲料のうちワイン", CU["q"]["wine"], CU["t"]["wine"], ""),
       ("ワインの原価率", CU["q"]["cost"], CU["t"]["cost"], ""),
       ("WineBankの供給マージン", CU["q"]["margin"], CU["t"]["margin"], ""),
       ("WineBankの投下資本", CU["q"]["capital"], CU["t"]["capital"], "億円")]
for lab, a, b, note in inp:
    w3.append([lab, a, b, note])
    for col in (2, 3):
        c = w3.cell(w3.max_row, col); c.font = BL; c.fill = YF
w3.append([])
f = [("ユニーク顧客", "={c}3/{c}4", "人"), ("ワイン好き・富裕層", "={c}15*{c}5", "人"), ("新たなWineBank顧客", "={c}16*{c}6", "人"),
     ("① 顧客化による粗利", "={c}17*{c}7/100", "百万円"), ("② ワイン供給の粗利", "={c}8*{c}9*{c}10*{c}11*{c}12", "百万円"),
     ("ワインを売る事業への寄与", "={c}18+{c}19", "百万円"), ("投下資本1億円あたり", "={c}20/{c}13", "百万円")]
for lab, fx, unit in f:
    w3.append([lab, fx.format(c="B"), fx.format(c="C"), unit]); w3.cell(w3.max_row, 1).font = B
w3.append(["TMの顧客化効果 ÷ カンテサンス", None, "=C18/B18", ""])
w3.column_dimensions["A"].width = 34; w3.column_dimensions["B"].width = 16; w3.column_dimensions["C"].width = 18; w3.column_dimensions["D"].width = 44
wb.save(XLS); print("saved", XLS)
