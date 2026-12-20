# -*- coding: utf-8 -*-
"""会社紹介（投資家様）p.46「まとめ」の差し替え（2026/12/20）。
12/8版のまとめ（../20261201_ニッセイ様_リカバリープラン差替/build_p40_45_recovery.py の p.45）に、
「何で束ねる会社か」のポジショニング（地域／料理・シェフ／ワイン）を1段追加。数値は model_v2.py（12/8最終版）のまま。
使い方: python3 build_p46_matome.py <テンプレートpptx（12/8差し替え版など）> <出力pptx>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SIMPLE = os.path.join(HERE, "..", "20261115_シンプル版_WineBank＋カンテサンス")
sys.path.insert(0, os.path.join(HERE, "..", "20261127_新戦略_ワイナート・CLUB・TM"))
TPL, OUT = sys.argv[1], sys.argv[2]
import model_v2 as V
src = open(os.path.join(SIMPLE, "build_slides_simple.py"), encoding="utf-8").read()
argv0 = sys.argv; sys.argv = ["x", TPL, os.path.join(SIMPLE, "model_simple.json"), OUT]
exec(src[:src.index("\nNY = 5")]); sys.argv = argv0
SN = V.SN

s = new_slide("まとめ ～WineBankが目指す姿2030～",
              "ファインワイン・マーチャント × ファインダイニング ― ワインで束ねる、ひとつの経済圏", band_size=12)

# ── ポジショニング：何で束ねるか ──
PY = 1.20
tb(s, 0.40, PY, 9.20, 0.18, "食・レストランのグループは「何で束ねるか」で分かれる", size=8, bold=True, color=NAVY2)
pos = [("地域で束ねる", "食の事業承継プラットフォーム", "地域ごとに、食材の生産・加工・卸から飲食までを承継してつなぐ", False),
       ("料理・シェフで束ねる", "レストラン・グループ", "レストラン・ホテル・婚礼を、料理とシェフのブランドで展開する", False),
       ("ワインで束ねる", "WineBank", "正規品の仕入れから保管・売買・食卓までを一社で。飲まれる前と、飲まれた後まで持つ", True)]
for k, (h1, who, body, me) in enumerate(pos):
    x = 0.40 + k * 3.10; w = 2.96 if not me else 2.96
    b = rect(s, x, PY + 0.22, w, 0.66, fill=NAVY2 if me else CARD, line=None if me else LINE)
    tb(s, x + 0.14, PY + 0.28, w - 0.24, 0.20,
       [[(h1, {"b": True, "sz": 9.5, "c": SAND if me else NAVY2}), ("　" + who, {"sz": 7, "c": WHITE if me else GREY, "b": me})]], size=8)
    tb(s, x + 0.14, PY + 0.52, w - 0.24, 0.34, body, size=6.8, color=WHITE if me else NAVY, space=1.15)
    if k < 2:
        pass

# ── 経済圏の循環 ──
CY = 2.20
chain = [("仕入", "インポーター・\nワイン在庫32億円"), ("知る・読む", "ワイナート・\n日本ワインEC"),
         ("消費・飲む", "アピシウス・ティエリーマルクス・\nWineBank CLUB"), ("保管・投資", "WineTech・ワインマイル・\nオークション")]
for k, (head_, body_) in enumerate(chain):
    x = 0.40 + k * 2.36
    b = rect(s, x, CY, 2.00, 0.56, fill=WHITE, line=NAVY2, lw=1.0)
    boxtext(b, [[(head_, {"sz": 9.5, "b": True, "c": COPPER})], [(body_, {"sz": 6.5, "c": NAVY})]], color=NAVY, space=1.0)
    if k < 3:
        tb(s, x + 2.00, CY + 0.10, 0.36, 0.36, "⇔" if k == 2 else "▶", size=12, color=COPPER, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
tb(s, 0.40, CY + 0.60, 9.20, 0.18, "メディアでワイン好きと出会い、店でワインが開き、会員の保管・売買とマイルが次の一本につながる。一社でこの循環を持つことが、他にない強み。",
   size=7, color=GREY, align=PP_ALIGN.CENTER)

# ── 3つの数字 ──
KY = 3.02
cols = [("一気通貫の経済圏", "WineBankの営業利益", f"{oku(SN['wb_o'][0])}→{oku(SN['wb_o'][4])}",
         "管理料・成功報酬・会費・マイルという、預かり資産に連動する継続収益を積み上げる。"),
        ("仕組みで伸ばすブランド", "連結売上高", f"{oku(SN['rev'][0], 0)}→{oku(SN['rev'][4], 0)}",
         "属人性の低いティエリーマルクスの出店と、ワイナートの日本ワインECで伸ばす。買収は織り込まず、借入にも頼らない。"),
        ("利益の質と資産の裏付け", "連結営業利益", f"{oku(SN['op'][0])}→{oku(SN['op'][4])}",
         "出店は1号店の実績を見て段階的に。ワイン在庫（管理含む32億円）が企業価値を下支えする。")]
for k, (h_, lab, val, body_) in enumerate(cols):
    x = 0.40 + k * 3.10
    rect(s, x, KY, 2.96, 1.08, fill=CARD)
    tb(s, x + 0.16, KY + 0.06, 2.64, 0.22, h_, size=9, bold=True, color=NAVY2)
    tb(s, x + 0.16, KY + 0.30, 2.64, 0.32, [[(lab + "　", {"sz": 6.5, "c": GREY}), (val, {"sz": 15, "b": True, "c": COPPER}), (" 億円", {"sz": 7.5, "b": True, "c": NAVY2})]])
    tb(s, x + 0.16, KY + 0.64, 2.64, 0.42, body_, size=6.6, color=NAVY, space=1.15)
tb(s, 0.40, 4.13, 9.20, 0.18, "2026年度（予算）→2030年度。年度＝WineBank決算期（10月〜翌9月）。WineBank＋ティエリーマルクス＋ワイナート＋新CLUBの連結計画。",
   size=6.0, color=GREY)
rect(s, 0.40, 4.36, 9.20, 0.72, fill=NAVY2)
tb(s, 0.60, 4.43, 8.80, 0.60,
   [[("『高級ワインといえばWineBank』を、資産と体験の両面から。", {"sz": 13, "b": True, "c": WHITE})],
    [("メディア・店舗・ワイン在庫・会員の循環を一社で持ち、上場を見据えて、事業ごとの利益と継続収益を開示できる体制を整える。", {"sz": 8, "c": SAND})]],
   align=PP_ALIGN.CENTER, space=1.25)
s.notes_slide.notes_text_frame.text = ("2026/12/20 p.46「まとめ」の差し替え。12/8版に「何で束ねるか」のポジショニングを追加"
    "（地域で束ねる＝食の事業承継プラットフォーム／料理・シェフで束ねる＝レストラン・グループ／ワインで束ねる＝WineBank）。"
    "他社名は出していない。口頭で比較されたときの説明用。数値は5か年事業計画（12/8最終版）。")

lst = pr.slides._sldIdLst
for el in list(lst)[:N_ORIG]:
    pr.part.drop_rel(el.get(R + "id")); lst.remove(el)
pr.save(OUT); print("saved", OUT, len(pr.slides))
