# -*- coding: utf-8 -*-
"""会社紹介（投資家様）p.39 に追加する1枚：マルハン様との協業案（ワインマイル × メンバーシップ／シティクラブ構想）。
デザインは p.40〜45 差し替え（../20261201_ニッセイ様_リカバリープラン差替）と同じヘルパーを使う。
使い方: python3 build_p39_maruhan.py <テンプレートpptx（12/8差し替え版など）> <出力pptx>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SIMPLE = os.path.join(HERE, "..", "20261115_シンプル版_WineBank＋カンテサンス")
TPL, OUT = sys.argv[1], sys.argv[2]
src = open(os.path.join(SIMPLE, "build_slides_simple.py"), encoding="utf-8").read()
argv0 = sys.argv; sys.argv = ["x", TPL, os.path.join(SIMPLE, "model_simple.json"), OUT]
exec(src[:src.index("\nNY = 5")]); sys.argv = argv0

s = new_slide("ご提案：ワインマイル × メンバーシップで、会員の社交場を共同でつくる",
              "お互いの顧客基盤と拠点を持ち寄り、ワイン・食・趣味でつながる富裕層のシティクラブへ", band_size=11.5)

def head(x, y, w, num, text):
    c = rect(s, x, y, 0.24, 0.24, fill=COPPER, shape=MSO_SHAPE.OVAL)
    boxtext(c, num, size=8, bold=True, color=WHITE, margin=0)
    tb(s, x + 0.30, y + 0.02, w - 0.30, 0.22, text, size=9.5, bold=True, color=NAVY2)

IMG = os.path.join(HERE, "img")
TOP = 1.20
# ── ① ワインマイル（左上）──
LX, LW = 0.40, 3.55
head(LX, TOP, LW, "1", "ワインマイル（2027年開始）")
rect(s, LX, TOP + 0.30, LW, 1.45, fill=CARD)
tb(s, LX + 0.12, TOP + 0.37, LW - 0.24, 0.34,
   [[("投資目的のお客様は購入後にワインを寝かせるだけで、接点が減りがち。オークションや飲食でワインを循環させ、接点を増やす", {})]],
   size=6.6, color=NAVY, space=1.1)
ey = TOP + 0.76
tb(s, LX + 0.12, ey, LW - 0.24, 0.14, "1,000万円のワインを購入した場合（年間）", size=6.4, bold=True, color=NAVY2)
for k, (lab, val, col) in enumerate([("管理料（2.75%）", "27.5万円", NAVY2), ("付与マイル（6%）", "60万マイル", COPPER), ("差し引き", "約3%分が残る", COPPER)]):
    bx = LX + 0.12 + k * 1.11
    b = rect(s, bx, ey + 0.17, 1.05, 0.40, fill=WHITE, line=LINE)
    boxtext(b, [[(lab, {"sz": 5.8, "c": GREY})], [(val, {"sz": 8 if k < 2 else 7.4, "b": True, "c": col})]], size=7, color=NAVY)
tb(s, LX + 0.12, ey + 0.62, LW - 0.24, 0.30,
   [[("使い道：", {"b": True, "c": COPPER}), ("系列レストラン、CLUB会費、イベント・ワイナリーツアー、ワインスクール、専門誌、ワインの購入・オークション。将来は系列外にも", {})]],
   size=6.3, color=NAVY, space=1.1)

# ── ② メンバーシップ（左下）──
Y2 = TOP + 1.82
head(LX, Y2, LW, "2", "メンバーシップ（WineBank CLUB）")
rect(s, LX, Y2 + 0.30, LW, 1.18, fill=CARD)
for k, (rk, amt, mile, fill, fc) in enumerate([("PRESTIGE", "100万円〜", "マイル4%", WHITE, NAVY2),
                                               ("GOLD", "500万円〜", "マイル5%", BEIGE, NAVY2),
                                               ("SIGNATURE", "1,000万円〜", "マイル6%", NAVY2, WHITE)]):
    bx = LX + 0.12 + k * 1.11
    b = rect(s, bx, Y2 + 0.38, 1.05, 0.44, fill=fill, line=LINE if fill == WHITE else None)
    boxtext(b, [[(rk, {"b": True, "sz": 7.6, "c": COPPER if k == 2 else fc})], [(amt + "・" + mile, {"sz": 5.8, "c": fc})]], size=7, color=fc)
tb(s, LX + 0.12, Y2 + 0.88, LW - 0.24, 0.60,
   [[("SIGNATURE会員の社交場：", {"b": True, "c": COPPER}), ("シティクラブのように会員同士が交流できる場に", {})],
    [("専門誌で裾野を広げる：", {"b": True, "c": COPPER}), ("ワイナートの承継で、生産者と愛好家・読者を会員に迎える", {})]],
   size=6.3, color=NAVY, space=1.15)

# ── ③ 協業イメージ（右・写真3枚）──
RX, RW = 4.15, 5.45
head(RX, TOP, RW, "3", "御社とつくる会員特典（案）　─ 会員パスポートひとつで")
cards = [("lounge_bar.jpg", "都心のメンバーズラウンジ",
          "銀座など都心に、日中はラウンジ・夜はワインバーとして使えるスペースを構築。メンバーシップのランクに応じて利用できる"),
         ("flagship_dining.jpg", "フラッグシップ施設の優待",
          "レストラン・ホテル・クルーザー・ゴルフ・人間ドックなど、両社のフラッグシップ施設で特別な優待を受けられる"),
         ("makers_dinner.jpg", "体験イベントへの優先案内",
          "国内外のワイナリーツアー、メーカーズディナー、著名シェフ・ソムリエとのプライベート体験に優先してご案内")]
CW, GAP = 1.75, 0.10
for k, (img, h1, body) in enumerate(cards):
    x = RX + k * (CW + GAP)
    rect(s, x, TOP + 0.30, CW, 3.00, fill=WHITE, line=LINE)
    s.shapes.add_picture(os.path.join(IMG, img), I(x), I(TOP + 0.30), I(CW), I(1.35))
    nb = rect(s, x + 0.10, TOP + 1.50, 0.28, 0.28, fill=COPPER, line=WHITE, lw=1.5, shape=MSO_SHAPE.OVAL)
    boxtext(nb, str(k + 1), size=9, bold=True, color=WHITE, margin=0)
    tb(s, x + 0.12, TOP + 1.84, CW - 0.24, 0.22, h1, size=8.2, bold=True, color=NAVY2)
    rect(s, x + 0.12, TOP + 2.10, 0.40, 0.025, fill=COPPER)
    tb(s, x + 0.12, TOP + 2.20, CW - 0.24, 1.05, body, size=7.5, color=NAVY, space=1.35)
tb(s, RX, TOP + 3.33, RW, 0.12, "写真はイメージ", size=5.5, color=GREY, align=PP_ALIGN.RIGHT)

# ── 下段：ご相談したいこと ──
BY = 4.68
rect(s, 0.40, BY, 9.20, 0.48, fill=WHITE, line=LINE)
rect(s, 0.40, BY, 0.05, 0.48, fill=NAVY2)
tb(s, 0.57, BY + 0.06, 1.70, 0.36, [[("ご相談したいこと", {"b": True, "sz": 8.5, "c": NAVY2})], [("共同で進める前に決めたい3点", {"sz": 6, "c": GREY})]], size=7, space=1.1)
for k, (h1, body) in enumerate([("運営の主体", "どちらが主導し、会員組織とラウンジを運営するか"),
                                 ("役割分担", "拠点・飲食・ワイン・会員サービス・マイルの持ち分け"),
                                 ("出資の形", "業務提携から始めるか、共同出資か。その比率")]):
    x = 2.35 + k * 2.42
    tb(s, x, BY + 0.07, 2.30, 0.38, [[(f"{k+1}. " + h1, {"b": True, "c": COPPER, "sz": 7.4})], [(body, {"sz": 6.3})]],
       size=6.3, color=NAVY, space=1.1)
s.notes_slide.notes_text_frame.text = ("2026/12/15 マルハン様面談用に追加（p.39）。ワインマイルの数値はp.34・36と同じ（管理料2.75%、"
    "1,000万円購入で年6%＝60万マイル、差し引き約3.25%）。会員ランクはp.36と同じPRESTIGE／GOLD／SIGNATURE。写真は会社紹介の既存写真（バー・ダイニング・ティエリーマルクスの料理）で、イメージ。")

lst = pr.slides._sldIdLst
for el in list(lst)[:N_ORIG]:
    pr.part.drop_rel(el.get(R + "id")); lst.remove(el)
pr.save(OUT); print("saved", OUT, len(pr.slides))
