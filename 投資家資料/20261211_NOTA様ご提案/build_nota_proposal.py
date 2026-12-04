# -*- coding: utf-8 -*-
"""NOT A HOTEL様 ご提案資料（2026/12/11 先方本社でのミーティング用）
濱渦様へのメッセージ（12/2、岡田さんがマージして送付）と、シナジーの整理（NOTA資本業務提携_子会社化の検討_20261130.md）を合体。
12/4：各シナジーに数字の根拠と目指す売上（提携1〜3年目）を追加し、12/2送付の財務資料3枚（中野さん修正版）を参考資料として末尾に結合。
価格・スキームの詳細は載せない。話す要点はスピーカーノート。
使い方: python3 build_nota_proposal.py <会社案内テンプレートpptx> <財務資料pptx> <出力pptx>"""
import os, sys, copy
from lxml import etree
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SIMPLE = os.path.join(HERE, "..", "20261115_シンプル版_WineBank＋カンテサンス")
TPL, FIN, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
src = open(os.path.join(SIMPLE, "build_slides_simple.py"), encoding="utf-8").read()
argv0 = sys.argv; sys.argv = ["x", TPL, os.path.join(SIMPLE, "model_simple.json"), OUT]
exec(src[:src.index("\nNY = 5")]); sys.argv = argv0

IMG = os.path.join(HERE, "img")
DARK = "1E2228"


def pic(sl, name, x, y, w, h):
    """画像を枠いっぱいにトリミングして配置（縦横比は保つ）。"""
    path = os.path.join(IMG, name)
    iw, ih = Image.open(path).size
    p = sl.shapes.add_picture(path, I(x), I(y), I(w), I(h))
    r_img, r_box = iw / ih, w / h
    if r_img > r_box:
        c = (1 - r_box / r_img) / 2; p.crop_left = p.crop_right = c
    else:
        c = (1 - r_img / r_box) / 2; p.crop_top = p.crop_bottom = c
    return p


def shade(sl, x, y, w, h, color=DARK, alpha=55):
    """半透明の重ね（写真の上に文字を置くため）。alpha＝不透明度%。"""
    sp = rect(sl, x, y, w, h, fill=color)
    clr = sp._element.find(".//" + A + "srgbClr")
    etree.SubElement(clr, A + "alpha", val=str(alpha * 1000))
    return sp


def blank():
    s = pr.slides.add_slide(BLANK)
    for ph in list(s.placeholders):
        ph._element.getparent().remove(ph._element)
    return s


def numdot(sl, x, y, n, d=0.42, fill=COPPER, size=14):
    c = rect(sl, x, y, d, d, fill=fill, shape=MSO_SHAPE.OVAL)
    boxtext(c, str(n), size=size, bold=True, color=WHITE)
    return c


def notes(sl, text):
    sl.notes_slide.notes_text_frame.text = text


# ═══ 1. 表紙 ═══
s = blank()
pic(s, "bottles_hero.jpg", 0, 0, 10, 5.625)
shade(s, 0, 0, 10, 5.625, alpha=62)
tb(s, 0.7, 1.05, 8.6, 0.3, "NOT A HOTEL × WineBank", size=14, bold=True, color=SAND)
tb(s, 0.7, 1.55, 8.6, 1.3, "食とワインの資産性で、\nともに業界のトップへ", size=32, bold=True, color=WHITE, space=1.1)
tb(s, 0.7, 3.10, 8.6, 0.4, "所有する歓びを、食とワインで深めるパートナーシップのご提案", size=14, color=WHITE)
tb(s, 0.7, 4.45, 8.6, 0.6, "2026年12月11日\n株式会社WineBank　代表取締役　中野 邦人", size=11, color=SAND, space=1.2)
notes(s, "本日はお時間をいただき、ありがとうございます。数字の目線感はお送りしたとおりで、今日はそれ以上に、なぜNOT A HOTEL様なのか、一緒に何を作りたいのかをお話しさせてください。")

# ═══ 2. はじめに ═══
s = blank()
pic(s, "nakano.jpg", 0, 0, 3.6, 5.625)
tb(s, 4.1, 0.55, 5.4, 0.3, "はじめに", size=12, bold=True, color=COPPER)
tb(s, 4.1, 0.95, 5.5, 1.1, "一緒にワイン業界のトップを\n目指せるパートナーは、どこか", size=22, bold=True, color=NAVY, space=1.15)
tb(s, 4.1, 2.30, 5.4, 2.4,
   [[("毎年、トップクラスのワイン愛好家の方々からM&Aのご提案をいただいてきました。それでも、シナジーがなく、ワイン業界でトップになれるイメージが湧かず、お断りしてきました。", {})],
    [("", {"sz": 6})],
    [("では、どこであれば一緒にトップを目指せるのか。真剣に考えたときに思い浮かんだのが、勉強会と会食でご一緒した濱渦さんでした。", {})],
    [("", {"sz": 6})],
    [("まだ日本に根付いていない「食とワインの資産性」に、イノベーティブに、親和性の高いお客様とともに取り組めるのは、NOT A HOTEL様だと考えています。", {"b": True})]],
   size=11.5, color=BLACK, space=1.3)
