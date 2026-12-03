# -*- coding: utf-8 -*-
"""NOT A HOTEL様 ご提案資料（2026/12/11 先方本社でのミーティング用）
濱渦様へのメッセージ（12/2、岡田さんがマージして送付）と、シナジーの整理（NOTA資本業務提携_子会社化の検討_20261130.md）を合体。
方向性（想い・シナジー・進め方）までにとどめ、数字・時期・スキームの詳細は載せない。話す要点はスピーカーノート。
使い方: python3 build_nota_proposal.py <会社案内テンプレートpptx> <出力pptx>"""
import os, sys, copy
from lxml import etree
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SIMPLE = os.path.join(HERE, "..", "20261115_シンプル版_WineBank＋カンテサンス")
TPL, OUT = sys.argv[1], sys.argv[2]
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

# ═══ 5. 4つのシナジー ═══
s = new_slide("NOT A HOTEL様と一緒に作りたいもの", "4つのシナジーで、オーナー様の「所有する歓び」を食とワインで深めます", band_size=12.5)
SYN = [("オーナー様の体験に\n「食とワイン」を加える", "拠点・クラブハウスのワインセラー、ワイン会、シェフによるプライベートダイニング"),
       ("ワインを「所有する」\n楽しみを共有する", "購入したワインを最適な環境で預かり、飲む・贈る・売るまでをお手伝い"),
       ("ワインと食を目的に訪れる\n拠点の共同開発", "NOT A HOTEL様の仕組みと、ティエリーマルクスの料理・WineBankのワインを掛け合わせる"),
       ("会員・コミュニティの\nつながりを広げる", "オーナー様のコミュニティと、WineBank CLUB・ワインマイル・ワインイベントをつなぐ")]
