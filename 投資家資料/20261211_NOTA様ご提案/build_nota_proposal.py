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
#   1拠点あたり累計契約高 約94億円（939億円÷10拠点）。新規契約の43.7%が買い増し・紹介。付帯費売上（飲食・サービス）4.64億（26/3期）・3.32億（26/4〜9月）
#   マーケティング費 2年で約47億円（手取金の使途）。26/3期の新規オーナー＋413名 → 1人あたり 約570万円
# 市場：富裕層・超富裕層165.3万世帯・純金融資産469兆円（野村総研、2023年）、会員制リゾート4,290億円（レジャー白書2025、2024年）、
#   訪日の高付加価値旅行 1.0兆円・59万人（JNTO、2023年）、果実酒の供給 31.2万kℓ・うち輸入20.7万kℓ（国税庁・JETRO、2023年度）
# 12/6 中野さんの指示で①〜④を組み替え（シェフは派遣1回20万円、セラーはワイン1本10万円・ウイスキー3万円、②はワインマイレージへの送客、
#   ③は余市・北海道でTMレストラン常設＋ワインバー＋ワイナリー、④は相互送客とCLUBの自動付与）
PER_OWNER = 69.0                     # 百万円
YR = ["1年目", "2年目", "3年目"]
OCC = 0.791
HOUSES = [50, 75, 100]               # 開業ハウス数の仮定（2026/9末44→年＋20〜25）
NIGHTS = [h * 365 * OCC for h in HOUSES]
# ① 拠点の食とワイン（シェフの派遣＝当社の売上、セラーのワイン・ウイスキー＝貴社の売上）
CHEF_R = [0.02, 0.06, 0.12]          # 宿泊のうち、シェフを派遣する割合（日帰りできる拠点から）
CHEF_UNIT = 0.20                     # 派遣1回20万円（シェフ2名。クルージングのケータリングと同じ。人数に合わせて加算）
WINE_BTL, WINE_UNIT = [0.10, 0.20, 0.30], 0.10    # 1泊あたりのワイン（本）・1本10万円
WSK_BTL, WSK_UNIT = [0.10, 0.15, 0.20], 0.03      # 1泊あたりのウイスキー（本）・1本平均3万円（神居ウイスキー、山崎12年など）
WK_N = [12, 24, 36]                  # オーナー様のワイン会（回）、1回20名×5万円
CHEF_N = [n * r for n, r in zip(NIGHTS, CHEF_R)]
CHEF = [c * CHEF_UNIT for c in CHEF_N]
WINE1 = [n * b * WINE_UNIT for n, b in zip(NIGHTS, WINE_BTL)]
WSK1 = [n * b * WSK_UNIT for n, b in zip(NIGHTS, WSK_BTL)]
WKAI = [n * 1.0 for n in WK_N]
NOTA1 = [a + b for a, b in zip(WINE1, WSK1)]        # 貴社の売上（宿泊中のワイン・ウイスキー）
R1 = [a + b for a, b in zip(CHEF, WKAI)]            # 当社の売上（シェフの派遣・ワイン会）
# ② 貴社から当社への送客：ワインマイレージ（オーナー様のワインの購入・お預かり・ファンド）
OWN = [1600, 2000, 2500]             # オーナー数の仮定（2026/9末1,357名→年＋約400名。26/3期は＋413名）
BUY_R, BUY_UNIT = [0.03, 0.06, 0.10], 2.0       # ご紹介いただくオーナー様の割合・1人 年200万円のご購入
FUND_R, FUND_UNIT = [0.01, 0.03, 0.05], 10.0    # ファンドに参加する割合・1人1,000万円
AZ_UNIT, AZ_FEE = 10.0, 0.0275                  # 預かり残高 1人1,000万円・管理手数料 年2.75%
BUYERS = [round(o * r) for o, r in zip(OWN, BUY_R)]
FUNDERS = [round(o * r) for o, r in zip(OWN, FUND_R)]
BUY = [n * BUY_UNIT for n in BUYERS]
FUND = [n * FUND_UNIT for n in FUNDERS]
AZ = [n * AZ_UNIT for n in BUYERS]
FEE2 = [a * AZ_FEE for a in AZ]
R2 = [a + b + c for a, b, c in zip(BUY, FUND, FEE2)]
# ③ 余市・北海道の共同プロジェクト（貴社の新拠点にTMレストランを常設＋ワインバー＋ワイナリー）
SITE_CT = 50 * 100                   # 1拠点の契約高 50億円（貴社の実績 約94億円/拠点の約半分）
SELL = [0, 1, 2]                     # その年に販売を始める拠点（余市→北海道2拠点目）
CT3 = [n * SITE_CT for n in SELL]
FEE3 = [n * 100 for n in SELL]       # 企画・監修フィー 1拠点1億円（販売開始の年度）
REST = [0, 0, 300]                   # TMレストラン（常設、宿泊者＋外来）年3.0億円＝ブラッスリー地方店の満年度と同水準
BAR = [0, 0, 50]                     # ワインバー 年0.5億円
WINERY = [0, 0, 30]                  # ワイナリー（見学・醸造体験・ワイン販売）年0.3億円（植樹から数年は委託醸造）
CEL3 = [0, 0, 50]                    # 開業時のワインセラー 1拠点5,000万円
R3 = [a + b + c + d + e for a, b, c, d, e in zip(FEE3, REST, BAR, WINERY, CEL3)]
# ④ 当社から貴社への送客と相互購入（ワインマイレージ・CLUBの自動付与）
REF_N = [5, 10, 20]                  # 当社のお客様から貴社へのご紹介（名）
UP_N = [2, 5, 10]                    # ワイン会から生まれる買い増し・ご紹介（件）
CT4 = [(a + b) * PER_OWNER for a, b in zip(REF_N, UP_N)]
CLUB_N = [b + r for b, r in zip(BUYERS, REF_N)]     # 相互購入した方（ワインを買ったオーナー様＋家を買った当社のお客様）にCLUBを自動付与
CLUB_USE = 0.20                      # 提携レストランのご利用 1人 年4回×2名×2.5万円＝20万円
R4 = [n * CLUB_USE for n in CLUB_N]
CAC_NOTA = 4700 / 2 / 413            # 貴社の新規オーナー1人あたりのマーケティング費（百万円）≒5.7
REF_MILE = PER_OWNER * 0.005         # ご紹介の特典（マイル）契約高の0.5%≒0.35
TOT = [a + b + c + d for a, b, c, d in zip(R1, R2, R3, R4)]
GP = [ch * 0.40 + wk * 0.30 + b * 0.20 + f * 0.20 + fe * 0.90 + f3 * 0.90 + rs * 0.20 + br * 0.30 + wy * 0.30 + c3 * 0.20 + r4 * 0.30
      for ch, wk, b, f, fe, f3, rs, br, wy, c3, r4 in zip(CHEF, WKAI, BUY, FUND, FEE2, FEE3, REST, BAR, WINERY, CEL3, R4)]
