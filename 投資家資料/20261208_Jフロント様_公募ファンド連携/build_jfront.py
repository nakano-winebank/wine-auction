# -*- coding: utf-8 -*-
"""J.フロント リテイリング様（CVC）との打合せ資料（2026/12/8 11時、画面共有用）

会社紹介（投資家様）2026/12/1版から抜粋し、打合せの方針に合わせて追記する。
  方針（12/6 中西さん宛て社内メール）：公募ファンド（WineTech）に絞った業務提携なら前向き。
  12/7 中野さん：先方がよほど興味を持たない限り、公募ファンド一点の話だけで良い（資本・情報遮断の話はこちらから出さない）。
  12/7 中西さん：公募ファンドの買い手として業務提携の可能性を探る。「金融領域」は先方のイメージを伺う。メインスピーカーは中野さん。
  EC・卸はピーロート・ジャパンと重なるので扱わない。初回は聞く場にして、手の内は出しすぎない。

載せないもの（12/6 中野さん指示・社内メールの「出さない」）
  ・ワインマイル（名前・仕組み・料率・還元率など一切）
  ・協議中の証券会社の名前、STの仕組み・スケジュール（会社紹介 p.10・24〜26）
  ・仕入先（インポーター）と仕入価格（会社紹介 p.17 の仕入価格の図）、在庫の中身
  ・顧客・ファンド投資家のリスト、会員数の内訳
  ・ティエリーマルクス・オーベルジュなど他の提携と資本政策、今回のラウンドの条件（会社紹介 p.24〜55）

構成：会社案内（2026年9月）の 3・5・6・9・20枚目をそのまま使い、表紙と8枚を新しく作る。
使い方: python3 build_jfront.py <会社案内pptx（Drive「株式会社WineBank紹介」2026年9月版）> <出力pptx>"""
import os, sys
from lxml import etree
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SIMPLE = os.path.join(HERE, "..", "20261115_シンプル版_WineBank＋カンテサンス")
TPL, OUT = sys.argv[1], sys.argv[2]
src_ = open(os.path.join(SIMPLE, "build_slides_simple.py"), encoding="utf-8").read()
argv0 = sys.argv; sys.argv = ["x", TPL, os.path.join(SIMPLE, "model_simple.json"), OUT]
exec(src_[:src_.index("\nNY = 5")]); sys.argv = argv0

IMG = os.path.join(HERE, "img")
DARK = "1E2228"
KEEP = [3, 5, 6, 9]            # 会社案内から使うページ（会社概要・経営陣・沿革・事業の強み）
# 4（Mission：飲食店への流通・卸の話でピーロート様と重なる）と7（株主及び主要提携先：証券会社のロゴがある）は使わない
CLOSING = 20                   # 結び「すべての人にFineWineを！」


def pic(sl, name, x, y, w, h):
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


def src(s, text):
    tb(s, 0.30, 5.03, 9.4, 0.22, text, size=7, color=GREY)


def kpi(s, x, y, w, h, big, unit, small, col=NAVY):
    rect(s, x, y, w, h, fill=CARD)
    tb(s, x, y + 0.10, w, 0.45, [[(big, {"sz": 22, "b": True, "c": col}), (unit, {"sz": 10, "c": col})]], align=PP_ALIGN.CENTER)
    tb(s, x + 0.10, y + 0.62, w - 0.20, h - 0.68, small, size=8, color=GREY, align=PP_ALIGN.CENTER, space=1.15)


new = []

# ═══ 表紙 ═══
s = blank(); new.append(s)
pic(s, "bottles_hero.jpg", 0, 0, 10, 5.625)
shade(s, 0, 0, 10, 5.625, alpha=62)
tb(s, 0.7, 1.05, 8.6, 0.3, "J.フロント リテイリング様　ご説明資料", size=14, bold=True, color=SAND)
tb(s, 0.7, 1.55, 8.6, 1.3, "ワインを「預ける・育てる・売る」\nWineTechのご紹介", size=30, bold=True, color=WHITE, space=1.1)
tb(s, 0.7, 3.10, 8.6, 0.4, "ワインの公募ファンドで、ご一緒できることについて", size=14, color=WHITE)
tb(s, 0.7, 4.45, 8.6, 0.6, "2026年12月8日\n株式会社WineBank", size=11, color=SAND, space=1.2)
notes(s, "画面共有のみ。資料の送付は後日判断（送る場合はNDAの締結後、WineTechの公開範囲に絞る）。メインスピーカーは中野。"
         "本日は公募ファンド一点に絞り、先方が想定している『金融領域』のイメージを伺う場。こちらから仕組みの詳細は出さない。")