tb(s, 4.1, 4.95, 5.4, 0.3, "株式会社WineBank　代表取締役　中野 邦人", size=10, color=GREY)
notes(s, "（メッセージでお伝えした想いを、自分の言葉で）なぜ今まで断ってきたのか、なぜ濱渦さんなのか。勉強会・会食で感じたこと（所有の体験をつくる姿勢、オーナー様との距離の近さ）を具体的に。")

# ═══ 3. 同じ方向 ═══
s = new_slide("私たちが同じ方向を向いている理由", "「所有することそのものを楽しむ」という価値観を、私たちは共有しています", band_size=12.5)
for k, (name, sub, items, fill, tcol) in enumerate([
        ("NOT A HOTEL", "家を所有する歓び",
         ["好きな場所に、自分の家を持つ", "使わない日はホテルとして運用", "オーナー様の輪が広がる"], NAVY2, WHITE),
        ("WineBank", "ワインを所有する歓び",
         ["好きなワインを、資産として持つ", "預けて、飲む・贈る・売る", "会員とワイン会の輪が広がる"], COPPER, WHITE)]):
    x = 0.55 + k * 5.15
    card = rect(s, x, 1.40, 3.75, 2.75, fill=CARD)
    head = rect(s, x, 1.40, 3.75, 0.75, fill=fill)
    boxtext(head, [[(name, {"sz": 16, "b": True})], [(sub, {"sz": 11})]], color=tcol)
    tb(s, x + 0.30, 2.40, 3.2, 1.6, [[("・" + t, {})] for t in items], size=12, color=NAVY, space=1.45)
c = rect(s, 4.38, 2.15, 1.25, 1.25, fill=WHITE, line=COPPER, lw=1.5, shape=MSO_SHAPE.OVAL)
boxtext(c, [[("所有する", {"sz": 11, "b": True})], [("歓び", {"sz": 11, "b": True})]], color=NAVY)
tb(s, 0.55, 4.45, 8.9, 0.7, [[("この先にあるのは、まだ日本に根付いていない ", {}), ("「食とワインの資産性」", {"b": True, "c": COPPER}),
                               ("。家とワイン、二つの「所有」を重ねることで、オーナー様の体験はもっと深くなると考えています。", {})]],
   size=12, color=NAVY, space=1.3)
notes(s, "NOT A HOTELの『家を所有し、使わない日はホテルに』と、WineBankの『ワインを所有し、預けて、飲む・贈る・売る』は同じ発想。どちらも所有の歓びとコミュニティが核。")

# ═══ 4. WineBankのいま ═══
s = new_slide("WineBankのいま", "ワインの仕入れから、知る・飲む・預ける・売るまでを、一社で手がけています", band_size=12.5)
for k, (img, cap) in enumerate([("cellar_shop.jpg", "1970年創業の酒販店から"), ("cellar_lit.jpg", "ワインの保管・資産としての運用"),
                                 ("thierry_marx.jpg", "ティエリーマルクス"), ("winart.jpg", "ワイン専門誌『ワイナート』")]):
    x = 0.55 + k * 2.27
    pic(s, img, x, 1.32, 2.12, 1.45)
    tb(s, x, 2.84, 2.12, 0.25, cap, size=10, bold=True, color=NAVY, align=PP_ALIGN.CENTER)