CT_ALL = [a + b for a, b in zip(CT3, CT4)]
GUEST1 = NOTA1                       # （互換）貴社の売上（ワイン・ウイスキー）
# 12/6夜 中野さん：林さんのチームとバッティングしないよう、ワインを本流に組み替え。料理人の派遣はやめ、TMのブランドイベントに限る
TMEV_N = [12, 24, 36]                # ティエリーマルクスのブランドイベント（回）×20万円（シェフ2名）
TMEV = [n * 0.20 for n in TMEV_N]
R1n = R2                             # ① ワインの所有（購入・ファンド・管理手数料）
R2n = [a + b for a, b in zip(WKAI, TMEV)]   # ② ワイン会・TMイベント（セラーは貴社の売上）
TOT = [a + b + c + d for a, b, c, d in zip(R1n, R2n, R3, R4)]
GP = [b * 0.20 + f * 0.20 + fe * 0.90 + wk * 0.30 + te * 0.40 + f3 * 0.90 + rs * 0.20 + br * 0.30 + wy * 0.30 + c3 * 0.20 + r4 * 0.30
      for b, f, fe, wk, te, f3, rs, br, wy, c3, r4 in zip(BUY, FUND, FEE2, WKAI, TMEV, FEE3, REST, BAR, WINERY, CEL3, R4)]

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
s = new_slide("市場の大きさ：ワインと、上質な滞在", "国内のワインは年31万kℓ・輸入だけで約2,500億円。純金融資産1億円以上は165万世帯・469兆円", band_size=12.5)
MK = [("ワインの市場", COPPER, [("31万kℓ（約4.2億本）", "国内のワイン（果実酒）の供給。うち3分の2が輸入（2023年度、国税庁）"),
                               ("約2,500億円", "ワインの輸入額（2025年、輸入価格ベース。税関データの業界集計）。店頭・飲食店の売価ではこの数倍"),
                               ("1,245万本", "日本向けのシャンパーニュ出荷（2024年）。米国・英国に次ぐ世界3位（本数）"),
                               ("約300億ユーロ", "世界の高級ワイン市場（約5兆円、Moore Global 2025）")]),
      ("お客様層と滞在の市場", NAVY2, [("165万世帯・469兆円", "純金融資産1億円以上の世帯（2023年、野村総研）。2019年から＋25%"),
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
tb(s, 0.55, 4.66, 8.9, 0.3, [[("家とワインは、時間で価値が育つ「所有」。", {"b": True}), ("当社の管理ワイン（時価30.7億円）は輸入額の約1%。貴社と組めば一気に広げられます。", {})]],
   size=10, color=NAVY)
src(s, "出典：国税庁「酒税課税状況表」（果実酒、JETRO資料）、The Drinks Business（2026年3月、日本のワイン輸入）、Maisons de Champagne「Exports 2024」、Moore Global（2025年）、"
       "野村総合研究所・レジャー白書2025・観光庁（いずれも貴社目論見書の引用）、JNTO「高付加価値旅行市場調査」（2025年6月）。")
notes(s, "ワインの輸入額だけで年約2,500億円、売価ベースではその数倍。シャンパーニュは日本が世界3位。一方、富裕層は165万世帯・469兆円で増え続けている。"
         "家とワインはどちらも富裕層の『所有』。当社が管理するワインは時価30.7億円で、輸入額の約1%しかない。貴社と組めばここを一気に広げられる。")

# ═══ 6. 両社のお客様 ═══
s = new_slide("両社のお客様：「所有」を楽しむ、同じ方々", "当社の大口のお客様の1件平均2,280万円は、貴社の年10泊（2,000万円前後）と同じ価格帯です", band_size=12.5)
CU = [("NOT A HOTEL様のお客様", COPPER, [("1,357名", "オーナー様（2026年9月末）。1年で＋413名（26/3期）"),
                                       ("約6,900万円", "オーナー様1人あたりの契約高（累計939億円）"),
                                       ("330億円", "契約高（2026年3月期）。4〜9月だけで193億円"),
                                       ("43.7%", "新規契約のうち、買い増し・ご紹介の割合"),
                                       ("60%", "50歳未満のオーナー様の割合")]),
      ("WineBankのお客様", NAVY2, [("1,000名超", "ワイン愛好家の会員。提携レストラン26店舗"),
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

# ═══ 7. 4つのシナジー（12/6 組み替え） ═══
X0, CW = 0.35, 6.42                          # 本文の幅（右に写真の列）
W6 = [1.45, 2.86, 0.70, 0.70, 0.71]


def photos(s, names, x=6.95, y0=1.10, y1=4.97, gap=0.06):
    n = len(names); h = (y1 - y0 - gap * (n - 1)) / n
    for k, nm in enumerate(names):
        pic(s, nm, x, y0 + k * (h + gap), 10 - x, h)


def chips2(s, items, y=1.22, h=0.60):
    n = len(items); w = (CW - 0.10 * (n - 1)) / n
    for k, (h_, b_) in enumerate(items):
        x = X0 + k * (w + 0.10)
        rect(s, x, y, w, h, fill=CARD)
        rect(s, x, y, 0.05, h, fill=COPPER)
        tb(s, x + 0.13, y + 0.05, w - 0.18, 0.24, h_, size=9, bold=True, color=NAVY)
        tb(s, x + 0.13, y + 0.29, w - 0.18, 0.30, b_, size=7, color=GREY, space=1.12)


def qtable2(s, y, rows, totals, rh=0.27, size=8):
    """rows: [名前, 前提, 1年目, 2年目, 3年目, 区分（当社/貴社/参考）]。totals: [(ラベル, [値], 色)]"""
    rr = [["施策", "前提（根拠）"] + YR] + [list(r[:5]) for r in rows] + [[lab, ""] + list(v) for lab, v, _ in totals]
    st = {}
    for i, r in enumerate(rows, 1):
        st[(i, 1)] = dict(align=PP_ALIGN.LEFT, color=GREY, size=size - 0.5)
        st[(i, 0)] = dict(bold=True, color=COPPER if r[5] == "貴社" else NAVY)
    for j, (_, _, col) in enumerate(totals):
        i = len(rows) + 1 + j
        st[(i, None)] = dict(fill=BEIGE, bold=True, color=col)
    hs = [rh] + [rh * 1.05] * len(rows) + [rh] * len(totals)
    table(s, X0, y, W6, hs, rr, size=size, styles=st)
    return y + sum(hs)


def targets2(s, y, l1, v1, l2, v2, h=0.52):
    a = rect(s, X0, y, 3.13, h, fill=NAVY2)
    boxtext(a, [[(l1, {"sz": 8})], [(v1, {"sz": 14.5, "b": True, "c": SAND})]], color=WHITE, space=1.05)
    b = rect(s, X0 + 3.23, y, 3.19, h, fill=COPPER)
    boxtext(b, [[(l2, {"sz": 8})], [(v2, {"sz": 14.5, "b": True})]], color=WHITE, space=1.05)



# ═══ 7. 棲み分け（12/6 中野さん：林さんとバッティングしない・敬意。designing.jp の林さんインタビュー 2025/11/26 を踏まえた表現） ═══
# 林さんの言葉：「当たり前を当たり前に」「料理人の個性・能力を発揮できる環境」「仕組みに任せる部分と人が担う部分を線引きし、料理人は料理に、サービスはサービスに集中」
# 「仕組みでできることは誰でもできる。価値が出るのは人と人の接点」→ 当社は“人の領域”に入らず、ワインの裏側を仕組みで支える側に立つ。「喧嘩しない」「標準化」は使わない
s = new_slide("料理とサービスは林さんのチーム、ワインの裏側は当社", "人が担うところは人に、仕組みに任せられるところは仕組みに。料理人とサービスの方が、お客様に向き合う時間を増やします", band_size=11)
pic(s, "tm_dish.jpg", 0.35, 1.25, 2.0, 1.45)
pic(s, "cellar_lit.jpg", 7.65, 1.25, 2.0, 1.45)
L_ = rect(s, 2.50, 1.25, 2.40, 1.45, fill=NAVY2)
boxtext(L_, [[("NOT A HOTEL様", {"sz": 9.5})], [("林さんのチーム", {"sz": 14, "b": True})], [("人が主役。料理人の個性が活きる", {"sz": 9.5, "c": SAND})]], color=WHITE, space=1.2)
R_ = rect(s, 5.10, 1.25, 2.40, 1.45, fill=COPPER)
boxtext(R_, [[("WineBank", {"sz": 9.5})], [("ワインの裏側", {"sz": 14, "b": True})], [("前に出ず、仕組みで支える", {"sz": 9.5})]], color=WHITE, space=1.2)
tb(s, 4.85, 1.75, 0.30, 0.4, "×", size=16, bold=True, color=COPPER, align=PP_ALIGN.CENTER)
rows = [["", "林さんのチーム（いまのまま）", "WineBank（上乗せ）"],
        ["強み", "当たり前を磨き続ける料理とサービス。料理人の個性が活きる場", "ワインの仕入れ・保管・運用・売買を一社で（管理ワイン30.7億円）"],
        ["日々の食事・ワイン", "料理人・サービス、日々のワインの選定と仕入れはこれまでどおり", "置き換えません"],
        ["当社が足すもの", "―", "資産として持つワイン、ハウスのセラー、お預かり・売却"],
        ["新しい拠点", "料理とサービスでつくる滞在の体験", "ティエリーマルクス：林さんのチームにない海外ブランド"]]
st = {(i, 0): dict(bold=True, align=PP_ALIGN.CENTER, fill=BEIGE) for i in range(1, 5)}
st.update({(i, 1): dict(align=PP_ALIGN.LEFT) for i in range(1, 5)})
st.update({(i, 2): dict(align=PP_ALIGN.LEFT, color=COPPER, bold=True) for i in range(1, 5)})
table(s, 0.35, 2.85, [1.55, 3.85, 3.90], [0.28, 0.36, 0.36, 0.36, 0.36], rows, size=8.5, styles=st)
tb(s, 0.35, 4.65, 9.3, 0.35, [[("林さんのチームが磨き続けてこられた料理とサービスは、そのままに。", {"b": True}),
                              ("当社は前に出ず、ワインの品質・保管・価格という“当たり前”を仕組みで守り、オーナー様の「もう一つの所有」を支えます。", {})]],
   size=9, color=NAVY, space=1.25)
src(s, "当社の数値は2026年9月末の社内推計。")
notes(s, "林さんのチームは、人が主役で料理人の個性が活きる食体験（林さん：仕組みに任せる部分と人が担う部分を線引きし、料理人は料理に、サービスはサービスに集中できるのがNOT A HOTELの可能性）。"
         "当社は人の領域には入らず、前に出ないで、ワインの仕入れ・保管・運用・売買という裏側を仕組みで支える。だから重ならない。セラーの売上は貴社の売上になり、林さんの言う『お客様の喜び→利益→メンバーへの還元』の循環にも乗る。"
         "日々の食事や料理人、日々のワインの選定は今のまま林さんのチームに。当社は資産としてのワインとセラー、預かり・売却で上乗せする。"
         "ティエリーマルクスは林さんのチームにない海外ブランド。新しい拠点の選択肢の一つとして、運営は林さんのチームと相談。敬意をもって、置き換えではないことをはっきり伝える。口頭でも『喧嘩しない』『標準化』『仕組み化で効率』は使わない（林さんは属人性の排除より“人を諦めない”を大事にしている）。"
         "江藤さん（Co-CEO）：『やりたいことに、裏側を合わせる』。当社の“ワインの裏側”はこの言葉に重なる。『富裕層向けではない』『平準化された“ちょうどいい”ものは作らない』『価値観を共有できる仲間か（ファミリー）』を大事にしているので、数字より先に、所有を楽しむ価値観と、作り手（生産者・料理人）への敬意を伝える。数字は目安として後から。")

# ═══ 8. 4つのシナジー（ワインが本流） ═══
s = new_slide("NOT A HOTEL様と一緒に作りたいもの", f"ワインを本流に4つのシナジーで、3年目に貴社の契約高を年{CT_ALL[2] / 100:.0f}億円超、当社の売上を約{TOT[2] / 100:.0f}億円上乗せします", band_size=11.5)
SYN = [("ワインを「所有する」\n楽しみを、オーナー様に", "ワインの購入・お預かり・ファンド・売却。貴社から当社へのご紹介", R1n[2], f"オーナー様の預かりワイン {oku(AZ[2], 0)}億円", "cellar_lit.jpg"),
       ("ハウスに\nワイン・ウイスキーのセラー", "資産性のあるファインワインと希少ウイスキー。ティエリーマルクスのイベントも", R2n[2], f"ワイン・ウイスキー売上 ＋{oku(NOTA1[2])}億円", "whisky_glass.jpg"),
       ("余市・北海道で\nワインを目的に訪れる拠点を", "ワイナリー・ワインバーと、ティエリーマルクスのレストランを常設", R3[2], f"契約高 ＋{oku(CT3[2], 0)}億円/年", "vineyard_yoichi.jpg"),
       ("当社から貴社へ：\n相互送客とCLUB", "当社のお客様のご紹介。家とワインを相互に買った方にCLUBを自動付与", R4[2], f"契約高 ＋{oku(CT4[2], 0)}億円/年", "bottles_hero.jpg")]
for k, (h_, b_, v3, nota, img) in enumerate(SYN):
    x = 0.30 + (k % 2) * 4.75; y = 1.25 + (k // 2) * 1.75
    rect(s, x, y, 4.55, 1.62, fill=CARD)
    pic(s, img, x, y, 1.20, 1.62)
    numdot(s, x + 1.30, y + 0.12, k + 1, d=0.36, size=12)
    tb(s, x + 1.72, y + 0.10, 1.65, 0.55, h_, size=10, bold=True, color=NAVY, space=1.1)
    tb(s, x + 1.32, y + 0.72, 2.05, 0.85, b_, size=7.8, color=GREY, space=1.2)
    kb = rect(s, x + 3.45, y + 0.12, 1.02, 1.38, fill=WHITE, line=SAND, lw=0.75)
    boxtext(kb, [[("当社の売上（3年目）", {"sz": 6, "c": GREY})], [(oku(v3), {"sz": 16, "b": True, "c": NAVY})], [("億円", {"sz": 6.5, "c": GREY})],
                 [("貴社側（3年目）", {"sz": 6, "c": GREY})], [(nota, {"sz": 6.8, "b": True, "c": COPPER})]], space=1.05, margin=0.03)
tb(s, 0.30, 4.78, 9.4, 0.25, [[("3年目の合計：当社の売上 ", {}), (f"約{TOT[2] / 100:.0f}億円", {"b": True, "c": NAVY, "sz": 12}),
                               ("　／　貴社の契約高 ", {}), (f"＋約{CT_ALL[2] / 100:.0f}億円/年", {"b": True, "c": COPPER, "sz": 12}),
                               ("・ワイン・ウイスキーの売上 ", {}), (f"＋約{NOTA1[2] / 100:.0f}億円/年", {"b": True, "c": COPPER, "sz": 12})]], size=10, color=NAVY)
src(s, SRC)
notes(s, "ワインが本流。①オーナー様のワインの所有（購入・預かり・ファンド・売却）、②ハウスのセラー、③余市・北海道のワインを目的にした拠点、④相互送客。"
         "日々の食事・料理人はこれまでどおり林さんのチームで、当社は置き換えない。ティエリーマルクスはイベントと新拠点の常設レストランに限る。")

# ═══ 9. シナジー①（ワインの所有＝本流） ═══
s = new_slide("シナジー①　ワインを「所有する」楽しみを、オーナー様に", f"貴社からご紹介いただいたオーナー様に、ワインの購入・お預かり・売却を。3年目にお預かり{oku(AZ[2], 0)}億円", band_size=11.5)
photos(s, ["cellar_lit.jpg", "bottles_cases.jpg"])
chips2(s, [("買う", "インポーター直取引の正規品を、適正な価格で"), ("預ける", "温度・湿度を管理し、保険付きで保管"),
           ("飲む・贈る", "飲みごろには拠点やご自宅へ"), ("売る・増やす", "オークション、ワインのファンド")])
tb(s, X0, 1.88, CW, 0.2, f"前提：オーナー様 1,357→{OWN[0]:,}→{OWN[1]:,}→{OWN[2]:,}名のうち、ご紹介 3→6→10%（{BUYERS[0]}→{BUYERS[2]}名）。1人 約6,900万円",
   size=7.8, bold=True, color=NAVY)
rows = [["ワインのご購入", "1人 年200万円（契約高6,900万円の約3%）", *[f0(v) for v in BUY], "当社"],
        ["ワインのファンド", f"オーナー様の1→3→5%（{FUNDERS[0]}→{FUNDERS[2]}名）×1,000万円", *[f0(v) for v in FUND], "当社"],
        ["管理手数料", "お預かり 1人1,000万円×年2.75%", *[f0(v) for v in FEE2], "当社"],
        ["（参考）お預かりするワイン", "ご購入いただいた方の残高の合計", *[f0(v) for v in AZ], "参考"]]
yb = qtable2(s, 2.12, rows, [("当社の売上", [f0(v) for v in R1n], NAVY)])
tb(s, X0, yb + 0.02, CW, 0.2, "作り手の物語と熟成の時間で、価値が育つ所有。所有権と値上がり益の大半はお客様に。手放すときはオークションで（9月は落札率99%）", size=7, color=GREY)
targets2(s, 4.42, "当社の売上（3年目）", f"約{oku(R1n[2])}億円", "オーナー様のワイン資産（3年目）", f"約{oku(AZ[2], 0)}億円をお預かり")
src(s, SRC)
notes(s, "本流はワインの所有。家と同じように、ワインも持つ・預ける・飲む・売る。オーナー様の1割が年200万円を購入し1,000万円を預けると、3年目にお預かり25億円（当社の今の13.3億円に加わり約3倍）。"
         "ファンドは5%の方が1,000万円ずつ。日々のワインの選定（林さんのチーム）には触れず、資産として持つワインだけを当社が担う。")

# ═══ 10. シナジー②（セラー＋TMイベント） ═══
s = new_slide("シナジー②　ハウスに、ワイン・ウイスキーのセラーを", f"資産性のあるファインワインと希少ウイスキーを各ハウスに。3年目に貴社の売上＋{oku(NOTA1[2])}億円", band_size=11.5)
photos(s, ["whisky_glass.jpg", "tm_dish.jpg"])
chips2(s, [("ワインのセラー（貴社の売上）", "ファインワイン 1本10万円。当社が選定・お届け"),
           ("ウイスキー（貴社の売上）", "神居ウイスキー、山崎12年など 平均3万円"),
           ("TMのイベント（当社の売上）", "ティエリーマルクスのブランドイベント 1回20万円")])
tb(s, X0, 1.88, CW, 0.2, f"前提：開業ハウス 44→{HOUSES[0]}→{HOUSES[1]}→{HOUSES[2]}、稼働率79.1%（貴社の実績）→ 年間の宿泊 {NIGHTS[0]:,.0f}→{NIGHTS[1]:,.0f}→{NIGHTS[2]:,.0f}泊",
   size=7.8, bold=True, color=NAVY)
rows = [["セラーのワイン", "1泊0.1→0.2→0.3本×1本10万円", *[f0(v) for v in WINE1], "貴社"],
        ["セラーのウイスキー", "1泊0.1→0.15→0.2本×平均3万円", *[f0(v) for v in WSK1], "貴社"],
        ["オーナー様のワイン会", "12→24→36回、1回20名×5万円", *[f0(v) for v in WKAI], "当社"],
        ["TMのブランドイベント", "12→24→36回×20万円（シェフ2名、年数回の特別な会）", *[f0(v) for v in TMEV], "当社"]]
yb = qtable2(s, 2.12, rows, [("貴社の売上", [f0(v) for v in NOTA1], COPPER), ("当社の売上", [f0(v) for v in R2n], NAVY)])
targets2(s, 4.42, "当社の売上（3年目）", f"約{oku(R2n[2])}億円", "貴社の売上（3年目。今の飲食等は年6.6億円）", f"＋約{oku(NOTA1[2])}億円/年")
src(s, SRC + " 日々の料理・料理人と、日々のワインの選定はこれまでどおり（置き換えない）。セラーは資産性のあるワイン・ウイスキーに限る。")
notes(s, "セラーは、日々のワインとは別に、資産性のあるファインワイン（1本10万円）と希少ウイスキー（神居、山崎12年など平均3万円）。宿泊中に開けていただく分は貴社の売上。"
         "料理人の派遣は林さんのチームの領域なので、当社はティエリーマルクスのブランドイベント（年数回の特別な会）に限る。")

# ═══ 11. シナジー③（余市・北海道） ═══
s = new_slide("シナジー③　余市・北海道で、ワインを目的に訪れる拠点を", "拠点から、余市というワインの地域へ。ワイナリーとワインバー、ティエリーマルクスのレストランを常設。1拠点で契約高50億円", band_size=11.5)
photos(s, ["vineyard_yoichi.jpg", "bar_glasses.jpg"])
chips2(s, [("ワイナリー", "余市のぶどうで醸造。見学・醸造体験・オーナー様だけのワイン"),
           ("ワインバー", "世界のファインワインと日本ワイン、神居ウイスキー"),
           ("TMレストラン（常設）", "林さんのチームにない海外ブランドで、宿泊者と外来に")])
rows = [["貴社の契約高", "1拠点50億円（実績94億円/拠点の約半分）。余市→北海道2拠点目", *[f0(v) for v in CT3], "貴社"],
        ["企画・監修フィー", "販売開始の年度に1拠点1億円（契約高の2%）", *[f0(v) for v in FEE3], "当社"],
        ["ワイナリー", "見学・醸造体験・販売 年0.3億円（当初は委託醸造）", *[f0(v) for v in WINERY], "当社"],
        ["ワインバー", "年0.5億円", *[f0(v) for v in BAR], "当社"],
        ["開業時のワインセラー", "1拠点5,000万円", *[f0(v) for v in CEL3], "当社"],
        ["TMレストラン（常設）", "年3.0億円（ブラッスリー地方店の満年度と同水準）", *[f0(v) for v in REST], "当社"]]
yb = qtable2(s, 1.92, rows, [("当社・TMの売上", [f0(v) for v in R3], NAVY)])
targets2(s, 4.42, "当社・TMの売上（3年目）", f"約{oku(R3[2])}億円", "貴社の契約高（〜3年目の累計）", f"＋約{oku(sum(CT3), 0)}億円")
src(s, SRC + " 1号拠点の開業は3年目を想定。レストランの運営体制は、林さんのチームとご相談のうえで決めたい。")
notes(s, "余市・北海道を前提に、ワインを目的に訪れる拠点。ワイナリーとワインバーが主役で、ティエリーマルクスのレストランは林さんのチームにない海外ブランドとして常設。"
         "運営体制は林さんのチームと相談して決めたい、と敬意をもって伝える。貴社の1拠点あたり累計契約高は約94億円で、その半分の50億円でも2拠点で100億円。")

# ═══ 12. シナジー④ ═══
s = new_slide("シナジー④　当社から貴社へ：相互送客とWineBank CLUB", f"当社のお客様のご紹介と、家とワインの相互購入で、3年目に貴社の契約高を年＋{oku(CT4[2], 0)}億円", band_size=11.5)
photos(s, ["cellar_shop.jpg", "bottles_hero.jpg"])
chips2(s, [("当社から貴社へのご紹介", "会員1,000名超、アピシウスの来店 年15,000名超から"),
           ("家⇔ワインの相互購入", "家を買った当社のお客様、ワインを買ったオーナー様"),
           ("WineBank CLUBを自動付与", "都内の提携レストランで優遇（優先予約・特別メニューなど）")])
tb(s, X0, 1.88, CW, 0.36, [[(f"送客の効率：貴社の新規オーナー1人あたりのマーケティング費は約{CAC_NOTA * 100:.0f}万円（2年で約47億円÷年約410名）。", {}),
                             (f"当社からのご紹介の特典は契約高の0.5%（約{REF_MILE * 100:.0f}万円）＝約{CAC_NOTA / REF_MILE:.0f}分の1", {"b": True, "c": COPPER})]],
   size=7.8, color=NAVY, space=1.15)
rows = [["当社のお客様のご紹介", "会員1,000名超の0.5%→1%→2%（5→10→20名）×契約高6,900万円", *[f0(v * PER_OWNER) for v in REF_N], "貴社"],
        ["ワイン会からの買い増し・ご紹介", f"ワイン会{WK_N[0]}→{WK_N[2]}回から 2→5→10件×6,900万円", *[f0(v * PER_OWNER) for v in UP_N], "貴社"],
        ["CLUBの自動付与（人）", "ワインを買ったオーナー様＋家を買った当社のお客様", *[f"{n}名" for n in CLUB_N], "参考"],
        ["提携レストランのご利用", "1人 年4回×2名×2.5万円（当社グループの売上）", *[f"{v:,.0f}" for v in R4], "当社"]]
yb = qtable2(s, 2.30, rows, [("貴社の契約高（上の2つ）", [f0(v) for v in CT4], COPPER)])
targets2(s, 4.42, "当社グループの売上（3年目）", f"約{oku(R4[2])}億円", "貴社の契約高（3年目）", f"＋約{oku(CT4[2], 0)}億円/年")
src(s, SRC + " マーケティング費は目論見書の手取金の使途（2028・2029年3月期で約47億円）。")
notes(s, f"当社のお客様（会員1,000名超、アピシウスの来店 年15,000名超）から年20名をご紹介できれば、契約高で約14億円。ワイン会からの買い増し・ご紹介が年10件で約7億円。"
         f"貴社の新規オーナー1人あたりのマーケティング費は約{CAC_NOTA * 100:.0f}万円。当社からの紹介は特典（契約高の0.5%、約{REF_MILE * 100:.0f}万円）で済む。"
         "家とワインを相互に買った方には、WineBank CLUBを自動で付与し、都内の提携レストランで優遇。")

# ═══ 13. 目指す数字のまとめ ═══
s = new_slide("4つのシナジーで目指す数字", f"3年目に、貴社の契約高を年＋約{CT_ALL[2] / 100:.0f}億円・ワイン・ウイスキーの売上を年＋約{NOTA1[2] / 100:.0f}億円。当社の売上は約{TOT[2] / 100:.0f}億円", band_size=11.5)
rows = [["百万円", "当社の売上 1年目", "2年目", "3年目", "貴社の契約高 3年目", "貴社の売上（ワイン・ウイスキー）3年目"],
        ["① ワインの所有（貴社→当社）", *[f0(v) for v in R1n], "―", "―"],
        ["② ハウスのセラー・イベント", *[f0(v) for v in R2n], "―", f0(NOTA1[2])],
        ["③ 余市・北海道の拠点", *[f0(v) for v in R3], f0(CT3[2]), "―"],
        ["④ 相互送客・CLUB（当社→貴社）", *[f0(v) for v in R4], f0(CT4[2]), "―"],
        ["合計", *[f0(v) for v in TOT], f0(CT_ALL[2]), f0(NOTA1[2])],
        ["　当社の粗利（目安）", *[f0(v) for v in GP], "", ""]]
st = {(i, 0): dict(bold=True) for i in range(1, 5)}
st[(5, None)] = dict(fill=BEIGE, bold=True); st[(6, None)] = dict(fill=BEIGE)
for i in range(1, 7):
    st[(i, 4)] = dict(color=COPPER, bold=True, fill=BEIGE if i >= 5 else WHITE)
    st[(i, 5)] = dict(color=COPPER, bold=True, fill=BEIGE if i >= 5 else WHITE)
table(s, 0.40, 1.25, [2.85, 1.0, 1.0, 1.0, 1.5, 1.85], [0.40, 0.34, 0.34, 0.34, 0.34, 0.34, 0.30], rows, size=9, styles=st)
tb(s, 0.40, 3.75, 9.2, 1.25,
   [[("数字の考え方", {"b": True, "c": COPPER})],
    [("・貴社の実績（契約高330億円/年、オーナー様1,357名・1人6,900万円、44ハウス・稼働79.1%、1拠点あたり契約高 約94億円）から積み上げています。", {})],
    [(f"・3年目の貴社の契約高 ＋{CT_ALL[2] / 100:.0f}億円は、26/3期の330億円の約{CT_ALL[2] / 33044 * 100:.0f}%。宿泊中のワイン・ウイスキーの売上 ＋{NOTA1[2] / 100:.0f}億円は、今の飲食等の売上（年6.6億円）を上回ります。", {})],
    [("・日々の食事・料理人、日々のワインはこれまでどおりで、数字には含めていません。ハウス・オーナー様の増加（年＋20〜25ハウス、年＋約400名）は仮定です。", {})],
    [("・まずは1〜2拠点で試し、実績を見ながら数字を一緒に見直していきたいと考えています。", {})]],
   size=8, color=NAVY, space=1.25)
src(s, SRC)
notes(s, f"4つ合わせて、3年目に当社の売上約{TOT[2] / 100:.0f}億円・粗利約{GP[2] / 100:.0f}億円。貴社には契約高で年{CT_ALL[2] / 100:.0f}億円超、宿泊中のワイン・ウイスキーの売上で年{NOTA1[2] / 100:.0f}億円。"
         "日々の食事・料理人・日々のワインは林さんのチームのままで、数字には入れていない。")


# ═══ 12. 進め方 ═══
s = new_slide("一緒に始めること", "まずは小さく始め、手応えを確かめながら、関係を深めていきたいと考えています", band_size=12.5)
STEP = [("STEP 1（1年目）", "まずは体験から", "数拠点でワイン・ウイスキーのセラーを試行し、ワイン会を月1回。オーナー様の反応を一緒に確かめる", f"当社売上 約{TOT[0] / 100:.1f}億円"),
        ("STEP 2（2年目）", "全拠点に広げる", "全ハウスにセラー。ワインの購入・お預かり・ファンド、CLUBの特典をオーナー様に。余市の1拠点目の販売", f"当社売上 約{TOT[1] / 100:.0f}億円"),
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
print("R1n", [round(v) for v in R1n], "R2n", [round(v) for v in R2n], "NOTA1", [round(v) for v in NOTA1], "R3", R3, "R4", [round(v,1) for v in R4], "TOT", [round(v) for v in TOT], "GP", [round(v) for v in GP], "CT", CT_ALL)