# ═══ 本日お話ししたいこと ═══
s = new_slide("本日お話ししたいこと", "ワインの「販売」ではなく、買った後の「預ける・育てる・売る」で、ご一緒できればと考えています", band_size=12)
for k, (h_, b_) in enumerate([("WineBankのご紹介", "1970年創業の酒販店から、ワインの保管・運用・売却までを一社で"),
                              ("WineTechの実績", "管理ワイン時価30.7億円、ワインのファンド、ライブオークション落札率99%"),
                              ("ご一緒の形（たたき台）", "ワインの公募ファンドを、J.フロント様とお客様へ。重ならない領域で")]):
    y = 1.35 + k * 1.05
    rect(s, 0.55, y, 8.9, 0.90, fill=CARD)
    numdot(s, 0.75, y + 0.24, k + 1)
    tb(s, 1.40, y + 0.14, 7.8, 0.3, h_, size=14, bold=True, color=NAVY)
    tb(s, 1.40, y + 0.50, 7.8, 0.3, b_, size=10.5, color=GREY)
tb(s, 0.55, 4.62, 8.9, 0.3, [[("ワインの輸入・販売は、ピーロート様のご領域。", {"b": True}),
                              ("当社は「お客様がお持ちのワイン」の保管・運用・売却を担う会社として、お役に立てる形を一緒に探させてください。", {})]],
   size=10, color=NAVY, space=1.25)
notes(s, "先方の見解（EC・卸はピーロートと重なる、WineTechは金融領域も含めて連携を探りたい）を受けて、最初に『販売では重ならない』ことを示す。"
         "結論を急がず、先方が想定している『金融領域』を伺う。")

# ═══ WineTechとは ═══
s = new_slide("WineTechとは：ワインを資産として持つ", "購入から保管・運用・売却まで。ワインが「飲んで終わり」でなく、資産として育つ仕組みです", band_size=12)
FLOW = [("買う", "インポーター直取引の正規品を、適正な価格で"), ("預ける", "温度・湿度を管理した専用倉庫。動産保険付き"),
        ("育てる", "時価で評価。ファインワインは熟成で価値が上がる"), ("売る", "オークション・会員間の売買で、現金に")]