FLOW = [("仕入れ", "インポーター・\n直輸入"), ("知る・読む", "ワイナート"), ("消費・飲む", "アピシウス・\nティエリーマルクス・CLUB"), ("保管・投資", "WineTech・\nオークション")]
for k, (h_, b_) in enumerate(FLOW):
    x = 0.55 + k * 2.27
    bx = rect(s, x, 3.30, 2.12, 1.10, fill=NAVY2 if k < 3 else COPPER, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    boxtext(bx, [[(h_, {"sz": 13, "b": True})], [(b_, {"sz": 10})]], color=WHITE, space=1.15)
    if k < 3:
        tb(s, x + 2.12, 3.62, 0.15, 0.4, "⇔" if k == 2 else "▶", size=10, bold=True, color=COPPER, align=PP_ALIGN.CENTER)
tb(s, 0.55, 4.60, 8.9, 0.6, [[("ワイン在庫（管理を含む）", {}), ("約30億円", {"b": True, "c": COPPER, "sz": 14}),
                               ("。銀座のグランメゾン「アピシウス」、パリでミシュラン累計7つ星のシェフ「ティエリーマルクス」とともに、ワインを「飲む場」と「預ける場」の両方を持っています。", {})]],
   size=11, color=NAVY, space=1.25)
notes(s, "1970年に札幌で創業した酒販店を2020年に承継。ワインの保管・管理（クラウドカーヴ）、私募ファンド、オークションまで。アピシウスは銀座・創業41年。ティエリーマルクスのブラッスリーを2027年に東京で開業予定。ワイナートは25年以上続くワイン専門誌。")


# ═══ 数字の前提（提携1〜3年目。WineBankの売上、百万円） ═══
# NOT A HOTELの数値：2026年11月の目論見書（2026年9月末：オーナー1,357名、10拠点48物件、累計契約高939億円＝1人あたり約6,900万円、
# 新規契約の43.7%が買い増し・紹介。運営事業の付帯売上は2026年4〜9月で3.3億円＝年換算約6.6億円）
OWNERS, PER_OWNER = 1357, 6900
YR = ["1年目", "2年目", "3年目"]
# ① 体験
S1 = [("オーナー様向けワイン会", "1回20名×5万円＝100万円", [6, 18, 36], 1.00, "回"),
      ("シェフのプライベートダイニング", "1回8名×10万円（料理・ワイン）＝80万円", [6, 20, 40], 0.80, "回"),
      ("拠点・クラブハウスのセラー", "1拠点 年300万円（選定・補充・運営）", [2, 6, 10], 3.00, "拠点")]
# ② 所有（利用オーナー数＝オーナー様の3%→6%→10%）
USERS = [40, 80, 140]
FUND_N = [0, 5, 15]
S2 = [("ワインのご購入", "1人 年100万円（契約高約6,900万円の1.5%）", USERS, 1.00, "名"),
      ("ワインファンド（私募）へのご参加", "1人1,000万円", FUND_N, 10.0, "名")]
AZUKARI = [u * 3.0 for u in USERS]          # 預かり資産の残高（1人300万円）
# ③ 共同開発（1拠点の試算）
ROOMS, OCC, GUESTS, SPEND = 10, 0.60, 2, 5.5  # 室・稼働率・1室の人数・夕朝食とワイン（万円/人）
FB = ROOMS * 365 * OCC * GUESTS * SPEND / 100  # 百万円/年
WINE_SHARE = 1 / 3                            # レストラン売上のうちワイン
FEE = [0, 0, 100]                             # 企画・監修フィー（開業前年度に1拠点1億円）
# ④ コミュニティ
CLUB_N = [50, 120, 200]; CLUB_FEE = 0.07      # 1人 年約7万円（新CLUBモデルの1人あたり売上）
EVENTS_PPL = [n * 20 for n in S1[0][2]]       # ワイン会の延べ参加者
REFER = 3                                     # 3年目にワイン会から生まれる買い増し・ご紹介（件/年）

def amt(rows):
    return [[n * unit for n in ns] for _, _, ns, unit, _ in rows]
R1 = [sum(c) for c in zip(*amt(S1))]
R2 = [sum(c) for c in zip(*amt(S2))]
R3 = FEE
R4 = [n * CLUB_FEE for n in CLUB_N]
TOT = [a + b + c + d for a, b, c, d in zip(R1, R2, R3, R4)]
GP = [r1 * 0.30 + w * 0.20 + f * 0.20 + fee * 0.90 + r4 * 0.50
      for r1, (w, f), fee, r4 in zip(R1, zip(*amt(S2)), R3, R4)]


def f0(v):
    return f"{v:,.0f}" if v else "―"


def okuj(v):
    return f"約{v / 100:.1f}億円"


def numtable(s, x, y, rows, total, w_name=1.85, w_basis=2.55, w_yr=0.72, rh=0.27, size=8.5, unit_note=True):
    """施策｜前提（根拠）｜1〜3年目（数量・売上）。rows: (施策, 前提, 数量, 単価, 単位)"""
    hdr = ["施策", "前提（根拠）"] + YR
    body = []
    for name, basis, ns, unit, u in rows:
        body.append([name, basis] + [f"{n:,}{u}\n{f0(n * unit)}" if n else "―" for n in ns])
    body.append(["合計（売上）", ""] + [f0(v) for v in total])
    rr = [hdr] + body
    st = {(len(rr) - 1, None): dict(fill=BEIGE, bold=True), (len(rr) - 1, 0): dict(fill=BEIGE, bold=True)}
    for i in range(1, len(rr) - 1):
        st[(i, 1)] = dict(align=PP_ALIGN.LEFT, color=GREY, size=size - 0.5)
        st[(i, 0)] = dict(bold=True)
    hs = [rh] + [rh * 1.38] * len(rows) + [rh]
    table(s, x, y, [w_name, w_basis, w_yr, w_yr, w_yr], hs, rr, size=size, styles=st)
    return y + sum(hs)


def target(s, x, y, w, h, label, value, sub=None):
    bx = rect(s, x, y, w, h, fill=NAVY2)
    parts = [[(label, {"sz": 9.5})], [(value, {"sz": 17, "b": True, "c": SAND})]]
    if sub:
        parts.append([(sub, {"sz": 8.5})])
    boxtext(bx, parts, color=WHITE, space=1.15)


def merit(s, x, y, w, h, text):
    rect(s, x, y, w, h, fill=BEIGE)
    rect(s, x, y, 0.06, h, fill=COPPER)
    tb(s, x + 0.18, y + 0.06, w - 0.28, h - 0.1, text, size=9.5, color=NAVY, anchor=MSO_ANCHOR.MIDDLE, space=1.25)


def src(s, text):
    tb(s, 0.30, 5.03, 9.4, 0.22, text, size=7, color=GREY)


SRC = "NOT A HOTELの数値は2026年11月の目論見書（2026年9月末）より。1〜3年目は提携開始からの年数（2027〜2029年を想定）。当社の試算で、条件はご相談。"

# ═══ 5. 4つのシナジー ═══
s = new_slide("NOT A HOTEL様と一緒に作りたいもの", "4つのシナジーで、オーナー様の「所有する歓び」を食とワインで深めます", band_size=12.5)
SYN = [("オーナー様の体験に\n「食とワイン」を加える", "拠点・クラブハウスのワインセラー、ワイン会、シェフによるプライベートダイニング", R1[2], "ワイン会36回・10拠点"),
       ("ワインを「所有する」\n楽しみを共有する", "購入したワインを最適な環境で預かり、飲む・贈る・売るまでをお手伝い", R2[2], f"オーナー様{USERS[2]}名（1割）"),
       ("ワインと食を目的に訪れる\n拠点の共同開発", "NOT A HOTEL様の仕組みと、ティエリーマルクスの料理・WineBankのワインを掛け合わせる", R3[2], f"1拠点 開業後 年{FB / 100:.1f}億円"),
       ("会員・コミュニティの\nつながりを広げる", "オーナー様のコミュニティと、WineBank CLUB・ワインマイル・ワインイベントをつなぐ", R4[2], f"ワイン会 延べ{EVENTS_PPL[2]:,}名")]
for k, (h_, b_, v3, kpi) in enumerate(SYN):
    x = 0.55 + (k % 2) * 4.55; y = 1.30 + (k // 2) * 1.80
    rect(s, x, y, 4.35, 1.65, fill=CARD)
    numdot(s, x + 0.22, y + 0.22, k + 1, d=0.50, size=17)
    tb(s, x + 0.90, y + 0.18, 2.20, 0.62, h_, size=12, bold=True, color=NAVY, space=1.12)
    tb(s, x + 0.90, y + 0.86, 2.20, 0.72, b_, size=9, color=GREY, space=1.25)
    kb = rect(s, x + 3.20, y + 0.18, 1.00, 1.30, fill=WHITE, line=SAND, lw=0.75)
    boxtext(kb, [[("3年目", {"sz": 8, "c": GREY})], [(f"{v3 / 100:.1f}", {"sz": 18, "b": True, "c": COPPER})],
                 [("億円", {"sz": 8, "c": GREY})], [(kpi, {"sz": 7, "c": NAVY})]], space=1.05)
tb(s, 0.55, 4.95, 8.9, 0.3, [[("3年目に、当社の売上で", {}), (f"約{TOT[2] / 100:.0f}億円", {"b": True, "c": COPPER, "sz": 12}),
                              ("（粗利 約" + f"{GP[2] / 100:.1f}" + "億円）を目指します。数字の根拠は次のページから。", {})]],
   size=10.5, color=NAVY)
notes(s, "4つのシナジーの全体像。それぞれ3年目に当社の売上でどれくらいを目指すか。①②④はオーナー様1,357名・10拠点という今の規模だけで試算（拠点・オーナー様の増加は含めていない）。③のフィーは開業前年度に1拠点1億円。")

# ═══ 6. シナジー① ═══
s = new_slide("シナジー①　オーナー様の体験に「食とワイン」を加える", "滞在の価値を、食とワインで一段高めます", band_size=12.5)
pic(s, "tm_dish.jpg", 0, 1.10, 2.45, 3.88)
ITEMS = [("拠点のワインセラー", "拠点・クラブハウスに、土地と建築に合わせたワインを選定・運営"),
         ("オーナー様のワイン会", "生産者を招いたメーカーズディナー、希少ワインの試飲"),
         ("プライベートダイニング", "ティエリーマルクス・アピシウスのシェフが、拠点で一夜限りの食卓を")]
for k, (h_, b_) in enumerate(ITEMS):
    x = 2.70 + k * 2.27
    rect(s, x, 1.22, 2.15, 0.95, fill=CARD)
    numdot(s, x + 0.10, 1.30, k + 1, d=0.30, size=10.5)
    tb(s, x + 0.48, 1.33, 1.62, 0.25, h_, size=10, bold=True, color=NAVY)
    tb(s, x + 0.12, 1.68, 1.95, 0.48, b_, size=8, color=GREY, space=1.2)
tb(s, 2.70, 2.26, 6.8, 0.25, "目指す数字（数量・当社の売上 百万円）", size=10, bold=True, color=NAVY)
yb = numtable(s, 2.70, 2.50, S1, R1, w_name=1.85, w_basis=2.55, w_yr=0.82)
target(s, 2.70, yb + 0.10, 2.15, 0.70, "3年目の目標（売上）", okuj(R1[2]))
merit(s, 4.97, yb + 0.10, 4.48, 0.70,
      f"貴社にとって：運営事業の付帯売上（年約6.6億円）に対し、約{R1[2] / 660 * 100:.0f}%分の体験を上乗せ。既存のお取引先様とは重ならない、追加の体験としてご提案します。")
src(s, SRC)
notes(s, "まずはここから一緒に始められる。1年目はワイン会・ダイニングを各6回、2拠点でセラーを試行。3年目にワイン会は月3回（36回）、セラーは全10拠点。"
         "単価はワイン会1人5万円、ダイニングは1回8名・1人10万円（料理とワイン）。既存のワイン仕入先・料理人を置き換えるのではなく、上乗せの体験としてご提案。")

# ═══ 7. シナジー② ═══
s = new_slide("シナジー②　ワインを「所有する」楽しみを共有する", "NOT A HOTELの所有体験に、ワインという「もう一つの資産」を重ねます", band_size=12.5)
CYC = [("買う", "インポーター直取引の\n正規品を適正価格で"), ("預ける", "温度・湿度を管理し\n保険付きで保管"),
       ("飲む・贈る", "拠点やご自宅へ\nお届け"), ("売る", "オークション・\nマーケットで")]
for k, (h_, b_) in enumerate(CYC):
    x = 0.55 + k * 2.30
    c = rect(s, x + 0.05, 1.22, 0.80, 0.80, fill=NAVY2 if k != 1 else COPPER, shape=MSO_SHAPE.OVAL)
    boxtext(c, h_, size=11 if len(h_) <= 3 else 9, bold=True, color=WHITE, margin=0.0)
    tb(s, x + 0.92, 1.40, 1.25, 0.5, b_, size=8, color=NAVY, space=1.2)
    if k < 3:
        tb(s, x + 2.12, 1.47, 0.2, 0.3, "▶", size=10, bold=True, color=COPPER, align=PP_ALIGN.CENTER)
tb(s, 0.55, 2.16, 8.9, 0.25, f"目指す数字（ご利用のオーナー様：1年目{USERS[0]}名→3年目{USERS[2]}名＝オーナー様1,357名の3%→10%）", size=10, bold=True, color=NAVY)
yb = numtable(s, 0.55, 2.42, S2, R2, w_name=2.30, w_basis=3.10, w_yr=0.92)
AZ = rect(s, 0.55, yb, 8.88, 0.27, fill=WHITE, line=LINE)
tb(s, 0.62, yb + 0.04, 5.3, 0.22, "参考：お預かりするワイン資産の残高（1人300万円）", size=8.5, color=GREY)
for k, v in enumerate(AZUKARI):
    tb(s, 0.55 + 5.40 + k * 0.92, yb + 0.04, 0.86, 0.22, f"{v / 100:.1f}億円", size=8.5, bold=True, color=NAVY, align=PP_ALIGN.RIGHT)
yb += 0.37
target(s, 0.55, yb, 2.40, 0.72, "3年目の目標（売上）", okuj(R2[2]), f"預かり資産 {AZUKARI[2] / 100:.1f}億円")
merit(s, 3.10, yb, 6.35, 0.72,
      "貴社にとって：家に加えてワインも「持つ・預ける・飲む・売る」。オーナー様が拠点に通う理由が増え、二次流通（NOT A HOTEL 2nd）と同じ考え方で、資産としての楽しみ方を広げられます。")
src(s, SRC + " 当社の預かりワインは現在 時価13.3億円。")
notes(s, "ワインのご購入は1人年100万円で、オーナー様の1人あたり契約高（約6,900万円）の1.5%。3年目に1割（140名）。ファンドは私募で、3年目15名・1人1,000万円。"
         "預かり資産は1人300万円で、3年目4.2億円（当社の今の預かり時価13.3億円の約3割増）。")

# ═══ 8. シナジー③ ═══
s = new_slide("シナジー③　ワインと食を目的に訪れる拠点の共同開発", "ワイン産地や温泉地に、これまでにない拠点を一緒につくります", band_size=12.5)
pic(s, "dining_view.jpg", 6.95, 1.10, 3.05, 3.85)
TRI = [("NOT A HOTEL様", "所有と運用の仕組み、建築・デザイン、オーナー様のネットワーク", NAVY2),
       ("ティエリーマルクス", "その土地の食材を生かす料理と、世界的なブランド", COPPER),
       ("WineBank", "ワインの仕入れ・セラー・会員、ワインを目的に訪れる理由", NAVY2)]
for k, (h_, b_, fill) in enumerate(TRI):
    x = 0.55 + k * 2.12
    bx = rect(s, x, 1.25, 1.95, 0.42, fill=fill, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    boxtext(bx, h_, size=10, bold=True, color=WHITE)
    tb(s, x + 0.02, 1.72, 1.92, 0.55, b_, size=8, color=NAVY, space=1.2)
    if k < 2:
        tb(s, x + 1.95, 1.30, 0.17, 0.3, "×", size=11, bold=True, color=COPPER, align=PP_ALIGN.CENTER)
tb(s, 0.55, 2.28, 6.2, 0.25, "1拠点あたりの試算（オーベルジュ型）", size=10, bold=True, color=NAVY)
fb_rows = [["項目", "前提（根拠）", "金額"],
           ["レストランの売上（年）", f"{ROOMS}室×稼働{OCC:.0%}×1室{GUESTS}名×夕朝食とワイン{SPEND}万円", f"{FB:,.0f}百万円"],
           ["　うちワイン（当社が供給）", "レストラン売上の約3分の1", f"{FB * WINE_SHARE:,.0f}百万円"],
           ["企画・監修フィー（当社）", "開業前の年度に1拠点1億円（当社計画に織り込み済み）", f"{FEE[2]:,.0f}百万円"],
           ["目指す拠点数", "1号拠点の開業後、2〜3拠点へ（候補：余市・軽井沢・京都）", "1→3拠点"]]
st = {(i, 1): dict(align=PP_ALIGN.LEFT, color=GREY, size=8) for i in range(1, 5)}
st.update({(i, 0): dict(bold=True) for i in (1, 3, 4)})
table(s, 0.55, 2.52, [1.85, 3.35, 1.00], [0.27, 0.36, 0.30, 0.36, 0.36], fb_rows, size=8.5, styles=st)
target(s, 0.55, 4.30, 2.30, 0.62, "1拠点 開業後（年）", f"約{FB / 100:.1f}億円")
merit(s, 2.98, 4.30, 3.77, 0.62, "貴社にとって：食とワインが「その拠点に泊まる理由」になり、稼働と販売単価を支えます。")
src(s, SRC + " 中野はトランプタワー・ワイキキでホテルコンドミニアムの販売に携わりました（1日の売上高でギネス記録）。")
notes(s, "オーベルジュ構想はNOT A HOTELの仕組みと一番噛み合う部分。1拠点10室・稼働60%・2名・1人5.5万円（夕朝食とワイン）でレストラン売上は年約2.4億円、うちワイン約0.8億円を当社が供給。"
         "企画・監修フィーは開業前年度に1拠点1億円で、当社の計画にすでに入っている。分譲・運営の収益は貴社の仕組みどおり。立地・時期・スキームはこれから一緒に。")

# ═══ 9. シナジー④ ═══
s = new_slide("シナジー④　会員・コミュニティのつながりを広げる", "オーナー様同士の交流の場を、食とワインでさらに増やします", band_size=12.5)
L_ = rect(s, 0.55, 1.25, 3.30, 1.25, fill=NAVY2, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
boxtext(L_, [[("NOT A HOTEL", {"sz": 13, "b": True})], [("オーナー様1,357名・10拠点", {"sz": 9.5})],
             [("新規契約の43.7%が買い増し・ご紹介", {"sz": 9.5})]], color=WHITE, space=1.25)
R_ = rect(s, 6.15, 1.25, 3.30, 1.25, fill=COPPER, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
boxtext(R_, [[("WineBank", {"sz": 13, "b": True})], [("WineBank CLUB・ワインマイル", {"sz": 9.5})],
             [("ワイン会・オークション", {"sz": 9.5})]], color=WHITE, space=1.25)
c = rect(s, 4.25, 1.22, 1.50, 1.30, fill=WHITE, line=COPPER, lw=1.5, shape=MSO_SHAPE.OVAL)
boxtext(c, [[("食とワインで", {"sz": 10, "b": True})], [("つながる", {"sz": 10, "b": True})]], color=NAVY)
tb(s, 3.87, 1.67, 0.35, 0.4, "⇔", size=15, bold=True, color=COPPER, align=PP_ALIGN.CENTER)
tb(s, 5.78, 1.67, 0.35, 0.4, "⇔", size=15, bold=True, color=COPPER, align=PP_ALIGN.CENTER)
tb(s, 0.55, 2.64, 8.9, 0.25, "目指す数字", size=10, bold=True, color=NAVY)
rows4 = [["指標", "前提（根拠）"] + YR,
         ["CLUBの特典をご利用のオーナー様", "オーナー様の4%→15%", *[f"{n}名" for n in CLUB_N]],
         ["　当社の売上（百万円）", "1人 年約7万円（新CLUBモデルの1人あたり）", *[f"{v:,.1f}" for v in R4]],
         ["ワイン会の延べ参加", "シナジー①のワイン会×20名", *[f"{n:,}名" for n in EVENTS_PPL]],
         ["ワイン会から生まれる買い増し・ご紹介", f"年{REFER}件×1人あたり契約高 約6,900万円", "―", "―", f"約{REFER * PER_OWNER / 10000:.1f}億円"]]
st = {(i, 1): dict(align=PP_ALIGN.LEFT, color=GREY, size=8) for i in range(1, 5)}
st.update({(i, 0): dict(bold=True) for i in (1, 3, 4)})
st[(4, None)] = dict(fill=BEIGE, bold=True); st[(4, 1)] = dict(fill=BEIGE, align=PP_ALIGN.LEFT, color=GREY, size=8)
table(s, 0.55, 2.90, [2.75, 3.25, 0.96, 0.96, 0.96], [0.27, 0.30, 0.30, 0.30, 0.34], rows4, size=8.5, styles=st)
kb = rect(s, 0.55, 4.50, 3.20, 0.48, fill=NAVY2)
boxtext(kb, [[("貴社の契約高への効果（3年目）  ", {"sz": 9}), (f"約{REFER * PER_OWNER / 10000:.1f}億円", {"sz": 14, "b": True, "c": SAND})]], color=WHITE)
merit(s, 3.88, 4.50, 5.57, 0.48, "ワイン会は、オーナー様同士が出会い、買い増しやご紹介が生まれる場にもなります。")
src(s, SRC)
notes(s, "NOT A HOTELは新規契約の43.7%が買い増し・紹介というコミュニティ型。3年目にワイン会で延べ720名のオーナー様が集まり、そこから年3件の買い増し・ご紹介が生まれれば、契約高で約2億円。"
         "当社の売上はCLUBの会費で小さいが、感度の高いお客様との出会いになる。")

# ═══ 10. 目指す数字のまとめ ═══
s = new_slide("4つのシナジーで目指す数字", f"3年目に、当社の売上 約{TOT[2] / 100:.0f}億円・粗利 約{GP[2] / 100:.1f}億円。貴社には、体験・拠点・コミュニティの上乗せを", band_size=12)
rows = [["当社の売上（百万円）", "1年目", "2年目", "3年目", "主なKPI（3年目）", "貴社にとっての効果（3年目・目安）"],
        ["① 体験（ワイン会・ダイニング・セラー）", *[f0(v) for v in R1], "ワイン会36回・ダイニング40回・10拠点", f"付帯売上（年約6.6億円）に約{R1[2] / 660 * 100:.0f}%分の体験を上乗せ"],
        ["② 所有（購入・ファンド）", *[f0(v) for v in R2], f"オーナー様{USERS[2]}名・預かり資産{AZUKARI[2] / 100:.1f}億円", "ワインという「もう一つの資産」で、拠点に通う理由を"],
        ["③ 共同開発（企画・監修フィー）", *[f0(v) for v in R3], f"1号拠点（開業後 年{FB / 100:.1f}億円）", "食とワインが泊まる理由に（稼働・単価）"],
        ["④ コミュニティ（CLUB）", *[f"{v:,.0f}" for v in R4], f"CLUB {CLUB_N[2]}名・ワイン会 延べ{EVENTS_PPL[2]}名", f"買い増し・ご紹介 年{REFER}件＝契約高 約{REFER * PER_OWNER / 10000:.1f}億円"],
        ["合計（売上）", *[f0(v) for v in TOT], "", ""],
        ["　粗利（目安）", *[f0(v) for v in GP], "", ""]]
st = {(i, 4): dict(align=PP_ALIGN.LEFT, size=8, color=GREY) for i in range(1, 5)}
st.update({(i, 5): dict(align=PP_ALIGN.LEFT, size=8, color=NAVY) for i in range(1, 5)})
st.update({(i, 0): dict(bold=True) for i in range(1, 5)})
st[(5, None)] = dict(fill=BEIGE, bold=True); st[(6, None)] = dict(fill=BEIGE)
table(s, 0.30, 1.28, [2.35, 0.62, 0.62, 0.62, 2.35, 2.84], [0.32, 0.44, 0.44, 0.44, 0.44, 0.32, 0.30], rows, size=8.5, styles=st)
tb(s, 0.30, 3.98, 9.4, 1.0,
   [[("数字の考え方", {"b": True, "c": COPPER})],
    [("・オーナー様1,357名・10拠点という今の規模だけで試算しています。拠点やオーナー様が増えれば、①②④はそれに比例して伸びます。", {})],
    [("・粗利率は、体験30%・ワイン販売20%・ファンド20%・フィー90%・CLUB50%で置いています。③のフィーは当社の計画に織り込み済みで、①②④は計画外の上乗せです。", {})],
    [("・まずは1〜2拠点で試し、実績を見ながら数字を一緒に見直していきたいと考えています。", {})]],
   size=9, color=NAVY, space=1.3)
src(s, SRC)
notes(s, "4つ合わせて、3年目に当社の売上約5億円・粗利約1.8億円。今の規模だけでの試算で、拠点・オーナー様の増加は上振れ。貴社にとっては、付帯売上の上乗せ、拠点の魅力、買い増し・紹介。数字は試行の実績で一緒に見直す前提。")

# ═══ 11. 進め方 ═══
s = new_slide("一緒に始めること", "まずは小さく始め、手応えを確かめながら、関係を深めていきたいと考えています", band_size=12.5)
STEP = [("STEP 1（1年目）", "まずは体験から", "2拠点でセラーを試行し、ワイン会・ダイニングを各6回。オーナー様の反応を一緒に確かめる", f"当社売上 約{TOT[0] / 100:.1f}億円"),
        ("STEP 2（2年目）", "サービスを広げる", "6拠点へ。ワインの購入・保管、CLUB・ワインマイルの特典をオーナー様に", f"当社売上 約{TOT[1] / 100:.1f}億円"),
        ("STEP 3（3年目〜）", "拠点を一緒につくる", "全10拠点に広げ、ワインと食を目的に訪れる拠点の共同開発へ", f"当社売上 約{TOT[2] / 100:.0f}億円")]
for k, (st_, h_, b_, kpi) in enumerate(STEP):
    x = 0.55 + k * 3.05
    rect(s, x, 1.30, 2.80, 2.45, fill=CARD)
    tb(s, x + 0.22, 1.42, 2.4, 0.3, st_, size=10.5, bold=True, color=COPPER)
    tb(s, x + 0.22, 1.74, 2.4, 0.4, h_, size=14, bold=True, color=NAVY)
    tb(s, x + 0.22, 2.22, 2.38, 0.95, b_, size=9.5, color=GREY, space=1.3)
    kb = rect(s, x + 0.22, 3.25, 2.36, 0.36, fill=NAVY2)
    boxtext(kb, kpi, size=10, bold=True, color=WHITE)
    if k < 2:
        tb(s, x + 2.80, 2.35, 0.25, 0.4, "▶", size=12, bold=True, color=COPPER, align=PP_ALIGN.CENTER)
cap = rect(s, 0.55, 3.95, 8.90, 1.25, fill=WHITE, line=SAND, lw=1.0)
tb(s, 0.80, 4.05, 2.3, 0.35, "資本のかたち", size=13, bold=True, color=NAVY)
tb(s, 0.80, 4.45, 2.4, 0.7, "事業の手応えに合わせて、柔軟にご相談させてください", size=10.5, color=GREY, space=1.25)
for k, (a_, b_) in enumerate([("① 50%／50%", "NOT A HOTEL様・中野"), ("② 66%／34%", "NOT A HOTEL様・中野"), ("③ 100%", "NOT A HOTEL様")]):
    x = 3.40 + k * 2.0
    bx = rect(s, x, 4.15, 1.85, 0.85, fill=BEIGE, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    boxtext(bx, [[(a_, {"sz": 13, "b": True, "c": NAVY})], [(b_, {"sz": 9.5, "c": GREY})]], space=1.2)
notes(s, "事業提携が本題。まずは体験から小さく。資本の形は、お送りした優先順位（①50/50 ②66/34 ③100%）のとおりだが、柔軟に。価格の目線はメッセージのとおり（資料には載せていない）。")

# ═══ 12. 結び ═══
s = blank()
pic(s, "bottles_cases.jpg", 0, 0, 10, 5.625)
shade(s, 0, 0, 10, 5.625, alpha=70)
tb(s, 0.8, 1.30, 8.4, 1.6, "まだ日本に根付いていない、\n食とワインの資産性を。", size=30, bold=True, color=WHITE, space=1.15)
tb(s, 0.8, 3.10, 8.4, 0.9, "ワイン業界のトップを、NOT A HOTEL様と一緒に目指したいと考えています。\n一度、ぜひ率直にディスカッションさせてください。", size=14, color=WHITE, space=1.4)
tb(s, 0.8, 4.60, 8.4, 0.3, "株式会社WineBank　代表取締役　中野 邦人", size=11, color=SAND)
notes(s, "最後にもう一度、想いを。次のステップ（試行する拠点・担当者・次回の日程）を決めて終わりたい。")

# ═══ 13. 参考資料（扉） ═══
s = blank()
rect(s, 0, 0, 10, 5.625, fill=NAVY2)
tb(s, 0.8, 2.05, 8.4, 0.5, "参考資料", size=26, bold=True, color=WHITE)
tb(s, 0.8, 2.75, 8.4, 0.8, "WineBankの財務（12月2日にお送りした資料）\n事業別損益・貸借対照表とワイン在庫・今後の伸びしろ", size=13, color=SAND, space=1.4)
notes(s, "ここからは12/2にお送りした財務資料。ご質問があれば。")

# ═══ 14〜16. 財務資料（送付版をそのまま結合） ═══
fin = Presentation(FIN)
for fs in fin.slides:
    s = blank()
    for el in fs.shapes._spTree.iterchildren():
        if el.tag.endswith("}nvGrpSpPr") or el.tag.endswith("}grpSpPr"):
            continue
        s.shapes._spTree.append(copy.deepcopy(el))

lst = pr.slides._sldIdLst
for el in list(lst)[:N_ORIG]:
    pr.part.drop_rel(el.get(R + "id")); lst.remove(el)
# ページ番号（スライド番号フィールドの表示値）を実際の番号に
for i, sl in enumerate(pr.slides, 1):
    for fld in sl._element.iter(A + "fld"):
        if fld.get("type") == "slidenum":
            t = fld.find(A + "t")
            if t is not None:
                t.text = str(i)
pr.core_properties.author = pr.core_properties.last_modified_by = "株式会社WineBank"
pr.core_properties.title = "NOT A HOTEL様 ご提案"
pr.save(OUT); print("saved", OUT, len(pr.slides))
print("R1", R1, "R2", R2, "R3", R3, "R4", R4, "TOT", TOT, "GP", [round(g, 1) for g in GP], "FB", round(FB, 1))
