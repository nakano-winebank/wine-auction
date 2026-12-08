# NOT A HOTEL様ご提案 v2（中野さん修正版）→ v3：VC用の会社紹介（12/8最終版）の数字に合わせる
# 使い方：python3 apply_final_numbers_v3.py input/NOT_A_HOTEL様_ご提案_WineBank_20261211v2.pptx <出力pptx>
#  - p.24〜27（TM・ラウンド・5か年）：VC用 p40-45差替_20261208 と同じ数字に（タイトル・中野さんが直した行名はそのまま）
#  - p.21 伸びしろ：表・本文を5か年事業計画（12/8最終版）に
#  - p.22 Appendix表紙の日付、p.9 サブタイトルの文の崩れ
#  - 林さんへの配慮：「属人性が低く／シェフ本人が厨房に立つ前提ではない／シェフ個人に依存しない」をやめる
import copy
import os
import sys

from pptx import Presentation

HERE = os.path.dirname(os.path.abspath(__file__))
SRC, OUT = sys.argv[1], sys.argv[2]
VC = os.path.join(HERE, "..", "20261201_ニッセイ様_リカバリープラン差替", "WineBank紹介_p40-45差替_リカバリープラン_20261208.pptx")

p = Presentation(SRC)
vc = Presentation(VC)
log = []


def set_tf(tf, new):
    """段落ごとに、最初のランへ文字を入れて残りのランを空にする（書式は最初のランのもの）。"""
    lines = new.split("\n")
    paras = tf.paragraphs
    assert len(paras) == len(lines), (len(paras), len(lines), new[:40])
    for para, line in zip(paras, lines):
        if para.text == line:
            continue
        runs = para.runs
        runs[0].text = line
        for r in runs[1:]:
            r.text = ""


def replace(tf, old, new):
    """ランをまたがない置換を優先し、またぐ場合は段落単位で置換。"""
    for para in tf.paragraphs:
        if old not in para.text:
            continue
        for r in para.runs:
            if old in r.text:
                r.text = r.text.replace(old, new)
                return True
        t = para.text.replace(old, new)
        para.runs[0].text = t
        for r in para.runs[1:]:
            r.text = ""
        return True
    return False


def sub(slide_no, old, new, notes=False):
    s = p.slides[slide_no - 1]
    if notes:
        ok = replace(s.notes_slide.notes_text_frame, old, new)
    else:
        ok = False
        for sh in s.shapes:
            tfs = []
            if sh.has_text_frame:
                tfs.append(sh.text_frame)
            elif sh.has_table:
                tfs += [c.text_frame for r in sh.table.rows for c in r.cells]
            elif sh.shape_type == 6:
                tfs += [g.text_frame for g in sh.shapes if g.has_text_frame]
            for tf in tfs:
                if old in tf.text and replace(tf, old, new):
                    ok = True
                    break
            if ok:
                break
    assert ok, (slide_no, old)
    log.append(f"p.{slide_no}{'（ノート）' if notes else ''}：{old[:40]} → {new[:40]}")


def items(s):
    out = []
    for sh in s.shapes:
        if sh.has_text_frame:
            out.append(("T", sh.text_frame))
        elif sh.has_table:
            for r in sh.table.rows:
                for c in r.cells:
                    out.append(("C", c.text_frame))
    return out


# ── p.24〜27：VC用の最終版と同じ数字に（構成は同じビルダーなので要素の順番で対応）
KEEP_USER = {"ティエリーマルクスとワイナート", "5か年計画", "オーベルジュ\x0bワイナート\n新CLUB他", "‹#›"}
for ai, bi in [(24, 1), (25, 2), (26, 3), (27, 4)]:
    x, y = items(p.slides[ai - 1]), items(vc.slides[bi - 1])
    assert len(x) == len(y), (ai, len(x), len(y))
    for (k1, tf1), (k2, tf2) in zip(x, y):
        assert k1 == k2
        if tf1.text == tf2.text or tf1.text in KEEP_USER:
            continue
        log.append(f"p.{ai}：{tf1.text[:40]!r} → {tf2.text[:40]!r}")
        set_tf(tf1, tf2.text)