for k, (h_, b_) in enumerate(FLOW):
    x = 0.55 + k * 2.27
    bx = rect(s, x, 1.30, 2.05, 1.15, fill=NAVY2 if k < 3 else COPPER, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    boxtext(bx, [[(h_, {"sz": 15, "b": True})], [(b_, {"sz": 8.5})]], color=WHITE, space=1.2)
    if k < 3:
        tb(s, x + 2.06, 1.70, 0.2, 0.4, "▶", size=10, bold=True, color=COPPER, align=PP_ALIGN.CENTER)
SV = [("所有ワインの管理", "お客様のワインをお預かりし、時価を閲覧。飲みたい時に配送"),
      ("ワインのファンド", "私募ファンド1号（2022年9月〜運用中・3億円）ほか。ファインワインに分散投資"),
      ("オークション・二次流通", "ライブオークションとWEBオークション。会員間で売買できる場へ")]
for k, (h_, b_) in enumerate(SV):
    y = 2.70 + k * 0.62
    rect(s, 0.55, y, 5.6, 0.55, fill=CARD)
    rect(s, 0.55, y, 0.06, 0.55, fill=COPPER)
    tb(s, 0.75, y + 0.06, 1.9, 0.43, h_, size=10.5, bold=True, color=NAVY, anchor=MSO_ANCHOR.MIDDLE)
    tb(s, 2.65, y + 0.06, 3.4, 0.43, b_, size=8.5, color=GREY, anchor=MSO_ANCHOR.MIDDLE, space=1.15)
pic(s, "cellar_lit.jpg", 6.35, 2.70, 3.10, 1.79)
tb(s, 0.55, 4.66, 8.9, 0.3, "ワイン投資は株式・債券との相関が低く、長期・分散の対象として世界で広がっています。", size=10, bold=True, color=NAVY)
src(s, "ファンドは合同会社への匿名組合出資（私募）。所有ワインの管理は、所有権がお客様のままの預かり。")
notes(s, "会社紹介p.14・19・20・21の要約。手数料の料率、ファンドの条件・投資家の名前、STの仕組みには触れない。")

# ═══ 実績 ═══
s = new_slide("WineTechの実績", "管理するワインは時価30.7億円。ライブオークションは134ロット中133ロットが落札されました", band_size=12)
kpi(s, 0.55, 1.30, 2.10, 1.45, "30.7", "億円", "管理するワインの時価\n（2026年9月末）")
kpi(s, 2.80, 1.30, 2.10, 1.45, "13.3", "億円", "うち、お客様からの\nお預かり")
kpi(s, 5.05, 1.30, 2.10, 1.45, "99", "%", "ライブオークションの落札率\n（134ロット中133ロット）", COPPER)
kpi(s, 7.30, 1.30, 2.15, 1.45, "1,000", "名超", "ワイン愛好家の会員")
rows = [["", "内容"],
        ["ライブオークション（2026年9月12日）", "落札総額3,468万円（計画比99.4%）・参加78名、落札38名（1人平均約3.5ロット）"],
        ["WEBオークション（2026年10月〜）", "2週間ごとにテーマを変えて約20ロットずつ出品（5大シャトー、シャンパーニュ、ブルゴーニュほか）"],
        ["ワインのファンド", "私募ファンド1号（2022年9月〜、3億円）を運用中。ファインワインに限定して分散投資"],
        ["次の段階", "お預かりしたワインを会員同士で売買できる場に。海外の買い手にも広げる"]]
st = {(i, 0): dict(bold=True, align=PP_ALIGN.LEFT, fill=BEIGE) for i in range(1, 5)}
st.update({(i, 1): dict(align=PP_ALIGN.LEFT) for i in range(1, 5)})
table(s, 0.55, 2.95, [2.70, 6.20], [0.27, 0.36, 0.36, 0.36, 0.36], rows, size=8.5, styles=st)
src(s, "社内集計（管理ワインは2026年9月末の社内推計、オークションはハンマープライス）。")
notes(s, "不落がほぼ出ないほど、ファインワインの需要は厚い。会員数は合計のみで、内訳は出さない。")

# ═══ 市場 ═══
s = new_slide("ワインの市場と、資産としての広がり", "ワインの輸入だけで年約2,500億円。純金融資産1億円以上の世帯は165万世帯・469兆円", band_size=12)
MK = [("ワインの市場", COPPER, [("約2,500億円", "ワインの輸入額（2025年、輸入価格ベース）。店頭・飲食店の売価ではこの数倍"),
                               ("1,245万本", "日本向けのシャンパーニュ出荷（2024年）。米国・英国に次ぐ世界3位"),
                               ("約25億円", "国内のワインオークション（主要オークションの落札実績からの当社推計）")]),
      ("資産としてのワイン", NAVY2, [("165万世帯・469兆円", "純金融資産1億円以上の世帯（2023年、野村総研）。2019年から＋25%"),
                                  ("約300億ユーロ", "世界の高級ワイン市場（約5兆円、Moore Global 2025）"),
                                  ("2026年は上昇へ", "高級ワインの指数（Liv-ex）は2025年9月に底を打ち、2026年は上昇傾向")])]
for k, (head, fill, items) in enumerate(MK):
    x = 0.55 + k * 4.55
    hb = rect(s, x, 1.28, 4.35, 0.36, fill=fill)
    boxtext(hb, head, size=11.5, bold=True, color=WHITE)
    for j, (big, small) in enumerate(items):
        y = 1.72 + j * 0.88
        rect(s, x, y, 4.35, 0.80, fill=CARD)
        tb(s, x + 0.15, y + 0.08, 1.85, 0.64, big, size=14 if len(big) < 9 else 11.5, bold=True, color=COPPER if fill == COPPER else NAVY, anchor=MSO_ANCHOR.MIDDLE)
        tb(s, x + 2.05, y + 0.08, 2.2, 0.64, small, size=8, color=GREY, space=1.15, anchor=MSO_ANCHOR.MIDDLE)
tb(s, 0.55, 4.45, 8.9, 0.3, [[("国内では、ワインを「資産として持つ」市場はまだ小さく、これから広がる段階です。", {"b": True})]], size=10, color=NAVY)
src(s, "出典：The Drinks Business（2026年3月、日本のワイン輸入）、Maisons de Champagne「Exports 2024」、野村総合研究所（2023年）、Moore Global（2025年）、Liv-ex。オークションは当社推計。")
notes(s, "外商のお客様（資産層）に、ワインという新しい資産の選択肢をご提案できる、という流れにつなげる。")

# ═══ 重ならない領域 ═══
s = new_slide("ピーロート様と重ならない領域で", "「買う」まではピーロート様、「預ける・育てる・売る」を当社が。お客様のワインが、買った後も活きます", band_size=11.5)
rows = [["", "ピーロート様（いまのまま）", "WineBank（買った後を担う）"],
        ["役割", "生産者からの輸入と、会員様へのご提案・販売", "お客様がお持ちのワインの保管・評価・運用・売却"],
        ["ワインの販売・EC・卸", "これまでどおり", "ご一緒しません（重なるため）"],
        ["お客様への価値", "良いワインとの出会い", "飲みごろまで預け、時価がわかり、売ることもできる"],
        ["資産としてのワイン", "―", "公募ファンドで、ワインを資産として持つ選択肢を"]]
st = {(i, 0): dict(bold=True, align=PP_ALIGN.CENTER, fill=BEIGE) for i in range(1, 5)}
st.update({(i, 1): dict(align=PP_ALIGN.LEFT) for i in range(1, 5)})
st.update({(i, 2): dict(align=PP_ALIGN.LEFT, color=COPPER, bold=True) for i in range(1, 5)})
table(s, 0.55, 1.35, [1.90, 3.45, 3.55], [0.30, 0.48, 0.48, 0.48, 0.48], rows, size=9.5, styles=st)
pic(s, "bottles_cases.jpg", 0.55, 3.75, 2.9, 1.15)
tb(s, 3.65, 3.85, 5.8, 1.0, [[("販売で競うのではなく、", {"b": True}), ("お客様のワインの「その後」を支える。", {"b": True, "c": COPPER})],
                             [("それぞれの得意を持ち寄れば、お客様にとってワインはもっと長く楽しめるものになると考えています。", {})]],
   size=10.5, color=NAVY, space=1.35)
notes(s, "EC・卸は重なるので扱わない、と先に言う。保管・ファンド・オークションの具体的なやり方（仕入れ条件、倉庫、運用の手順）は話さない。"
         "伺いたいこと：ピーロート様で保管・ファンド・オークションを自前で始める予定はあるか。")

# ═══ ご一緒の形（たたき台） ═══
s = new_slide("ご一緒の形（たたき台）：ワインの公募ファンド", "当社がファンドをつくり、運用・保管・売却まで。J.フロント様には、ご投資とお客様へのご紹介をお願いしたい", band_size=11.5)
RL = [("WineBank", NAVY2, ["ファンドの組成・銘柄の選定", "ワインの保管・管理・時価の評価", "売却（オークション・二次流通）"]),
      ("販売会社", NAVY, ["金融商品の販売・募集", "金融商品取引業の登録がある会社"]),
      ("J.フロント様", COPPER, ["最初の投資家としてのご投資", "外商・カード会員のお客様へのご紹介", "店舗・サロンでのワインの会・説明会"])]
for k, (h_, fill, items) in enumerate(RL):
    x = 0.55 + k * 3.05
    hb = rect(s, x, 1.32, 2.80, 0.45, fill=fill)
    boxtext(hb, h_, size=13, bold=True, color=WHITE)
    rect(s, x, 1.77, 2.80, 1.35, fill=CARD)
    tb(s, x + 0.18, 1.90, 2.5, 1.2, [[("・" + t, {})] for t in items], size=9.5, color=NAVY, space=1.4)
tb(s, 0.55, 3.30, 8.9, 0.25, "J.フロント様にとって", size=11, bold=True, color=COPPER)
for k, t in enumerate(["外商のお客様に、ワインという新しい資産のご提案", "ワインの会・説明会で、店舗・サロンへのご来店のきっかけに",
                       "ご投資を通じて、ワインという資産を直接お持ちいただける"]):
    tb(s, 0.55 + k * 2.98, 3.60, 2.85, 0.7, [[("・" + t, {})]], size=9.5, color=NAVY, space=1.25)
tb(s, 0.55, 4.40, 8.9, 0.45, "私募ファンドは1口1,000万円以上で、ご案内できる方が限られていました。公募にすることで、より多くのお客様にワインを資産として持っていただけます。",
   size=9, color=GREY, space=1.2)
src(s, "たたき台です。役割・条件（費用・収益の分け方を含む）は、NDAの締結後に具体的にご相談させてください。")
notes(s, "販売会社の名前・協議の状況・STの仕組み・スケジュールは出さない。ご紹介への報酬は、金融商品の『媒介』にあたらない範囲にする必要があるので、条件を決める前に弁護士に確認。"
         "ピーロート様からの仕入れの案は、先方がよほど前向きなときだけ口頭で。伺いたいこと：『金融領域』とは具体的に何か（先方のイメージを先に伺う。カード、外商の資産層、金融商品の仲介の登録の有無など）。ファンドへの投資は、最初の投資家（アンカー）としてお願いする形。金額・条件はこの場では詰めない。")

# ═══ 進め方 ═══
s = new_slide("進め方（ご提案）", "まずは小さく試し、お客様の反応を見ながら、関係を深めていきたいと考えています", band_size=12)
ST_ = [("STEP 0", "NDAの締結", "公募ファンドの内容を、具体的にご説明するために"),
       ("STEP 1", "小さく試す", "外商のお客様向けにワインの会・説明会を1〜2回。反応を一緒に確かめる"),
       ("STEP 2", "公募ファンドの開始", "J.フロント様のご投資と、外商・カード会員のお客様へのご紹介"),
       ("STEP 3", "関係を深める", "手応えに合わせて、取り組みの範囲を広げる")]
for k, (n_, h_, b_) in enumerate(ST_):
    x = 0.55 + k * 2.27
    rect(s, x, 1.35, 2.05, 2.30, fill=CARD)
    tb(s, x + 0.15, 1.48, 1.8, 0.25, n_, size=9.5, bold=True, color=COPPER)
    tb(s, x + 0.15, 1.78, 1.8, 0.35, h_, size=13, bold=True, color=NAVY)
    tb(s, x + 0.15, 2.25, 1.8, 1.3, b_, size=9, color=GREY, space=1.3)
    if k < 3:
        tb(s, x + 2.06, 2.30, 0.2, 0.4, "▶", size=10, bold=True, color=COPPER, align=PP_ALIGN.CENTER)
rect(s, 0.55, 3.90, 8.9, 0.85, fill=WHITE, line=SAND, lw=1)
tb(s, 0.75, 3.98, 8.5, 0.7, [[("本日、伺えればありがたいこと", {"b": True, "c": COPPER})],
                             [("・「金融領域」での連携で想定されていること　・公募ファンドへのご関心（ご投資・ご紹介）　・ご紹介いただけるお客様層とチャネル", {})]],
   size=9.5, color=NAVY, space=1.4)
notes(s, "12/7の方針：公募ファンド一点の話。資本（当社への出資）や情報遮断の話はこちらから出さない。"
         "先方から出資の話が出た場合だけ：少額・情報の範囲を限定・ピーロート様との情報遮断が条件、優先交渉権は付けない、と伝える。"
         "伺いたいこと（口頭で）：(1)『金融領域』の中身（先方のイメージを先に） (2) 公募ファンドへの投資・ご紹介のご関心 (3) ピーロート様で保管・ファンド・オークションを自前でやる予定はあるか。")

# ═══ 並べ替え：表紙 → 会社案内（抜粋）→ 新しいページ → 結び ═══
orig = list(pr.slides._sldIdLst)[:N_ORIG]
lst = pr.slides._sldIdLst
new_ids = list(lst)[N_ORIG:]
order = [new_ids[0]] + [orig[n - 1] for n in KEEP] + new_ids[1:] + [orig[CLOSING - 1]]
for el in list(lst):
    lst.remove(el)
for el in order:
    lst.append(el)
for el in orig:
    if el not in order:
        pr.part.drop_rel(el.get(R + "id"))
for i, sl in enumerate(pr.slides, 1):
    for fld in sl._element.iter(A + "fld"):
        if fld.get("type") == "slidenum":
            t = fld.find(A + "t")
            if t is not None:
                t.text = str(i)
pr.core_properties.author = pr.core_properties.last_modified_by = "株式会社WineBank"
pr.core_properties.title = "J.フロント リテイリング様 ご説明資料"
pr.save(OUT); print("saved", OUT, len(pr.slides))
