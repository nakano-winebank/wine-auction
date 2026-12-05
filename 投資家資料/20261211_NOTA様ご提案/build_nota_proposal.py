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
sys.path.insert(0, os.path.join(HERE, "..", "20261127_新戦略_ワイナート・CLUB・TM"))
import model_v2 as V      # 連結計画・ラウンドの数字（12/5：TM地方店版・ワイナートFIX版）
VC = os.path.join(HERE, "..", "20261201_ニッセイ様_リカバリープラン差替", "WineBank紹介_p40-45差替_リカバリープラン_20261205.pptx")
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


# ═══ 数字の前提（提携1〜3年目＝2027〜2029年を想定。百万円） ═══
# NOT A HOTELの数値は2026年11月の目論見書より：
#   契約高 231.7億（25/3期）→330.4億（26/3期）→192.8億（26/4〜9月）。累計939億円・オーナー1,357名（2026/9末）＝1人あたり約6,900万円
#   開業拠点 6→9→10、開業ハウス 25→33→44、ホテル稼働率 79.1%（26/4〜9月）、契約済み未実現売上 370億円
#   1拠点あたり累計契約高 約94億円（939億円÷10拠点）。新規契約の43.7%が買い増し・紹介。付帯費売上 4.64億（26/3期）・3.32億（26/4〜9月）
#   価格帯：年10泊2,000万円前後〜年30泊10億円台。オーナーの60%が50歳未満。海外契約高 34億（25/3期）・21億（26/3期）
# 市場：富裕層・超富裕層165.3万世帯・純金融資産469兆円（野村総研、2023年）、会員制リゾート4,290億円（レジャー白書2025、2024年）、
#   訪日の高付加価値旅行 1.0兆円・59万人（JNTO、2023年）、果実酒の供給 31.2万kℓ・うち輸入20.7万kℓ（国税庁・JETRO、2023年度）
PER_OWNER = 69.0                     # 百万円
YR = ["1年目", "2年目", "3年目"]
OCC = 0.791
HOUSES = [50, 75, 100]               # 開業ハウス数の仮定（2026/9末44→年＋20〜25）
NIGHTS = [h * 365 * OCC for h in HOUSES]
# ① 拠点の食とワイン
DIN_CAP = [0.05, 0.20, 0.40]         # 宿泊のうち、シェフのダイニングを利用する割合
DIN_UNIT = 0.09                      # 1回3名×3万円（料理・ワイン）
CEL_BTL = [0.2, 0.5, 1.0]            # 1泊あたり、ハウスのセラーから開けるワイン（本）
CEL_UNIT = 0.015                     # 1本1.5万円
WK_N = [12, 24, 36]                  # オーナー様のワイン会（回）、1回20名×5万円
DIN = [n * c * DIN_UNIT for n, c in zip(NIGHTS, DIN_CAP)]
CEL = [n * b * CEL_UNIT for n, b in zip(NIGHTS, CEL_BTL)]
WKAI = [n * 1.0 for n in WK_N]
GUEST1 = [d + c for d, c in zip(DIN, CEL)]          # 貴社の付帯売上（お客様の支払い）
SHARE = 0.6                                         # うち当社・TMの売上（ワインの卸・シェフの派遣）
R1 = [g * SHARE + w for g, w in zip(GUEST1, WKAI)]
# ② ワインの所有
OWN = [1600, 2000, 2500]             # オーナー数の仮定（2026/9末1,357名→年＋約400名。26/3期は＋413名）
BUY_R, BUY_UNIT = [0.03, 0.06, 0.10], 2.0       # ワインを買うオーナー様の割合・1人 年200万円
FUND_R, FUND_UNIT = [0.01, 0.03, 0.05], 10.0    # ファンドに参加する割合・1人1,000万円
AZ_UNIT, AZ_FEE = 10.0, 0.0275                  # 預かり残高 1人1,000万円・保管料 年2.75%
BUYERS = [round(o * r) for o, r in zip(OWN, BUY_R)]
FUNDERS = [round(o * r) for o, r in zip(OWN, FUND_R)]
BUY = [n * BUY_UNIT for n in BUYERS]
FUND = [n * FUND_UNIT for n in FUNDERS]
AZ = [n * AZ_UNIT for n in BUYERS]
FEE2 = [a * AZ_FEE for a in AZ]
R2 = [a + b + c for a, b, c in zip(BUY, FUND, FEE2)]
# ③ 共同開発（食とワインを目的に訪れる拠点）
SITE_CT = 50 * 100                   # 1拠点の契約高 50億円（貴社の実績 約94億円/拠点の約半分）
SELL = [0, 1, 2]                     # その年に販売を始める拠点
CT3 = [n * SITE_CT for n in SELL]    # 貴社の契約高
FEE3 = [n * 100 for n in SELL]       # 企画・監修フィー 1拠点1億円（販売開始の年度）
REST = [0, 0, 240.9]                 # 1号拠点のレストラン（10室×稼働60%×2名×5.5万円）
CEL3 = [0, 0, 50]                    # 開業時のセラー在庫 1拠点5,000万円
R3 = [a + b + c for a, b, c in zip(FEE3, REST, CEL3)]
# ④ 送客・コミュニティ
REF_N = [5, 10, 20]                  # 当社のお客様から貴社へのご紹介（名）
UP_N = [2, 5, 10]                    # ワイン会から生まれる買い増し・ご紹介（件）
CLUB_R, CLUB_FEE = [0.03, 0.06, 0.10], 0.07
CT4 = [(a + b) * PER_OWNER for a, b in zip(REF_N, UP_N)]
R4 = [o * r * CLUB_FEE for o, r in zip(OWN, CLUB_R)]
TOT = [a + b + c + d for a, b, c, d in zip(R1, R2, R3, R4)]
GP = [r1 * 0.25 + b * 0.20 + f * 0.20 + fe * 0.90 + f3 * 0.90 + rs * 0.30 + c3 * 0.20 + r4 * 0.50
      for r1, b, f, fe, f3, rs, c3, r4 in zip(R1, BUY, FUND, FEE2, FEE3, REST, CEL3, R4)]
