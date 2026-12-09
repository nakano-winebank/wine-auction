# NOT A HOTEL様ご提案 v3 → v4（12/8 中野さんの指示）
# 使い方：python3 apply_v4_edits.py NOT_A_HOTEL様_ご提案_WineBank_20261211v3.pptx <出力pptx>
#  1. p.19 事業別損益：27/9期を予算（12.0億円）から5か年事業計画の最終版（単体 約11億円）に
#  2. p.6「SBI提携」→「大手証券会社と提携」
#  3. シェフの派遣は「選択肢の一つ。貴社グループのお店以外で、ご興味があれば」の扱いに（p.10・11・16）
import sys

from pptx import Presentation

SRC, OUT = sys.argv[1], sys.argv[2]
p = Presentation(SRC)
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


def set_cell(cell, v):
    para = cell.text_frame.paragraphs[0]
    para.runs[0].text = v
    for r in para.runs[1:]:
        r.text = ""


# ── 1. p.19：27/9期を5か年事業計画（12/8最終版）の単体の数字に（部門別PL（年次）27/9期、本部費配賦前）
s19 = p.slides[18]
sub(19, "事業別損益（26/9期 実績・27/9期 予算）", "事業別損益（26/9期 実績・27/9期 計画）")
sub(19, "27/9期は売上12億円・営業利益0.55億円の予算（私募ファンド5億円を含む）",
    "27/9期は売上約11億円・営業利益0.5億円の計画（私募ファンド4.8億円を含む）")
t1, t2 = [sh.table for sh in s19.shapes if sh.has_table]
replace(t1.cell(0, 4).text_frame, "27/9期 予算", "27/9期 計画")
SEG = {"EC・酒販店卸": ["210.6", "43.0", "▲6.2"],
       "ワインテック（私募ファンド含む）": ["689.8", "141.2", "34.7"],
       "その他（店舗運営・経営指導料等）": ["216.4", "196.6", "75.7"],
       "本部": ["0.0", "0.0", "▲78.7"],
       "合計（管理会計）": ["1,116.8", "405.3", "49.9"]}
for r in t1.rows:
    k = r.cells[0].text
    if k in SEG:
        for j, v in enumerate(SEG.pop(k)):
            set_cell(r.cells[4 + j], v)
assert not SEG, SEG
replace(t2.cell(0, 2).text_frame, "27/9期 予算", "27/9期 計画")
ALL = {"売上高": "1,116.8", "売上総利益": "405.3", "営業利益": "49.9", "営業外損益": "▲15.0",
       "経常利益": "34.9", "特別損益": "―", "当期純利益": "34.9"}
for r in t2.rows:
    k = r.cells[0].text
    if k in ALL:
        set_cell(r.cells[2], ALL.pop(k))
assert not ALL, ALL
log.append("p.19 表：27/9期 売上 1,200.0→1,116.8、粗利 389.5→405.3、営業利益 54.9→49.9、経常・純利益 39.9→34.9")
sub(19, "27/9期の予算は、既存事業5.9億円＋私募ファンド5億円＋その他1.1億円。",
    "27/9期の計画は、EC・酒販店卸とワインテック4.2億円＋私募ファンド4.8億円＋その他（経営指導料・店舗運営）2.2億円。"
    "合計には全社調整（売上総利益＋24.4百万円）を含む。")

# p.21：本体の行は「グループ内取引を消去した数字」なので、単体（約11億円）との関係を一言で
sub(21, "本体はグループ内取引を消去した数字で、27/9期は参考資料の予算（12.0億円）と区分・前提が一部異なる。",
    "本体はグループ内取引（ティエリーマルクスからの経営指導料）を消去した数字（27/9期の単体は11.2億円）。")
sub(21, "今後の伸びしろ：WineBank本体の予算に上乗せする5つの柱", "今後の伸びしろ：WineBank本体の計画に上乗せする5つの柱")

# ── 2. p.6：証券会社の名前を出さない
sub(6, "SBI提携/世界初ワインST", "大手証券会社と提携／世界初ワインST")

# ── 3. シェフの派遣は選択肢の一つ（貴社グループのお店以外で、ご興味があれば）
sub(10, "シェフの派遣と、ハウスのワイン・ウイスキーのセラー", "ハウスのワイン・ウイスキーのセラー。ご希望に応じてシェフの派遣も")
sub(11, "日帰りできる拠点を中心にシェフを派遣し、ハウスにワイン・ウイスキーのセラーを。",
    "ハウスにワイン・ウイスキーのセラーを。シェフの派遣は選択肢の一つとして。")
s11 = p.slides[10]
card = [sh for sh in s11.shapes if sh.has_text_frame and sh.text_frame.text == "シェフの派遣"][0]
replace(card.text_frame, "シェフの派遣", "シェフの派遣（選択肢の一つ）")
log.append("p.11：カード見出し シェフの派遣 → シェフの派遣（選択肢の一つ）")
sub(11, "当社の売上。1回20万円・シェフ2名（クルージングと同じ形）",
    "ティエリーマルクス・アピシウスから。貴社グループのお店以外で、ご興味があれば")
sub(11, "数字は当社の試算による目標で、条件はご相談。 セラー",
    "数字は当社の試算による目標で、条件はご相談。 シェフの派遣（1回20万円・2名、クルージングと同じ形）は選択肢の一つで、貴社グループのお店以外でご興味があればご一緒したい。セラー")
sub(11, "シェフの派遣は、クルージングのケータリングと同じく",
    "シェフの派遣は選択肢の一つ。貴社グループのお店（林様のチーム）以外で、ご興味があれば。料理は林様のチーム、当社はワインの裏側が基本。派遣する場合は、クルージングのケータリングと同じく",
    notes=True)
sub(15, "① シェフの派遣・ワイン会／セラー", "① セラー・ワイン会／シェフの派遣")
sub(16, "数拠点でダイニングとセラーを試行し、ワイン会を月1回。", "数拠点でセラーを試行し、ワイン会を月1回。")
sub(16, "全ハウスにダイニングとセラー。", "全ハウスにセラー。")

p.save(OUT)
print("\n".join(log))
print("saved", OUT, len(p.slides))
