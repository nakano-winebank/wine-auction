"""M&A情報REINS 試作：受信した案件メールの抽出結果を、自社の買収基準で点数づけする。

使い方: python3 score.py <deals.json> <出力フォルダ> [profile.json]
deals.json の金額単位は百万円。値が分からない項目は null。
"""
import json
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill

ESPRESSO, CREAM, BRONZE = "2B2622", "F5EFE4", "A78450"


def score_deal(d, p):
    s, why, flags = {}, [], []
    dom = p["domain"]
    if d["cat"] in dom["core"]["cats"]:
        s["業種"] = dom["core"]["points"]; why.append("本業ドメイン")
    elif d["cat"] in dom["adjacent"]["cats"]:
        s["業種"] = dom["adjacent"]["points"]; why.append("本業の隣接")
    else:
        s["業種"] = 0; flags.append("本業外（原則04）")

    w = p["region"]["weights"].get(d["region"], p["region"]["default"])
    s["地域"] = round(p["region"]["points"] * w)

    price, na = d.get("price"), d.get("na")
    full = p["price_vs_net_assets"]["points"]
    if price is not None and na:
        r = price / na
        s["純資産比"] = round(full * (1.0 if r <= 1.0 else 0.6 if r <= 1.5 else 0.28 if r <= 2.5 else 0))
        why.append(f"価格は純資産の{r:.1f}倍") if r <= 1.5 else flags.append(f"価格が純資産の{r:.1f}倍")
    elif na and price is None:
        s["純資産比"] = round(full * 0.48); why.append(f"純資産{na:,.0f}百万円・価格は交渉余地")
    else:
        s["純資産比"] = round(full * 0.2)

    earn = d.get("ebitda") if d.get("ebitda") is not None else d.get("op")
    full = p["price_vs_ebitda"]["points"]
    if earn is not None and earn <= 0:
        s["利益倍率"] = 0; flags.append("赤字・利益ほぼゼロ")
    elif earn is not None and price is not None:
        m = price / earn
        s["利益倍率"] = round(full * (1.0 if m <= 3 else 0.67 if m <= 5 else 0.33 if m <= 8 else 0))
        if m > 8:
            flags.append(f"利益の{m:.0f}倍と割高")
    else:
        s["利益倍率"] = round(full * 0.4)

    min_e = p["profitability"]["min_ebitda"]
    if earn is not None and 0 < earn < min_e:
        flags.append("利益規模が小さい")
    if price is not None and price > p["budget_max"]:
        flags.append(f"予算{p['budget_max'] // 100}億円超え")
        s["予算超過"] = -p.get("budget_penalty", 0)

    syn = p["synergy"]
    text = d["title"] + d.get("note", "")
    hits = [(k, v) for k, v in syn["keywords"].items() if k in text]
    s["シナジー"] = min(syn["points"], max([v for _, v in hits], default=0))
    if hits:
        why.append("自社事業とつながる（" + "・".join(k for k, _ in hits[:3]) + "）")

    total = sum(s.values())
    return total, s, why, flags


def next_step(d):
    if "済み" in d.get("note", "") and "IM" in d.get("note", ""):
        return "IMを読み込んで詳細分析"
    if d.get("price") is None and d.get("na"):
        return "純資産を基準に指値を打診"
    if d.get("price") is None:
        return "財務数値と希望価格を確認"
    return "NDA・IM開示を依頼"


