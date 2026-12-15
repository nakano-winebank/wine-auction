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

TOP, H = 1.22, 3.05
# ── ① ワインマイル ──
X1, W1 = 0.40, 3.00
head(X1, TOP, W1, "1", "ワインマイル（2027年開始）")
rect(s, X1, TOP + 0.32, W1, H - 0.32, fill=CARD)
tb(s, X1 + 0.12, TOP + 0.40, W1 - 0.24, 0.62,
   [[("なぜ：", {"b": True, "c": COPPER}), ("投資目的のお客様は、購入後にワインを寝かせるだけで接点が減る。オークションや飲食でワインを循環させ、お客様との接点を増やす", {})]],
   size=7.0, color=NAVY, space=1.15)
# 還元の例
ey = TOP + 1.08
tb(s, X1 + 0.12, ey, W1 - 0.24, 0.16, "1,000万円のワインを購入した場合（年間）", size=6.8, bold=True, color=NAVY2)
for k, (lab, val, col) in enumerate([("管理料", "27.5万円", NAVY2), ("付与マイル", "60万マイル", COPPER), ("差し引き", "約3%分が残る", COPPER)]):
    bx = X1 + 0.12 + k * 0.93
    b = rect(s, bx, ey + 0.20, 0.87, 0.46, fill=WHITE, line=LINE)
    boxtext(b, [[(lab, {"sz": 6.2, "c": GREY})], [(val, {"sz": 8.2 if k < 2 else 7.4, "b": True, "c": col})]], size=7, color=NAVY)
tb(s, X1 + 0.12, ey + 0.70, W1 - 0.24, 0.16, "管理料（年2.75%）に対してマイルを付与し、実質の負担を軽くする", size=6.0, color=GREY)
tb(s, X1 + 0.12, TOP + 2.02, W1 - 0.24, 0.16, "マイルの使い道", size=6.8, bold=True, color=NAVY2)
tb(s, X1 + 0.12, TOP + 2.20, W1 - 0.24, 0.80,
   [[("系列レストランでの飲食（店ごとの交換レート）、CLUB会費、イベント・ワイナリーツアー、ワインスクール、専門誌の購読、ワインの購入・オークション", {})],
    [("将来は系列外のサービスにも広げる", {"b": True, "c": COPPER})]],
   size=6.8, color=NAVY, space=1.15)

# ── ② メンバーシップ ──
X2, W2 = 3.52, 2.90
head(X2, TOP, W2, "2", "メンバーシップ（WineBank CLUB）")
rect(s, X2, TOP + 0.32, W2, H - 0.32, fill=CARD)
ry = TOP + 0.42
for k, (rk, desc, fill, fc) in enumerate([("スタンダード", "", WHITE, NAVY2),
                                          ("ゴールド", "", BEIGE, NAVY2),
                                          ("ブラック", "年1,000万円以上ご購入の個人富裕層", NAVY2, WHITE)]):
    y = ry + (2 - k) * 0.40
    b = rect(s, X2 + 0.12 + (2 - k) * 0.0, y, W2 - 0.24, 0.34, fill=fill, line=LINE if fill == WHITE else None)
    boxtext(b, [[(rk + "　", {"b": True, "sz": 8, "c": COPPER if k == 2 else fc}), (desc, {"sz": 6.6, "c": fc})]],
            size=7, color=fc, align=PP_ALIGN.LEFT, margin=0.10)
tb(s, X2 + 0.12, TOP + 1.64, W2 - 0.24, 0.16, "ご購入額に応じてランクが上がる", size=6.0, color=GREY, align=PP_ALIGN.RIGHT)
tb(s, X2 + 0.12, TOP + 1.92, W2 - 0.24, 1.05,
   [[("ブラック会員の社交場：", {"b": True, "c": COPPER}), ("シティクラブのように、会員同士が自然に交流できる場をつくる", {})],
    [("専門誌で裾野を広げる：", {"b": True, "c": COPPER}), ("ワイン専門誌（ワイナート）の承継で生産者との距離を縮め、愛好家・読者をコミュニティに迎える", {})]],
   size=7.0, color=NAVY, space=1.25)