for k, (h_, b_) in enumerate(SYN):
    x = 0.55 + (k % 2) * 4.55; y = 1.35 + (k // 2) * 1.95
    rect(s, x, y, 4.35, 1.75, fill=CARD)
    numdot(s, x + 0.25, y + 0.25, k + 1, d=0.55, size=18)
    tb(s, x + 1.00, y + 0.25, 3.15, 0.65, h_, size=13, bold=True, color=NAVY, space=1.15)
    tb(s, x + 1.00, y + 0.95, 3.15, 0.75, b_, size=10.5, color=GREY, space=1.3)
notes(s, "4つのシナジーの全体像。次のページから1つずつ。")

# ═══ 6. シナジー① ═══
s = new_slide("シナジー①　オーナー様の体験に「食とワイン」を加える", "滞在の価値を、食とワインで一段高めます", band_size=12.5)
pic(s, "tm_dish.jpg", 0, 1.10, 4.3, 4.37)
ITEMS = [("拠点・クラブハウスのワインセラー", "その土地と建築に合わせたワインの選定と、セラーの運営"),
         ("オーナー様向けのワイン会", "生産者を招いたメーカーズディナーや、希少ワインのテイスティング"),
         ("シェフによるプライベートダイニング", "ティエリーマルクス・アピシウスのシェフが、拠点で一夜限りの食卓を")]
for k, (h_, b_) in enumerate(ITEMS):
    y = 1.45 + k * 1.25
    numdot(s, 4.75, y, k + 1, d=0.40, size=13)
    tb(s, 5.35, y - 0.02, 4.2, 0.35, h_, size=13.5, bold=True, color=NAVY)
    tb(s, 5.35, y + 0.40, 4.2, 0.65, b_, size=11, color=GREY, space=1.3)
notes(s, "まずはここから一緒に始められる。拠点ごとのセラー、オーナー様向けのワイン会、シェフの派遣。既存の取引先様を置き換えるのではなく、上乗せの体験としてご提案。")

# ═══ 7. シナジー② ═══
s = new_slide("シナジー②　ワインを「所有する」楽しみを共有する", "NOT A HOTELの所有体験に、ワインという「もう一つの資産」を重ねます", band_size=12.5)
CYC = [("買う", "インポーター直取引の\n正規品を、適正な価格で"), ("預ける", "温度・湿度を管理した\nセラーで保管・保険付き"),
       ("飲む・贈る", "拠点やご自宅へお届け、\nワイン会・贈答にも"), ("売る", "オークション・\nマーケットプレイスで")]
for k, (h_, b_) in enumerate(CYC):
    x = 0.55 + k * 2.30
    c = rect(s, x + 0.30, 1.45, 1.55, 1.55, fill=NAVY2 if k != 1 else COPPER, shape=MSO_SHAPE.OVAL)
    boxtext(c, h_, size=16 if len(h_) <= 3 else 13, bold=True, color=WHITE)
    tb(s, x, 3.15, 2.15, 0.7, b_, size=11, color=NAVY, align=PP_ALIGN.CENTER, space=1.3)
    if k < 3:
        tb(s, x + 1.95, 2.05, 0.4, 0.35, "▶", size=14, bold=True, color=COPPER, align=PP_ALIGN.CENTER)
pic(s, "cellar_lit.jpg", 0.55, 4.05, 2.6, 1.25)
tb(s, 3.40, 4.10, 6.1, 1.2, [[("家と同じように、ワインも「持っているだけで楽しい」資産です。", {"b": True})],
                              [("オーナー様が選んだワインを私たちがお預かりし、飲みごろには拠点へ、手放すときはオークションへ。ワインの一生に、ずっと寄り添います。", {})]],
   size=11.5, color=NAVY, space=1.35)
notes(s, "WineBankは保管・管理・売買まで一気通貫。オーナー様の層は、ワインを資産として持つ方と重なる。NOT A HOTELの二次流通の考え方とも相性が良い。")

# ═══ 8. シナジー③ ═══
s = new_slide("シナジー③　ワインと食を目的に訪れる拠点の共同開発", "ワイン産地や温泉地に、これまでにない拠点を一緒につくります", band_size=12.5)
pic(s, "dining_view.jpg", 5.75, 1.10, 4.25, 4.37)
TRI = [("NOT A HOTEL様", "所有と運用の仕組み、建築・デザイン、オーナー様のネットワーク", NAVY2),
       ("ティエリーマルクス", "その土地の食材を生かす料理と、世界的なブランド", COPPER),
       ("WineBank", "ワインの仕入れ・セラー・会員、ワインを目的に訪れる理由", NAVY2)]
for k, (h_, b_, fill) in enumerate(TRI):
    y = 1.40 + k * 0.92
    bx = rect(s, 0.55, y, 1.75, 0.72, fill=fill, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    boxtext(bx, h_, size=11.5, bold=True, color=WHITE)
    tb(s, 2.45, y + 0.05, 3.1, 0.65, b_, size=10.5, color=NAVY, anchor=MSO_ANCHOR.MIDDLE, space=1.25)
    if k < 2:
        tb(s, 0.55, y + 0.70, 1.75, 0.22, "×", size=11, bold=True, color=COPPER, align=PP_ALIGN.CENTER)
tb(s, 0.55, 4.25, 5.0, 1.0, [[("当社はティエリーマルクスのブランドで、オーベルジュを構想しています。中野はトランプタワー・ワイキキで、ホテルコンドミニアムの販売に携わりました（1日の売上高でギネス記録）。", {})]],
   size=10.5, color=GREY, space=1.3)
notes(s, "オーベルジュ構想はNOT A HOTELの仕組みと一番噛み合う部分。立地・時期・スキームはこれから一緒に考えたい（今日は具体的な場所・数字は出さない）。中野のホテルコンドの経験も。")

# ═══ 9. シナジー④ ═══
s = new_slide("シナジー④　会員・コミュニティのつながりを広げる", "オーナー様同士の交流の場を、食とワインでさらに増やします", band_size=12.5)
L_ = rect(s, 0.55, 1.45, 3.30, 2.60, fill=NAVY2, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
boxtext(L_, [[("NOT A HOTEL", {"sz": 15, "b": True})], [("オーナー様のコミュニティ", {"sz": 11})], [("", {"sz": 6})],
             [("拠点・クラブハウス", {"sz": 11})], [("オーナー様同士のつながり", {"sz": 11})]], color=WHITE, space=1.3)
R_ = rect(s, 6.15, 1.45, 3.30, 2.60, fill=COPPER, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
boxtext(R_, [[("WineBank", {"sz": 15, "b": True})], [("ワイン愛好家の会員", {"sz": 11})], [("", {"sz": 6})],
             [("WineBank CLUB・ワインマイル", {"sz": 11})], [("ワイン会・オークション", {"sz": 11})]], color=WHITE, space=1.3)
c = rect(s, 4.20, 2.00, 1.60, 1.50, fill=WHITE, line=COPPER, lw=1.5, shape=MSO_SHAPE.OVAL)
boxtext(c, [[("食とワインで", {"sz": 10.5, "b": True})], [("つながる", {"sz": 10.5, "b": True})]], color=NAVY)
tb(s, 3.85, 2.55, 0.35, 0.4, "⇔", size=16, bold=True, color=COPPER, align=PP_ALIGN.CENTER)
tb(s, 5.80, 2.55, 0.35, 0.4, "⇔", size=16, bold=True, color=COPPER, align=PP_ALIGN.CENTER)
tb(s, 0.55, 4.35, 8.9, 0.8, [[("オーナー様向けの特典として、WineBank CLUBやワインマイルを。", {"b": True}),
                               ("ワイン会やオークションのイベントは、オーナー様同士が出会い、買い増しやご紹介が生まれる場にもなります。", {})]],
   size=11.5, color=NAVY, space=1.35)
notes(s, "NOT A HOTELはオーナー様の買い増し・紹介が多いコミュニティ型。ワイン会はコミュニティを強くする。WineBank側にも、感度の高いお客様との出会いになる。")

# ═══ 10. 進め方 ═══
s = new_slide("一緒に始めること", "まずは小さく始め、手応えを確かめながら、関係を深めていきたいと考えています", band_size=12.5)
STEP = [("STEP 1", "まずは体験から", "1〜2拠点で、オーナー様向けのワイン会・セラー運営を試行。オーナー様の反応を一緒に確かめる"),
        ("STEP 2", "サービスを広げる", "オーナー様向けのワインの保管・購入、CLUB・ワインマイルの特典。全拠点へ"),
        ("STEP 3", "拠点を一緒につくる", "ワインと食を目的に訪れる拠点の共同開発を検討")]
for k, (st, h_, b_) in enumerate(STEP):
    x = 0.55 + k * 3.05
    bx = rect(s, x, 1.40, 2.80, 2.30, fill=CARD)
    tb(s, x + 0.25, 1.58, 2.3, 0.3, st, size=11, bold=True, color=COPPER)
    tb(s, x + 0.25, 1.92, 2.3, 0.4, h_, size=15, bold=True, color=NAVY)
    tb(s, x + 0.25, 2.48, 2.35, 1.15, b_, size=10.5, color=GREY, space=1.3)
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

# ═══ 11. 結び ═══
s = blank()
pic(s, "bottles_cases.jpg", 0, 0, 10, 5.625)
shade(s, 0, 0, 10, 5.625, alpha=70)
tb(s, 0.8, 1.30, 8.4, 1.6, "まだ日本に根付いていない、\n食とワインの資産性を。", size=30, bold=True, color=WHITE, space=1.15)
tb(s, 0.8, 3.10, 8.4, 0.9, "ワイン業界のトップを、NOT A HOTEL様と一緒に目指したいと考えています。\n一度、ぜひ率直にディスカッションさせてください。", size=14, color=WHITE, space=1.4)
tb(s, 0.8, 4.60, 8.4, 0.3, "株式会社WineBank　代表取締役　中野 邦人", size=11, color=SAND)
notes(s, "最後にもう一度、想いを。次のステップ（試行する拠点・担当者・次回の日程）を決めて終わりたい。")

lst = pr.slides._sldIdLst
for el in list(lst)[:N_ORIG]:
    pr.part.drop_rel(el.get(R + "id")); lst.remove(el)
pr.core_properties.author = pr.core_properties.last_modified_by = "株式会社WineBank"
pr.core_properties.title = "NOT A HOTEL様 ご提案"
pr.save(OUT); print("saved", OUT, len(pr.slides))