CT_ALL = [a + b for a, b in zip(CT3, CT4)]


def f0(v):
    return f"{v:,.0f}" if v else "―"


def oku(v, nd=1):
    return f"{v / 100:,.{nd}f}"


def qtable(s, x, y, widths, rows, total=None, rh=0.27, size=8.5, hl_last=False):
    """rows: [名前, 前提, 1年目, 2年目, 3年目]。total: [ラベル, 値1, 値2, 値3]"""
    rr = [["施策", "前提（根拠）"] + YR] + [list(r) for r in rows]
    if total:
        rr.append([total[0], ""] + list(total[1:]))
    st = {}
    for i in range(1, len(rows) + 1):
        st[(i, 1)] = dict(align=PP_ALIGN.LEFT, color=GREY, size=size - 0.5)
        st[(i, 0)] = dict(bold=True)
    if total:
        st[(len(rr) - 1, None)] = dict(fill=BEIGE, bold=True)
    hs = [rh] + [rh * 1.15] * len(rows) + ([rh] if total else [])
    table(s, x, y, widths, hs, rr, size=size, styles=st)
    return y + sum(hs)


def two_targets(s, y, wb_label, wb_val, nota_label, nota_val, h=0.60):
    a = rect(s, 0.55, y, 4.35, h, fill=NAVY2)
    boxtext(a, [[(wb_label, {"sz": 9})], [(wb_val, {"sz": 16, "b": True, "c": SAND})]], color=WHITE, space=1.1)
    b = rect(s, 5.10, y, 4.35, h, fill=COPPER)
    boxtext(b, [[(nota_label, {"sz": 9})], [(nota_val, {"sz": 16, "b": True})]], color=WHITE, space=1.1)


def chips(s, items, y=1.22, h=0.62):
    n = len(items); w = (8.9 - 0.12 * (n - 1)) / n
    for k, (h_, b_) in enumerate(items):
        x = 0.55 + k * (w + 0.12)
        rect(s, x, y, w, h, fill=CARD)
        rect(s, x, y, 0.05, h, fill=COPPER)
        tb(s, x + 0.14, y + 0.06, w - 0.2, 0.25, h_, size=9.5, bold=True, color=NAVY)
        tb(s, x + 0.14, y + 0.32, w - 0.2, 0.28, b_, size=7.5, color=GREY, space=1.15)


def src(s, text):
    tb(s, 0.30, 5.03, 9.4, 0.22, text, size=7, color=GREY)


SRC = "NOT A HOTELの数値は2026年11月の目論見書（2026年9月末まで）より。1〜3年目は提携開始からの年数（2027〜2029年を想定）。数字は当社の試算による目標で、条件はご相談。"
W5 = [2.05, 3.65, 1.06, 1.06, 1.06]

# ═══ 5. 市場の大きさ ═══
s = new_slide("市場の大きさ：ワインと、富裕層の滞在", "国内のワインは年31万kℓ・輸入だけで約2,500億円。富裕層は165万世帯・469兆円", band_size=12.5)
MK = [("ワインの市場", COPPER, [("31万kℓ（約4.2億本）", "国内のワイン（果実酒）の供給。うち3分の2が輸入（2023年度、国税庁）"),
                               ("約2,500億円", "ワインの輸入額（2025年、輸入価格ベース。税関データの業界集計）。店頭・飲食店の売価ではこの数倍"),
                               ("1,245万本", "日本向けのシャンパーニュ出荷（2024年）。米国・英国に次ぐ世界3位（本数）"),
                               ("約300億ユーロ", "世界の高級ワイン市場（約5兆円、Moore Global 2025）")]),
      ("富裕層と滞在の市場", NAVY2, [("165万世帯・469兆円", "純金融資産1億円以上の富裕層・超富裕層（2023年、野村総研）。2019年から＋25%"),
                                   ("4,290億円", "会員制リゾートクラブの市場（2024年、レジャー白書）。コロナ前を上回る"),
                                   ("1.0兆円・59万人", "訪日の高付加価値旅行（1回100万円以上、2023年、JNTO）。2019年比＋51%"),
                                   ("9.45兆円", "訪日外国人の消費額（2025年、観光庁）。12年で6倍超")])]
