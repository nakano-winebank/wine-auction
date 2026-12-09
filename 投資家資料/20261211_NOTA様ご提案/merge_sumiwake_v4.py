# 棲み分け版（26枚）に、v4（中野さん修正版v2＋12/8の修正）の最新の内容をマージする
# 使い方：python3 merge_sumiwake_v4.py <棲み分け版pptx> <出力pptx>
# 構成・本編の言い方（ワインが本流、料理とサービスは林さんのチーム）は棲み分け版のまま。v4から入れるもの：
#  - 参考資料 p.18 事業別損益：27/9期を5か年事業計画（12/8最終版）の単体（約11億円）に
#  - 参考資料 p.20 伸びしろ、Appendix p.21〜26：VC用の会社紹介（12/8最終版）と同じ数字に
#  - p.13 資本業務提携案：「① 50%／50%」「② その他応相談」（v2で中野さんが直した形）
#  - シェフの派遣：ティエリーマルクス・アピシウスから、貴社グループのお店以外でご興味があれば（選択肢の一つ）
import copy
import os
import sys

from pptx import Presentation
from pptx.util import Inches

HERE = os.path.dirname(os.path.abspath(__file__))
SRC, OUT = sys.argv[1], sys.argv[2]
VC = os.path.join(HERE, "..", "20261201_ニッセイ様_リカバリープラン差替", "WineBank紹介_p40-45差替_リカバリープラン_20261208.pptx")

p = Presentation(SRC)
vc = Presentation(VC)
log = []


def replace(tf, old, new):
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


def tfs_of(s):
    out = []
    for sh in s.shapes:
        if sh.has_text_frame:
            out.append(sh.text_frame)
        elif sh.has_table:
            out += [c.text_frame for r in sh.table.rows for c in r.cells]
        elif sh.shape_type == 6:
            out += [g.text_frame for g in sh.shapes if g.has_text_frame]
    return out


def sub(n, old, new, notes=False):
    s = p.slides[n - 1]
    tfs = [s.notes_slide.notes_text_frame] if notes else tfs_of(s)
    ok = any(old in tf.text and replace(tf, old, new) for tf in tfs)
    assert ok, (n, old)
    log.append(f"p.{n}{'（ノート）' if notes else ''}：{old[:36]} → {new[:36]}")


def set_tf(tf, new):
    lines = new.split("\n")
    assert len(tf.paragraphs) == len(lines), (len(tf.paragraphs), new[:30])
    for para, line in zip(tf.paragraphs, lines):
        if para.text != line:
            para.runs[0].text = line
            for r in para.runs[1:]:
                r.text = ""


def set_cell(cell, v):
    set_tf(cell.text_frame, v)


def title(s):
    for sh in s.shapes:
        if sh.has_text_frame and sh.text_frame.text.strip() and sh.text_frame.text not in ("CONFIDENTIAL", "‹#›") \
                and not sh.text_frame.text.isdigit():
            return sh.text_frame.text
    return ""


T = {title(s): i + 1 for i, s in enumerate(p.slides)}
n_cap = T["一緒に始めること"]
n_cel = T["シナジー②　ハウスに、ワイン・ウイスキーのセラーを"]
n_all = T["NOT A HOTEL様と一緒に作りたいもの"]
n_sum = T["4つのシナジーで目指す数字"]
n_pl = T["事業別損益（26/9期 実績・27/9期 予算）"]
n_up = T["今後の伸びしろ：WineBank本体の予算に上乗せする5つの柱"]
n_apx = T["Appendix"]
n_tm, n_sc, n_rd, n_5y = T["ティエリーマルクスとワイナート"], T["ティエリーマルクス・ワイナートの取得スキームと資金計画"], \
    T["今回のラウンドの考え方"], T["5か年計画"]

# ── Appendix：VC用の最終版と同じ数字に（同じビルダーの出力なので要素の順番で対応。タイトル・言い方を変えた所は残す）
def items(s):
    out = []
    for sh in s.shapes:
        if sh.has_text_frame:
            out.append(sh.text_frame)
        elif sh.has_table:
            out += [c.text_frame for r in sh.table.rows for c in r.cells]
    return out


KEEP = {"ティエリーマルクスとワイナート", "5か年計画", "オーベルジュ\x0bワイナート\n新CLUB他", "‹#›",
        "世界観を各地で届けられる海外ブランドと、ワイン好きに直接届くメディアを、WineBankの直営で"}