def main():
    deals_path, out_dir = Path(sys.argv[1]), Path(sys.argv[2])
    prof_path = Path(sys.argv[3]) if len(sys.argv) > 3 else Path(__file__).with_name("profile.json")
    p = json.loads(prof_path.read_text())
    data = json.loads(deals_path.read_text())
    rows = []
    for d in data["deals"]:
        total, parts, why, flags = score_deal(d, p)
        rows.append({**d, "score": total, "parts": parts, "why": "・".join(why), "flags": "・".join(flags), "next": next_step(d)})
    rows.sort(key=lambda r: -r["score"])
    out_dir.mkdir(parents=True, exist_ok=True)

    wb = Workbook()
    head = Font(bold=True, color="FFFFFF"); fill = PatternFill("solid", fgColor=ESPRESSO)
    top_fill = PatternFill("solid", fgColor=CREAM)
    cols = ["順位", "点数", "案件", "業種", "地域", "売上", "EBITDA/営業利益", "純資産", "希望価格", "評価できる点", "気になる点", "次の一手", "出所", "受信日", "メモ"]
    ws = wb.active; ws.title = "全件ランキング"
    ws.append(cols)
    for c in ws[1]:
        c.font, c.fill, c.alignment = head, fill, Alignment(vertical="center", wrap_text=True)
    for i, r in enumerate(rows, 1):
        earn = r["ebitda"] if r["ebitda"] is not None else r["op"]
        ws.append([i, r["score"], r["title"], r["cat"], r["region"], r["sales"], earn, r["na"], r["price"], r["why"], r["flags"], r["next"], r["src"], r["date"], r["note"]])
        if i <= 10:
            for c in ws[i + 1]:
                c.fill = top_fill
        ws.cell(i + 1, 2).font = Font(bold=True, color=BRONZE if i <= 10 else "000000")
    widths = [6, 6, 44, 12, 9, 8, 14, 9, 9, 34, 30, 24, 26, 11, 50]
    for i, wdt in enumerate(widths):
        ws.column_dimensions[chr(65 + i)].width = wdt
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = Alignment(vertical="top", wrap_text=True)
    ws.freeze_panes = "D2"

    ws2 = wb.create_sheet("点数の内訳")
    keys = ["業種", "地域", "純資産比", "利益倍率", "シナジー", "予算超過"]
    ws2.append(["案件", "合計"] + keys)
    for c in ws2[1]:
        c.font, c.fill = head, fill
    for r in rows:
        ws2.append([r["title"], r["score"]] + [r["parts"].get(k, 0) for k in keys])
    ws2.column_dimensions["A"].width = 44

    ws3 = wb.create_sheet("買収基準")
    ws3.append(["項目", "配点", "考え方"])
    for c in ws3[1]:
        c.font, c.fill = head, fill
    ws3.append(["純資産比", p["price_vs_net_assets"]["points"], "価格÷純資産が1倍以下で満点（原則01）。1.5倍以下6割、2.5倍以下3割"])
    ws3.append(["利益倍率", p["price_vs_ebitda"]["points"], "価格÷EBITDA（なければ営業利益）が3倍以下で満点。5倍以下7割、8倍以下3割"])
    ws3.append(["業種", p["domain"]["core"]["points"], "本業（" + "・".join(p["domain"]["core"]["cats"]) + "）は満点、隣接は" + str(p["domain"]["adjacent"]["points"]) + "点、本業外は0点（原則04）"])
    ws3.append(["シナジー", p["synergy"]["points"], "ワイン・醸造は満点、酒類16点、宿泊・温浴・仕出し・宴会12点、ギフト・卸・百貨店8点など"])
    ws3.append(["地域", p["region"]["points"], "関東・北海道を満点、関西・東海0.7、その他は割引"])
    ws3.append(["予算超過", -p.get("budget_penalty", 0), f"希望価格が{p['budget_max'] // 100}億円を超えると減点。EBITDA{p['profitability']['min_ebitda']}百万円未満は気になる点に表示"])
    ws3.column_dimensions["C"].width = 80
    wb.save(out_dir / "REINS試作_案件ランキング.xlsx")
    (out_dir / "ranking.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1))
    for i, r in enumerate(rows[:10], 1):
        print(f"{i:2d}. {r['score']:3d}点 {r['title']} | {r['why']} | {r['flags']} | {r['next']}")
    print("total", len(rows))


if __name__ == "__main__":
    main()