# ── × ──
xm = rect(s, 6.50, TOP + 1.35, 0.30, 0.30, fill=WHITE, line=COPPER, shape=MSO_SHAPE.OVAL)
boxtext(xm, "×", size=11, bold=True, color=COPPER, margin=0)

# ── ③ 協業イメージ ──
X3, W3 = 6.88, 2.72
head(X3, TOP, W3, "3", "御社との協業イメージ（案）")
rect(s, X3, TOP + 0.32, W3, H - 0.32, fill=BEIGE, line=COPPER, lw=1.0)
tb(s, X3 + 0.12, TOP + 0.42, W3 - 0.24, 0.40,
   [[("会員パスポートひとつで", {"b": True, "sz": 10.5, "c": COPPER})],
    [("空港ラウンジのように使える社交場", {"b": True, "sz": 8, "c": NAVY2})]], size=8, color=NAVY, space=1.05)
items = [("銀座のラウンジ等を共同で活用", "毎回運営側を通さず、会員がパスポートで自由に飲食・イベントを楽しめる"),
         ("異分野の愛好家が集うシティクラブ", "ワイン・車・ゴルフなどの愛好家が、顧客同士で自然に交流する"),
         ("顧客基盤とリソースを持ち寄る", "双方の会員と拠点を合わせ、市場の大きさと会員の使い勝手を高める。マイルの使い先に御社グループの施設も（案）")]
for k, (h1, body) in enumerate(items):
    y = TOP + 0.98 + k * 0.67
    rect(s, X3 + 0.12, y, 0.04, 0.56, fill=COPPER)
    tb(s, X3 + 0.24, y, W3 - 0.36, 0.60, [[(h1, {"b": True, "c": NAVY2, "sz": 7.4})], [(body, {"sz": 6.5})]],
       size=6.6, color=NAVY, space=1.1)

# ── 下段：ご相談したい点 ──
BY = 4.42
rect(s, 0.40, BY, 9.20, 0.68, fill=WHITE, line=LINE)
rect(s, 0.40, BY, 0.05, 0.68, fill=NAVY2)
tb(s, 0.57, BY + 0.07, 2.00, 0.20, "ご相談したいこと", size=9, bold=True, color=NAVY2)
tb(s, 0.57, BY + 0.30, 2.00, 0.34, "共同で進めるときに、最初に決めておきたい3点", size=6.6, color=GREY, space=1.1)
for k, (h1, body) in enumerate([("運営の主体", "どちらが主導し、会員組織とラウンジを運営するか"),
                                 ("役割分担", "拠点・飲食・ワイン・会員サービス・マイルの持ち分け"),
                                 ("出資の形", "業務提携から始めるか、共同出資にするか。その比率")]):
    x = 2.62 + k * 2.32
    tb(s, x, BY + 0.10, 2.20, 0.70, [[(f"{k+1}. " + h1, {"b": True, "c": COPPER, "sz": 8})], [(body, {"sz": 6.8})]],
       size=6.8, color=NAVY, space=1.15)
s.notes_slide.notes_text_frame.text = ("2026/12/15 マルハン様面談用に追加（p.39）。ワインマイルの数値はp.34・36と同じ（管理料2.75%、"
    "1,000万円購入で年6%＝60万マイル、差し引き約3.25%）。会員ランク名（スタンダード／ゴールド／ブラック）は面談準備の議論に合わせた。")

lst = pr.slides._sldIdLst
for el in list(lst)[:N_ORIG]:
    pr.part.drop_rel(el.get(R + "id")); lst.remove(el)
pr.save(OUT); print("saved", OUT, len(pr.slides))