# p.27 表：WineBankの29・30年度の灰色（仮置き）をやめ、他の年度と同じ文字色に
s27 = p.slides[26]
tbl = [sh for sh in s27.shapes if sh.has_table][0].table
for ri in (1, 2):
    ref = tbl.cell(ri, 4).text_frame.paragraphs[0].runs[0]._r
    for ci in (5, 6):
        r = tbl.cell(ri, ci).text_frame.paragraphs[0].runs[0]._r
        r.remove(r.rPr) if r.rPr is not None else None
        r.insert(0, copy.deepcopy(ref.rPr))
log.append("p.27：WineBankの2029・2030年度の灰色（仮置き）をやめた")
for n in (24, 25, 26, 27):
    sub(n, "（12/5 TM地方店版・ワイナートFIX版に更新）", "（12/8 5か年事業計画の最終版に更新）", notes=True)

# ── p.21 伸びしろ（5か年事業計画 12/8最終版）
sub(21, "本体の予算（2030年度 売上27億円・営業利益2.4億円）に、新しい柱を加えて売上48億円・営業利益6.1億円へ",
    "本体の計画（2030年度 売上27億円・営業利益2.5億円）に、新しい柱を加えて売上48億円・営業利益6.3億円へ")
sub(21, "シェフ個人に依存しない、ブランドと仕組みで伸ばせる業態。", "ブランドの世界観を、各地のチームで届ける業態。")
sub(21, "2030年度 売上1.7～3.0億円", "2030年度 売上1.6億円")
s21 = p.slides[20]
t21 = [sh for sh in s21.shapes if sh.has_table][0].table
ROWS = {1: ["WineBank本体\n売上／営業利益", "11.0／0.5", "14.2／1.0", "17.9／1.6", "21.9／2.1", "26.9／2.5"],
        2: ["新計画（②③④等を加算）\n売上／営業利益", "13.5／0.6", "19.3／1.3", "28.2／3.4", "37.5／4.9", "47.8／6.3"]}
for ri, vals in ROWS.items():
    for ci, v in enumerate(vals):
        tf = t21.cell(ri, ci).text_frame
        if ci == 0:
            # 行名は「WineBank本体（予算）」の「（予算）」だけ外す
            if "（予算）" in tf.text:
                replace(tf, "（予算）", "")
            continue
        if tf.text != v:
            set_tf(tf, v)
log.append("p.21 表：本体 11.0／0.5 → 26.9／2.5、新計画 13.5／0.6 → 47.8／6.3")
sub(21, "2029・2030年度の本体は予算の伸びで延長した仮置き。",
    "数値は5か年事業計画（12/8最終版）。本体はグループ内取引を消去した数字で、27/9期は参考資料の予算（12.0億円）と区分・前提が一部異なる。")
sub(21, "利益はほぼ同じで、売上は下がった（31/9期 連結55→48億円）。",
    "12/8に5か年事業計画の最終版に更新（31/9期 連結売上47.8億円・営業利益6.3億円、本体26.9億円・2.5億円）。", notes=True)

# ── p.22 Appendix表紙
sub(22, "2026年12月4日の最新版", "2026年12月8日の最新版")

# ── p.24・25：林さんへの配慮（料理は人。仕組み化・標準化を前に出さない）
sub(24, "属人性が低く仕組みで伸ばせるブランド業態と、ワイン好きに直接届くメディアを、WineBankの直営で",
    "ブランドの世界観を各地で届けるレストランと、ワイン好きに直接届くメディアを、WineBankの直営で")
sub(25, "属人性が低く、仕組みで伸ばせる", "世界観を、各地で届けられる")
sub(25, "標準化された業態・メニュー・本部の仕組みで出店する。シェフ本人が厨房に立つ前提ではない。カギは良い物件",
    "ティエリー・マルクス氏の料理の考え方を、各地のチームが受け継いで出店する。カギは良い物件と人")

# ── p.9 サブタイトル（文が途中で切れていた）
sub(9, "貴社と当社の顧客層（ターゲット層）は客様の1件平均2,280万円は、貴社の年10泊（2,000万円前後）と同じ価格帯です",
    "貴社と当社の顧客層（ターゲット層）は同じ。当社の大口のお客様の1件平均2,280万円は、貴社の年10泊（2,000万円前後）と同じ価格帯です")

p.save(OUT)
print("\n".join(log))
print("saved", OUT, len(p.slides))