for k, (head, fill, items) in enumerate(MK):
    x = 0.55 + k * 4.55
    hb = rect(s, x, 1.25, 4.35, 0.36, fill=fill)
    boxtext(hb, head, size=11.5, bold=True, color=WHITE)
    for j, (big, small) in enumerate(items):
        y = 1.68 + j * 0.74
        rect(s, x, y, 4.35, 0.68, fill=CARD)
        tb(s, x + 0.15, y + 0.08, 1.85, 0.5, big, size=13 if len(big) < 11 else 11.5, bold=True, color=COPPER if fill == COPPER else NAVY, anchor=MSO_ANCHOR.MIDDLE)
        tb(s, x + 2.05, y + 0.08, 2.2, 0.55, small, size=7.5, color=GREY, space=1.15, anchor=MSO_ANCHOR.MIDDLE)
tb(s, 0.55, 4.66, 8.9, 0.3, [[("家とワインは、同じ富裕層の「所有」。", {"b": True}), ("当社の管理ワイン（時価30.7億円）は輸入額の約1%。貴社と組めば一気に広げられます。", {})]],
   size=10, color=NAVY)
src(s, "出典：国税庁「酒税課税状況表」（果実酒、JETRO資料）、The Drinks Business（2026年3月、日本のワイン輸入）、Maisons de Champagne「Exports 2024」、Moore Global（2025年）、"
       "野村総合研究所・レジャー白書2025・観光庁（いずれも貴社目論見書の引用）、JNTO「高付加価値旅行市場調査」（2025年6月）。")
notes(s, "ワインの輸入額だけで年約2,500億円、売価ベースではその数倍。シャンパーニュは日本が世界3位。一方、富裕層は165万世帯・469兆円で増え続けている。"
         "家とワインはどちらも富裕層の『所有』。当社が管理するワインは時価30.7億円で、輸入額の約1%しかない。貴社と組めばここを一気に広げられる。")

# ═══ 6. 両社のお客様 ═══
s = new_slide("両社のお客様：同じ富裕層の「所有」", "当社の大口のお客様の1件平均2,280万円は、貴社の年10泊（2,000万円前後）と同じ価格帯です", band_size=12.5)
CU = [("NOT A HOTEL様のお客様", COPPER, [("1,357名", "オーナー様（2026年9月末）。1年で＋413名（26/3期）"),
                                       ("約6,900万円", "オーナー様1人あたりの契約高（累計939億円）"),
                                       ("330億円", "契約高（2026年3月期）。4〜9月だけで193億円"),
                                       ("43.7%", "新規契約のうち、買い増し・ご紹介の割合"),
                                       ("60%", "50歳未満のオーナー様の割合")]),
      ("WineBankのお客様", NAVY2, [("1,000名超", "ワイン愛好家・富裕層の会員。提携レストラン26店舗"),
                                  ("2,280万円", "投資の大口のお客様の1件平均（26/9期 6件）"),
                                  ("30.7億円", "管理するワインの時価。うちお客様からのお預かり13.3億円"),
                                  ("80名・落札率99%", "ライブオークション（2026年9月）。1日で134ロット中133ロット・3,153万円"),
                                  ("約1,100名", "ワイン専門誌『ワイナート』の定期購読（2027年3月に承継予定）")])]
for k, (head, fill, items) in enumerate(CU):
    x = 0.55 + k * 4.55
    hb = rect(s, x, 1.25, 4.35, 0.36, fill=fill)
    boxtext(hb, head, size=11.5, bold=True, color=WHITE)
    for j, (big, small) in enumerate(items):
        y = 1.67 + j * 0.62
        rect(s, x, y, 4.35, 0.56, fill=CARD)
        tb(s, x + 0.15, y + 0.05, 1.75, 0.46, big, size=13 if len(big) < 9 else 11, bold=True, color=COPPER if fill == COPPER else NAVY, anchor=MSO_ANCHOR.MIDDLE)
        tb(s, x + 1.95, y + 0.05, 2.3, 0.46, small, size=7.5, color=GREY, space=1.15, anchor=MSO_ANCHOR.MIDDLE)
src(s, "NOT A HOTELは2026年11月の目論見書。WineBankは社内集計（会員数・提携店は会社案内、大口は26/9期の実績、管理ワインは2026年9月末の社内推計）。")
notes(s, "当社の大口のお客様は1件平均2,280万円で、貴社の年10泊（2,000万円前後）と同じ価格帯。ライブオークションには80名が集まり、落札率99%。"
         "会員1,000名超、提携レストラン26店舗、ワイナートの定期購読約1,100名。貴社のオーナー様と当社のお客様は、同じ『所有を楽しむ富裕層』で、お互いに紹介し合える。")

# ═══ 6. 4つのシナジー ═══
s = new_slide("NOT A HOTEL様と一緒に作りたいもの", "4つのシナジーで、3年目に貴社の契約高を年100億円超、当社の売上を約30億円上乗せします", band_size=12)
SYN = [("オーナー様の体験に\n「食とワイン」を加える", "全ハウスにシェフのダイニングとワインセラー。オーナー様のワイン会", f"{oku(R1[2])}", f"付帯売上 ＋{oku(GUEST1[2])}億円"),
       ("ワインを「所有する」\n楽しみを共有する", "オーナー様のワインの購入・お預かり・ファンド", f"{oku(R2[2])}", f"預かりワイン {oku(AZ[2], 0)}億円"),
       ("ワインと食を目的に訪れる\n拠点の共同開発", "ティエリーマルクスのオーベルジュ型の拠点を共同で", f"{oku(R3[2])}", f"契約高 ＋{oku(CT3[2], 0)}億円/年"),
       ("会員・コミュニティの\nつながりを広げる", "当社のお客様のご紹介と、ワイン会からの買い増し", f"{oku(R4[2])}", f"契約高 ＋{oku(CT4[2], 0)}億円/年")]