for ai, bi in [(n_tm, 1), (n_sc, 2), (n_rd, 3), (n_5y, 4)]:
    x, y = items(p.slides[ai - 1]), items(vc.slides[bi - 1])
    assert len(x) == len(y), (ai, len(x), len(y))
    for tf1, tf2 in zip(x, y):
        if tf1.text == tf2.text or tf1.text in KEEP or tf1.text.isdigit():
            continue
        if tf1.text.startswith("世界観を、各地で届けられる"):
            # 棲み分け版の見出しは残し、本文だけ「料理の考え方を各地のチームが受け継ぐ」に
            set_tf(tf1, "世界観を、各地で届けられる\nティエリー・マルクス氏の料理の考え方を、各地のチームが受け継いで出店する。カギは良い物件と人")
            log.append(f"p.{ai}：世界観を、各地で届けられる（本文）→ 料理の考え方を各地のチームが受け継ぐ")
            continue
        log.append(f"p.{ai}：{tf1.text[:30]!r} → {tf2.text[:30]!r}")
        set_tf(tf1, tf2.text)
tbl = [sh for sh in p.slides[n_5y - 1].shapes if sh.has_table][0].table
for ri in (1, 2):
    ref = tbl.cell(ri, 4).text_frame.paragraphs[0].runs[0]._r
    for ci in (5, 6):
        r = tbl.cell(ri, ci).text_frame.paragraphs[0].runs[0]._r
        if r.rPr is not None:
            r.remove(r.rPr)
        r.insert(0, copy.deepcopy(ref.rPr))
log.append(f"p.{n_5y}：WineBankの2029・2030年度の灰色（仮置き）をやめた")
for n in (n_tm, n_sc, n_rd, n_5y):
    sub(n, "（12/5 TM地方店版・ワイナートFIX版に更新）", "（12/8 5か年事業計画の最終版に更新）", notes=True)
sub(n_apx, "2026年12月4日の最新版", "2026年12月8日の最新版")

# ── 参考資料：事業別損益（27/9期 計画、約11億円）
s = p.slides[n_pl - 1]
sub(n_pl, "事業別損益（26/9期 実績・27/9期 予算）", "事業別損益（26/9期 実績・27/9期 計画）")
sub(n_pl, "27/9期は売上12億円・営業利益0.55億円の予算（私募ファンド5億円を含む）",
    "27/9期は売上約11億円・営業利益0.5億円の計画（私募ファンド4.8億円を含む）")
t1, t2 = [sh.table for sh in s.shapes if sh.has_table]
replace(t1.cell(0, 4).text_frame, "27/9期 予算", "27/9期 計画")
SEG = {"EC・酒販店卸": ["210.6", "43.0", "▲6.2"], "ワインテック（私募ファンド含む）": ["689.8", "141.2", "34.7"],
       "その他（店舗運営・経営指導料等）": ["216.4", "196.6", "75.7"], "本部": ["0.0", "0.0", "▲78.7"],
       "合計（管理会計）": ["1,116.8", "405.3", "49.9"]}
for r in t1.rows:
    if r.cells[0].text in SEG:
        for j, v in enumerate(SEG.pop(r.cells[0].text)):
            set_cell(r.cells[4 + j], v)
assert not SEG
replace(t2.cell(0, 2).text_frame, "27/9期 予算", "27/9期 計画")
ALL = {"売上高": "1,116.8", "売上総利益": "405.3", "営業利益": "49.9", "営業外損益": "▲15.0",
       "経常利益": "34.9", "特別損益": "―", "当期純利益": "34.9"}
for r in t2.rows:
    if r.cells[0].text in ALL:
        set_cell(r.cells[2], ALL.pop(r.cells[0].text))
assert not ALL
log.append(f"p.{n_pl} 表：27/9期 売上 1,200.0→1,116.8、粗利 389.5→405.3、営業利益 54.9→49.9、経常・純利益 39.9→34.9")
sub(n_pl, "27/9期の予算は、既存事業5.9億円＋私募ファンド5億円＋その他1.1億円。",
    "27/9期の計画は、EC・酒販店卸とワインテック4.2億円＋私募ファンド4.8億円＋その他（経営指導料・店舗運営）2.2億円。"
    "合計には全社調整（売上総利益＋24.4百万円）を含む。")

# ── 参考資料：伸びしろ
sub(n_up, "今後の伸びしろ：WineBank本体の予算に上乗せする5つの柱", "今後の伸びしろ：WineBank本体の計画に上乗せする5つの柱")
sub(n_up, "本体の予算（2030年度 売上27億円・営業利益2.4億円）に、新しい柱を加えて売上48億円・営業利益6.1億円へ",
    "本体の計画（2030年度 売上27億円・営業利益2.5億円）に、新しい柱を加えて売上48億円・営業利益6.3億円へ")