for k, (h_, b_, v3, nota) in enumerate(SYN):
    x = 0.55 + (k % 2) * 4.55; y = 1.28 + (k // 2) * 1.72
    rect(s, x, y, 4.35, 1.58, fill=CARD)
    numdot(s, x + 0.20, y + 0.20, k + 1, d=0.46, size=16)
    tb(s, x + 0.82, y + 0.15, 2.05, 0.62, h_, size=11.5, bold=True, color=NAVY, space=1.12)
    tb(s, x + 0.82, y + 0.82, 2.05, 0.70, b_, size=8.5, color=GREY, space=1.2)
    kb = rect(s, x + 2.98, y + 0.15, 1.25, 1.28, fill=WHITE, line=SAND, lw=0.75)
    boxtext(kb, [[("当社の売上（3年目）", {"sz": 6.5, "c": GREY})], [(v3, {"sz": 17, "b": True, "c": NAVY})], [("億円", {"sz": 7, "c": GREY})],
                 [("貴社", {"sz": 6.5, "c": GREY})], [(nota, {"sz": 7.5, "b": True, "c": COPPER})]], space=1.05)
tb(s, 0.55, 4.76, 8.9, 0.25, [[("3年目の合計：当社の売上 ", {}), (f"約{TOT[2] / 100:.0f}億円", {"b": True, "c": NAVY, "sz": 12}),
                               ("　／　貴社の契約高 ", {}), (f"＋約{CT_ALL[2] / 100:.0f}億円/年", {"b": True, "c": COPPER, "sz": 12}),
                               (f"・付帯売上 ＋約{GUEST1[2] / 100:.0f}億円/年", {"b": True, "c": COPPER, "sz": 12})]], size=10, color=NAVY)
src(s, SRC)
notes(s, f"4つのシナジーの全体像。3年目に、当社の売上は約{TOT[2] / 100:.0f}億円、貴社には契約高で年{CT_ALL[2] / 100:.0f}億円超（共同開発の2拠点と、ご紹介・買い増し）、付帯売上で年{GUEST1[2] / 100:.0f}億円の上乗せ。"
         "前回お送りした財務資料の伸びしろとは別の、貴社と組んだときだけ生まれる数字。根拠は次のページから。")

# ═══ 7. シナジー① ═══
s = new_slide("シナジー①　オーナー様の体験に「食とワイン」を加える", f"全ハウスに、シェフのダイニングとワインセラーを。3年目に貴社の付帯売上を＋{oku(GUEST1[2])}億円", band_size=12)
chips(s, [("シェフのプライベートダイニング", "ティエリーマルクス・アピシウスのシェフが拠点で"),
          ("ハウスごとのワインセラー", "土地と建築に合わせて選び、飲んだ分を補充"),
          ("オーナー様のワイン会", "生産者を招いたメーカーズディナー、希少ワイン")])
tb(s, 0.55, 1.93, 8.9, 0.22, f"前提：開業ハウス 44（2026年9月末）→{HOUSES[0]}→{HOUSES[1]}→{HOUSES[2]}、稼働率79.1%（貴社の実績）→ 年間の宿泊 {NIGHTS[0]:,.0f}→{NIGHTS[1]:,.0f}→{NIGHTS[2]:,.0f}泊", size=8.5, bold=True, color=NAVY)
rows = [["シェフのダイニング", "利用 宿泊の5%→20%→40%、1回3名×3万円", *[f0(v) for v in DIN]],
        ["ハウスのワインセラー", "1泊 0.2→0.5→1本、1本1.5万円", *[f0(v) for v in CEL]],
        ["貴社の付帯売上（上の2つ）", "お客様のお支払い", *[f0(v) for v in GUEST1]],
        ["オーナー様のワイン会", "12→24→36回、1回20名×5万円", *[f0(v) for v in WKAI]]]
yb = qtable(s, 0.55, 2.18, W5, rows, ["当社・TMの売上", *[f0(v) for v in R1]])
tb(s, 0.55, yb + 0.02, 8.9, 0.2, "当社・TMの売上＝ダイニングとセラーのお支払いの6割（ワインの卸・シェフの派遣）＋ワイン会", size=7.5, color=GREY)
two_targets(s, 4.32, "当社・TMの売上（3年目）", f"約{oku(R1[2])}億円", f"貴社の付帯売上（3年目。今の年6.6億円が約{(GUEST1[2] + 660) / 100:.0f}億円に）",
            f"＋約{oku(GUEST1[2])}億円/年")
src(s, SRC)
notes(s, "貴社の宿泊は今でも年1万泊以上（44ハウス×365日×79.1%）。ハウスが100まで増えると約2.9万泊。その4割でシェフのダイニング、1泊1本のワインを開けていただくと、付帯売上は約15億円の上乗せ。"
         "今の付帯費売上は年約6.6億円（4〜9月3.3億円）なので約3倍。当社・TMの取り分は6割で約9億円。既存のお取引先様を置き換えるのではなく、全ハウスに広げる形でご提案。")

# ═══ 8. シナジー② ═══
s = new_slide("シナジー②　ワインを「所有する」楽しみを共有する", f"オーナー様の資産に、ワインを。3年目にお預かりするワイン{oku(AZ[2], 0)}億円・ファンド年{oku(FUND[2])}億円", band_size=12)
chips(s, [("買う", "インポーター直取引の正規品を適正価格で"), ("預ける", "温度・湿度を管理し、保険付きで保管"),
          ("飲む・贈る", "飲みごろには拠点やご自宅へ"), ("売る・増やす", "オークション、ワインのファンド")])
tb(s, 0.55, 1.93, 8.9, 0.22, f"前提：オーナー様 1,357名（2026年9月末）→{OWN[0]:,}→{OWN[1]:,}→{OWN[2]:,}名（26/3期は1年で＋413名）。1人あたり契約高 約6,900万円", size=8.5, bold=True, color=NAVY)
rows = [["ワインのご購入", f"オーナー様の3%→6%→10%（{BUYERS[0]}→{BUYERS[2]}名）、1人 年200万円", *[f0(v) for v in BUY]],
        ["ワインのファンド", f"オーナー様の1%→3%→5%（{FUNDERS[0]}→{FUNDERS[2]}名）、1人1,000万円", *[f0(v) for v in FUND]],
        ["保管料", "預かり残高 1人1,000万円×年2.75%", *[f0(v) for v in FEE2]],
        ["（参考）お預かりするワイン", "購入された方の残高の合計", *[f0(v) for v in AZ]]]
yb = qtable(s, 0.55, 2.18, W5, rows, ["当社の売上（参考を除く）", *[f0(v) for v in R2]])
tb(s, 0.55, yb + 0.02, 8.9, 0.2, "年200万円は契約高6,900万円の約3%。ファンドの1,000万円は約15%（当社の大口のお客様は1件平均2,280万円）。当社のお預かり（今13.3億円）は約3倍に", size=7.5, color=GREY)
two_targets(s, 4.32, "当社の売上（3年目）", f"約{oku(R2[2])}億円", "オーナー様のワイン資産（3年目）", f"約{oku(AZ[2], 0)}億円をお預かり")
src(s, SRC)
notes(s, "オーナー様の1割が年200万円のワインを買い、1,000万円分を預けると、3年目の預かりは25億円（当社の今の預かり13.3億円に加わり、合計約38億円・約3倍）。ファンドは5%の方が1,000万円ずつで年12.5億円。"
         "家と同じく、ワインも二次流通（オークション）まで当社で。NOT A HOTEL 2ndと同じ考え方。")

# ═══ 9. シナジー③ ═══
s = new_slide("シナジー③　ワインと食を目的に訪れる拠点の共同開発", f"ティエリーマルクスの拠点を一緒に。1拠点で契約高50億円、3年目までに{sum(SELL)}拠点で{oku(sum(CT3), 0)}億円", band_size=12)
pic(s, "dining_view.jpg", 6.95, 1.10, 3.05, 2.95)
TRI = [("NOT A HOTEL様", "所有と運用の仕組み、建築、オーナー様", NAVY2), ("ティエリーマルクス", "土地の食材を生かす料理、世界的なブランド", COPPER),
       ("WineBank", "ワインの仕入れ・セラー、訪れる理由", NAVY2)]
for k, (h_, b_, fill) in enumerate(TRI):
    x = 0.55 + k * 2.12
    bx = rect(s, x, 1.22, 1.95, 0.34, fill=fill, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    boxtext(bx, h_, size=9.5, bold=True, color=WHITE)
    tb(s, x + 0.02, 1.60, 1.92, 0.36, b_, size=7.5, color=NAVY, space=1.15)
    if k < 2:
        tb(s, x + 1.95, 1.25, 0.17, 0.3, "×", size=11, bold=True, color=COPPER, align=PP_ALIGN.CENTER)
rows = [["貴社の契約高", "1拠点50億円（貴社の実績 約94億円/拠点の約半分）、販売開始 0→1→2拠点", *[f0(v) for v in CT3]],
        ["企画・監修フィー", "販売開始の年度に1拠点1億円（契約高の2%）", *[f0(v) for v in FEE3]],
        ["拠点のレストラン", "10室×稼働60%×2名×5.5万円（1号拠点の開業後）", *[f0(v) for v in REST]],
        ["開業時のワインセラー", "1拠点5,000万円", *[f0(v) for v in CEL3]]]
yb = qtable(s, 0.55, 2.05, [1.55, 2.85, 0.65, 0.65, 0.65], rows, ["当社・TMの売上", *[f0(v) for v in R3]], size=8)
two_targets(s, 4.32, "当社・TMの売上（3年目）", f"約{oku(R3[2])}億円", "貴社の契約高（〜3年目の累計）", f"＋約{oku(sum(CT3), 0)}億円")
src(s, SRC + " 候補地：余市・軽井沢・京都。中野はトランプタワー・ワイキキでホテルコンドミニアムの販売に携わりました（1日の売上高でギネス記録）。")
notes(s, "貴社の1拠点あたりの累計契約高は約94億円（939億円÷10拠点）。食とワインを目的にした拠点を、その半分の50億円で見ても、2拠点で100億円、3拠点で150億円。"
         "当社・TMは企画・監修フィー（1拠点1億円）とレストラン・ワインで収益。訪日の高付加価値旅行は1.0兆円・59万人（2023年）で、ミシュラン7つ星のシェフの名前は海外のお客様への販売（貴社の海外契約高21〜34億円）にも効く。")

# ═══ 10. シナジー④ ═══
s = new_slide("シナジー④　会員・コミュニティのつながりを広げる", f"当社のお客様のご紹介と、ワイン会からの買い増しで、3年目に貴社の契約高を年＋{oku(CT4[2], 0)}億円", band_size=12)
chips(s, [("当社のお客様をご紹介", "会員1,000名超、大口は1件平均2,280万円。アピシウスの常連の方も"),
          ("ワイン会から買い増し・ご紹介", "オーナー様同士が出会い、次の拠点の話が生まれる場に"),
          ("CLUB・ワインマイルを特典に", "提携レストランでの特典、マイルでワインを")])
tb(s, 0.55, 1.93, 8.9, 0.22, "前提：貴社の新規契約の43.7%が買い増し・ご紹介。1件あたりの契約高は、オーナー様1人あたりの約6,900万円で計算", size=8.5, bold=True, color=NAVY)
rows = [["当社のお客様のご紹介", "当社の会員1,000名超の0.5%→1%→2%（5→10→20名）", *[f0(v * PER_OWNER) for v in REF_N]],
        ["ワイン会からの買い増し・ご紹介", f"ワイン会{WK_N[0]}→{WK_N[2]}回から 2→5→10件（貴社の契約高）", *[f0(v * PER_OWNER) for v in UP_N]],
        ["CLUBの特典（当社の売上）", "オーナー様の3%→6%→10%、1人 年約7万円", *[f"{v:,.1f}" for v in R4]]]
yb = qtable(s, 0.55, 2.18, W5, rows, ["貴社の契約高（上の2つ）", *[f0(v) for v in CT4]])
two_targets(s, 4.32, "当社にとって", "感度の高いお客様との出会い", "貴社の契約高（3年目）", f"＋約{oku(CT4[2], 0)}億円/年")
src(s, SRC + " 貴社のマーケティング費は2年で約47億円の計画（目論見書）。ご紹介は広告より確度の高い入口になります。")
notes(s, "当社には、ワインを預ける・ファンドに入る富裕層のお客様がいる。そこから年20名をご紹介できれば、契約高で約14億円。ワイン会からの買い増し・ご紹介が年10件で約7億円。"
         "貴社は2年で約47億円のマーケティング費を計画されているが、ワインの場はそれより確度の高い入口になる。当社の売上は小さいが、感度の高いお客様と出会える。")

# ═══ 11. 目指す数字のまとめ ═══
s = new_slide("4つのシナジーで目指す数字", f"3年目に、貴社の契約高を年＋約{CT_ALL[2] / 100:.0f}億円・付帯売上を年＋約{GUEST1[2] / 100:.0f}億円。当社の売上は約{TOT[2] / 100:.0f}億円", band_size=12)
rows = [["百万円", "当社の売上 1年目", "2年目", "3年目", "貴社の契約高 3年目", "貴社の付帯売上 3年目"],
        ["① 拠点の食とワイン", *[f0(v) for v in R1], "―", f0(GUEST1[2])],
        ["② ワインの所有（購入・ファンド・保管）", *[f0(v) for v in R2], "―", "―"],
        ["③ 拠点の共同開発", *[f0(v) for v in R3], f0(CT3[2]), "―"],
        ["④ ご紹介・コミュニティ", *[f0(v) for v in R4], f0(CT4[2]), "―"],
        ["合計", *[f0(v) for v in TOT], f0(CT_ALL[2]), f0(GUEST1[2])],
        ["　当社の粗利（目安）", *[f0(v) for v in GP], "", ""]]
st = {(i, 0): dict(bold=True) for i in range(1, 5)}
st[(5, None)] = dict(fill=BEIGE, bold=True); st[(6, None)] = dict(fill=BEIGE)
for i in range(1, 7):
    st[(i, 4)] = dict(color=COPPER, bold=True, fill=BEIGE if i >= 5 else WHITE)
    st[(i, 5)] = dict(color=COPPER, bold=True, fill=BEIGE if i >= 5 else WHITE)
table(s, 0.40, 1.25, [2.95, 1.05, 1.05, 1.05, 1.55, 1.55], [0.40, 0.34, 0.34, 0.34, 0.34, 0.34, 0.30], rows, size=9, styles=st)
tb(s, 0.40, 3.75, 9.2, 1.25,
   [[("数字の考え方", {"b": True, "c": COPPER})],
    [(f"・貴社の実績（契約高330億円/年、オーナー様1,357名・1人6,900万円、44ハウス・稼働79.1%、1拠点あたり契約高 約94億円）から積み上げています。", {})],
    [(f"・3年目の貴社の契約高 ＋{CT_ALL[2] / 100:.0f}億円は、26/3期の330億円の約{CT_ALL[2] / 33044 * 100:.0f}%。付帯売上 ＋{GUEST1[2] / 100:.0f}億円は、今の年6.6億円の約{GUEST1[2] / 660:.0f}倍の上乗せです。", {})],
    [("・ハウス・オーナー様の増加（年＋20〜25ハウス、年＋約400名）は仮定です。粗利率は、体験25%・ワイン販売とファンド20%・保管料とフィー90%・レストラン30%で置いています。", {})],
    [("・まずは1〜2拠点で試し、実績を見ながら数字を一緒に見直していきたいと考えています。", {})]],
   size=8.5, color=NAVY, space=1.3)
src(s, SRC)
notes(s, f"4つ合わせて、3年目に当社の売上約{TOT[2] / 100:.0f}億円・粗利約{GP[2] / 100:.0f}億円。貴社には契約高で年{CT_ALL[2] / 100:.0f}億円超、付帯売上で年{GUEST1[2] / 100:.0f}億円。"
         "今の当社の売上規模（27/9期予算12億円）から見ても、貴社と組むことで桁が変わる。数字は試行の実績で一緒に見直す前提。")

# ═══ 12. 進め方 ═══
s = new_slide("一緒に始めること", "まずは小さく始め、手応えを確かめながら、関係を深めていきたいと考えています", band_size=12.5)
STEP = [("STEP 1（1年目）", "まずは体験から", "数拠点でダイニングとセラーを試行し、ワイン会を月1回。オーナー様の反応を一緒に確かめる", f"当社売上 約{TOT[0] / 100:.1f}億円"),
        ("STEP 2（2年目）", "全拠点に広げる", "全ハウスにダイニングとセラー。ワインの購入・保管・ファンド、CLUBの特典をオーナー様に。共同開発の1拠点目の販売", f"当社売上 約{TOT[1] / 100:.0f}億円"),
        ("STEP 3（3年目〜）", "拠点を一緒につくる", "共同開発を2〜3拠点へ。1号拠点の開業。ご紹介・買い増しの輪を広げる", f"当社売上 約{TOT[2] / 100:.0f}億円")]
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

# ═══ 16〜18. 財務資料（送付版を結合。伸びしろの数字は最新に更新） ═══
fin = Presentation(FIN)
# 12/5：伸びしろ（3枚目）の数字を、TM地方店版・ワイナートFIX版の連結計画に合わせる（12/2送付版から更新）
FIN_FIX = {"本体の予算（2030年度 売上27億円・営業利益2.4億円）に、新しい柱を加えて売上55億円・営業利益6.3億円へ":
           f"本体の予算（2030年度 売上27億円・営業利益2.4億円）に、新しい柱を加えて売上{V.SN['rev'][4] / 100:.0f}億円・営業利益{V.SN['op'][4] / 100:.1f}億円へ",
           "2030年度 売上24.3億円": f"2030年度 売上{V.SN['tm_r'][4] / 100:.1f}億円",
           "14.4／0.6": f"{V.SN['rev'][0] / 100:.1f}／{V.SN['op'][0] / 100:.1f}",
           "19.7／1.2": f"{V.SN['rev'][1] / 100:.1f}／{V.SN['op'][1] / 100:.1f}",
           "30.5／3.6": f"{V.SN['rev'][2] / 100:.1f}／{V.SN['op'][2] / 100:.1f}",
           "42.1／4.9": f"{V.SN['rev'][3] / 100:.1f}／{V.SN['op'][3] / 100:.1f}",
           "54.9／6.3": f"{V.SN['rev'][4] / 100:.1f}／{V.SN['op'][4] / 100:.1f}"}
for i, fs in enumerate(fin.slides):
    s = blank()
    for el in fs.shapes._spTree.iterchildren():
        if el.tag.endswith("}nvGrpSpPr") or el.tag.endswith("}grpSpPr"):
            continue
        s.shapes._spTree.append(copy.deepcopy(el))
    if i == 2:
        for t in s._element.iter(A + "t"):
            if t.text in FIN_FIX:
                t.text = FIN_FIX[t.text]
        notes(s, "12/2にお送りした資料から、ティエリーマルクスの地方店の売上（ひらまつ水準）とワイナートの計画を最新版に更新。利益はほぼ同じで、売上は下がった（31/9期 連結55→48億円）。")

# ═══ Appendix：ティエリーマルクス事業（VCと協議中の計画） ═══
s = blank()
rect(s, 0, 0, 10, 5.625, fill=NAVY2)
tb(s, 0.8, 1.85, 8.4, 0.5, "Appendix", size=26, bold=True, color=WHITE)
tb(s, 0.8, 2.55, 8.4, 1.1, "ティエリーマルクス事業と今回のラウンド\n（現在、VCの皆様と協議中の計画。2026年12月4日の最新版）", size=13, color=SAND, space=1.4)
notes(s, "ここからは、現在VCと協議しているティエリーマルクスを含めた計画。ティエリーマルクスを含めるかどうかで、評価の基準が変わる。")

# 評価の考え方（NOT A HOTEL様向け）
XCH_POST = V.PX * (V.SH0 + V.XCH_SH) / 1e4      # ティエリーマルクスを取り込んだポスト（VCの現金1.5億円を除く）
s = new_slide("評価の考え方：ティエリーマルクスを含めるか、含めないか", "ティエリーマルクスを含める場合は、取り込んだ後のポスト（VCの現金1.5億円を除く）が基準です", band_size=12)
CASES = [("A", "ティエリーマルクスを含める", f"{XCH_POST:.1f}", "億円",
          [f"WineBank単体 {V.WB_PRE:.1f}億円（前回2026年1月のポスト）",
           f"＋ティエリーマルクス持分の上乗せ {V.PRE - V.WB_PRE:.1f}億円（持分81.3%の評価{V.TM_V:.1f}〜{V.TM_V_LAST:.1f}億円−取得対価{V.BUY:.2f}億円）",
           f"＝プレ {V.PRE:.1f}億円（1株{V.PX}万円×{V.SH0:,}株、潜在株込み）",
           f"＋株式交付 {V.XCH_SH}株（{V.BUY:.2f}億円）でティエリーマルクス運営会社の81.3%を取得",
           f"＝ポスト {XCH_POST:.1f}億円（{V.SH0 + V.XCH_SH:,}株）。VCの現金の増資（{V.RAISE:.1f}億円・{V.CASH_SH}株）は含めない"], COPPER),
         ("B", "ティエリーマルクスを含めない", f"{V.WB_PRE:.1f}", "億円",
          ["WineBank単体。前回のラウンド（2026年1月、1株45万円）のポストバリュー",
           "ティエリーマルクス・ワイナート・新CLUBの計画は含まない",
           "参考資料の財務（事業別損益・貸借対照表）の範囲",
           "ティエリーマルクスは、別途ご相談（現在の株主のまま）"], NAVY2)]
for k, (tag, head, val, unit, lines, fill) in enumerate(CASES):
    x = 0.55 + k * 4.55
    hb = rect(s, x, 1.28, 4.35, 0.50, fill=fill)
    boxtext(hb, [[(f"ケース{tag}　", {"sz": 10}), (head, {"sz": 12, "b": True})]], color=WHITE)
    rect(s, x, 1.78, 4.35, 2.85, fill=CARD)
    tb(s, x + 0.2, 1.88, 4.0, 0.6, [[("評価の基準　", {"sz": 10, "c": GREY}), (val, {"sz": 26, "b": True, "c": fill}), (" " + unit, {"sz": 11, "b": True, "c": fill})]])
    tb(s, x + 0.2, 2.58, 4.0, 2.0, [[("・" + t, {})] for t in lines], size=8.5, color=NAVY, space=1.3)
tb(s, 0.55, 4.70, 8.9, 0.25, "どちらのケースでも、資本のかたち（50%／50%・66%／34%・100%）はご相談させてください。次のページから、VCの皆様と協議中の計画です。",
   size=9, color=NAVY)
src(s, "1株47万円・株式交付436株・現金の増資319株は、VCの皆様と協議中の条件（未確定）。ティエリーマルクス持分の評価は、2031年度EBITDA×5倍から家主の分割払い残等を控除して割り戻した額〜直近の第三者価格（1株16万円）。")
notes(s, f"ティエリーマルクスを含めるなら、取り込んだ後のポスト{XCH_POST:.1f}億円（VCの現金1.5億円は除く）が基準。含めないなら前回ラウンドの{V.WB_PRE:.1f}億円が基準。"
         "価格の目線はお送りしたメッセージのとおり、ここからのご相談。")

# 40〜43ページ（会社紹介・投資家様向け、12/5にTM地方店版・ワイナートFIX版で更新）を結合
from io import BytesIO
from pptx.parts.chart import ChartPart
from pptx.parts.embeddedpackage import EmbeddedXlsxPart
RNS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
vc = Presentation(VC)
for fs in list(vc.slides)[:4]:
    s = blank()
    rmap = {}
    for r in fs.part.rels.values():
        kind = r.reltype.split("/")[-1]
        if kind == "image":
            _, rid = s.part.get_or_add_image_part(BytesIO(r.target_part.blob))
            rmap[r.rId] = rid
        elif kind == "chart":
            src_c = r.target_part
            cp = ChartPart.load(pr.part.package.next_partname("/ppt/charts/chart%d.xml"), src_c.content_type, pr.part.package, src_c.blob)
            for cr in src_c.rels.values():
                xp = EmbeddedXlsxPart.new(cr.target_part.blob, pr.part.package)
                new = cp.relate_to(xp, cr.reltype)
                for ed in cp._element.iter("{http://schemas.openxmlformats.org/drawingml/2006/chart}externalData"):
                    if ed.get(f"{{{RNS}}}id") == cr.rId:
                        ed.set(f"{{{RNS}}}id", new)
            rmap[r.rId] = s.part.relate_to(cp, r.reltype)
    for el in fs.shapes._spTree.iterchildren():
        if el.tag.endswith("}nvGrpSpPr") or el.tag.endswith("}grpSpPr"):
            continue
        ne = copy.deepcopy(el)
        for node in ne.iter():
            for att in ("embed", "id", "link"):
                key = f"{{{RNS}}}{att}"
                if node.get(key) in rmap:
                    node.set(key, rmap[node.get(key)])
        s.shapes._spTree.append(ne)
    if fs.has_notes_slide:
        notes(s, "会社紹介（投資家様）p.40〜43と同じ内容。" + fs.notes_slide.notes_text_frame.text)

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
print("R1", [round(v) for v in R1], "R2", [round(v) for v in R2], "R3", R3, "R4", [round(v,1) for v in R4], "TOT", [round(v) for v in TOT], "GP", [round(v) for v in GP], "CT", CT_ALL, "GUEST1", [round(v) for v in GUEST1])