sub(n_up, "シェフ個人に依存しない、ブランドと仕組みで伸ばせる業態。", "ブランドの世界観を、各地のチームで届ける業態。")
sub(n_up, "2030年度 売上1.7～3.0億円", "2030年度 売上1.6億円")
t21 = [sh for sh in p.slides[n_up - 1].shapes if sh.has_table][0].table
ROWS = {1: ["11.0／0.5", "14.2／1.0", "17.9／1.6", "21.9／2.1", "26.9／2.5"],
        2: ["13.5／0.6", "19.3／1.3", "28.2／3.4", "37.5／4.9", "47.8／6.3"]}
for ri, vals in ROWS.items():
    replace(t21.cell(ri, 0).text_frame, "（予算）", "") if "（予算）" in t21.cell(ri, 0).text else None
    for ci, v in enumerate(vals, 1):
        set_cell(t21.cell(ri, ci), v)
log.append(f"p.{n_up} 表：本体 11.0／0.5 → 26.9／2.5、新計画 13.5／0.6 → 47.8／6.3")
sub(n_up, "2029・2030年度の本体は予算の伸びで延長した仮置き。",
    "数値は5か年事業計画（12/8最終版）。本体はグループ内取引（ティエリーマルクスからの経営指導料）を消去した数字（27/9期の単体は11.2億円）。")
sub(n_up, "利益はほぼ同じで、売上は下がった（31/9期 連結55→48億円）。",
    "12/8に5か年事業計画の最終版に更新（31/9期 連結売上47.8億円・営業利益6.3億円、本体26.9億円・2.5億円）。", notes=True)

# ── 資本業務提携案：① 50%／50%、② その他応相談
s = p.slides[n_cap - 1]
sh = {x.text_frame.text: x for x in s.shapes if x.has_text_frame}
b1 = sh["第一希望\n① 50%／50%\nNOT A HOTEL様・中野"]
first = b1.text_frame.paragraphs[0]._p
first.getparent().remove(first)
b2 = sh["② 66%／34%\nNOT A HOTEL様・中野"]
second = b2.text_frame.paragraphs[1]._p
second.getparent().remove(second)
replace(b2.text_frame, "② 66%／34%", "② その他応相談")
b2.left = Inches(5.55)
b3 = sh["③ 100%\nNOT A HOTEL様"]
b3._element.getparent().remove(b3._element)
frame = [x for x in s.shapes if not x.has_text_frame or x.text_frame.text == ""]
frame = [x for x in frame if abs(x.top - Inches(3.95)) < Inches(0.02) and x.width > Inches(8)][0]
frame.width = Inches(7.27)
log.append(f"p.{n_cap}：資本業務提携案を「① 50%／50%」「② その他応相談」に（第一希望・③100%を外した）")
sub(n_cap, "資本の形は、お送りした優先順位（①50/50 ②66/34 ③100%）のとおりだが、柔軟に。",
    "資本の形は①50/50を軸に、その他も柔軟に。", notes=True)

# ── シェフの派遣：選択肢の一つ（ティエリーマルクス・アピシウスから、貴社グループのお店以外でご興味があれば）
sub(n_cel, "TMのイベント（当社の売上）", "シェフの派遣（選択肢の一つ）")
sub(n_cel, "ティエリーマルクスのブランドイベント 1回20万円", "ティエリーマルクス・アピシウスから。貴社グループのお店以外で、ご興味があれば")
sub(n_cel, "TMのブランドイベント", "シェフの派遣（選択肢）")
sub(n_cel, "12→24→36回×20万円（シェフ2名、年数回の特別な会）", "12→24→36回×20万円（シェフ2名。ご興味のある拠点で）")
sub(n_cel, "日々の料理・料理人と、日々のワインの選定はこれまでどおり（置き換えない）。",
    "日々の料理・料理人と、日々のワインの選定はこれまでどおり（置き換えない）。シェフの派遣は選択肢の一つで、貴社グループのお店以外でご興味があれば。")
sub(n_cel, "料理人の派遣は林さんのチームの領域なので、当社はティエリーマルクスのブランドイベント（年数回の特別な会）に限る。",
    "料理人は林さんのチームの領域。ティエリーマルクス・アピシウスのシェフの派遣は選択肢の一つとして、貴社グループのお店以外でご興味があれば（1回20万円・2名、クルージングと同じ形）。",
    notes=True)
sub(n_all, "ティエリーマルクスのイベントも", "ご希望に応じてシェフの派遣も")
sub(n_sum, "② ハウスのセラー・イベント", "② ハウスのセラー・シェフの派遣")

p.save(OUT)
print("\n".join(log))
print("saved", OUT, len(p.slides))
