"""REINS 報告メールの本文（スマホ向けカード型HTML＋プレーンテキスト）を作る。

使い方:
  python3 render_email.py <ranking.json> <出力フォルダ> --period "12/19〜12/21" \
      [--excluded "除外の説明"] [--inboxes "wine-bank 5件・adval 12件・gmail 3件"] [--top 10]
出力: email.html（htmlBody 用）と email.txt（body 用）
"""
import argparse
import html
import json
from pathlib import Path

FONT = "'メイリオ',Meiryo,'Hiragino Kaku Gothic ProN','ヒラギノ角ゴ ProN W3','Yu Gothic','游ゴシック',sans-serif"
BASE = f"font-family:{FONT};color:#000000;"
ACCOUNT = "nakano@wine-bank.co.jp"


def yen(v):
    """百万円単位の数値を「1.17億円」「4,230万円」に。"""
    if v is None:
        return "—"
    if abs(v) >= 100:
        s = f"{v / 100:.2f}".rstrip("0").rstrip(".")
        return f"{s}億円"
    return f"{v * 100:,.0f}万円"


def price_text(r):
    p = yen(r.get("price")) if r.get("price") is not None else "応相談"
    return p + (f"＋{r['price_extra']}" if r.get("price_extra") else "")


def mail_url(r):
    if r.get("url"):
        return r["url"]
    return f"https://mail.google.com/mail/?authuser={ACCOUNT}#all/{r['thread']}" if r.get("thread") else ""


def earn_label(r):
    if r.get("ebitda") is not None:
        return "EBITDA", r["ebitda"]
    return "営業利益", r.get("op")


def esc(s):
    return html.escape(str(s or ""))


def card(i, r):
    e_label, e_val = earn_label(r)
    cell = f"{BASE}width:50%;padding:6px 8px;background:#F5EFE4;border:1px solid #FFFFFF;font-size:13px;vertical-align:top;"
    nums = (
        f'<table role="presentation" cellpadding="0" cellspacing="0" style="width:100%;border-collapse:collapse;margin:8px 0 6px 0;">'
        f'<tr><td style="{cell}">売上<br><b style="font-size:15px;">{yen(r.get("sales"))}</b></td>'
        f'<td style="{cell}">{e_label}<br><b style="font-size:15px;">{yen(e_val)}</b></td></tr>'
        f'<tr><td style="{cell}">純資産<br><b style="font-size:15px;">{yen(r.get("na"))}</b></td>'
        f'<td style="{cell}">希望価格<br><b style="font-size:15px;">{esc(price_text(r))}</b></td></tr></table>'
    )
    def line(mark, label, text):
        if not text:
            return ""
        items = [t for t in str(text).split("／") if t]
        if len(items) == 1:
            return f'<div style="{BASE}font-size:13px;margin:3px 0;"><b>{mark} {label}</b>　{esc(items[0])}</div>'
        lis = "".join(f'<div style="{BASE}font-size:13px;margin:1px 0 1px 1em;text-indent:-1em;">・{esc(t)}</div>' for t in items)
        return f'<div style="{BASE}font-size:13px;margin:4px 0 2px 0;"><b>{mark} {label}</b></div>{lis}'

    url = mail_url(r)
    link = (
        f'<div style="margin-top:10px;"><a href="{esc(url)}" style="font-family:{FONT};display:inline-block;'
        f'padding:7px 14px;border:1px solid #6F665F;border-radius:6px;color:#000000;text-decoration:none;font-size:13px;">'
        f'元メールを開く ›</a></div>' if url else ""
    )
    status = r.get("status", "")
    return (
        f'<div style="{BASE}border:1px solid #B4A99E;border-radius:10px;padding:12px 14px;margin:0 0 14px 0;background:#FFFFFF;">'
        f'<div style="{BASE}font-size:13px;">{i}位　<b style="font-size:22px;">{r["score"]}</b>点'
        f'<span style="float:right;font-size:12px;border:1px solid #B4A99E;border-radius:10px;padding:1px 8px;">{esc(status)}</span></div>'
        f'<div style="{BASE}font-size:16px;font-weight:bold;line-height:1.5;margin:6px 0 2px 0;">{esc(r["title"])}</div>'
        f'<div style="{BASE}font-size:12px;">{esc(r.get("cat"))}｜{esc(r.get("region"))}｜{esc(r.get("src"))}</div>'
        f"{nums}"
        f'{line("◎", "評価", r.get("why"))}{line("△", "注意", r.get("flags"))}{line("→", "次の一手", r.get("next"))}'
        f"{link}</div>"
    )


def build(rows, period, excluded, forwarded, top):
    shown = rows[:top]
    hot = [r for r in shown if r["score"] >= 60]
    head = f'<div style="{BASE}font-size:14px;margin:0 0 10px 0;">対象：{esc(period)}　新着<b>{len(rows)}件</b>'
    if forwarded:
        head += f"（受信箱別 {esc(forwarded)}）"
    head += "</div>"
    if hot:
        items = "".join(
            f'<div style="{BASE}font-size:14px;margin:4px 0;">・<b>{esc(r["title"])}</b>（{r["score"]}点）'
            + (f'<br><span style="font-size:12px;">　{esc("／".join(f for f in r.get("flags", "").split("／") if f.startswith(("価格に未確定", "数字に矛盾"))))}</span>'
               if any(k in r.get("flags", "") for k in ("価格に未確定", "数字に矛盾")) else "")
            + "</div>"
            for r in hot
        )
        head += f'<div style="{BASE}border:2px solid #000000;border-radius:10px;padding:10px 12px;margin:0 0 14px 0;"><div style="{BASE}font-size:15px;font-weight:bold;">★ 特に注目</div>{items}</div>'
    note = f'<div style="{BASE}font-size:12px;margin:0 0 14px 0;">数字はメルマガ・ノンネーム情報によるもので、サイト・IMと異なることがあります。「要確認」の案件は、問い合わせ前に数字を確かめてください。</div>'
    cards = "".join(card(i, r) for i, r in enumerate(shown, 1))
    foot = f'<div style="{BASE}font-size:11px;margin-top:6px;">'
    if excluded:
        foot += f"除外：{esc(excluded)}<br>"
    foot += "点数は profile.json（買収基準v2・点検v3）による機械的な評価です。</div>"
    body = f'<div style="{BASE}max-width:600px;margin:0 auto;font-size:14px;line-height:1.6;">{head}{note}{cards}{foot}</div>'

    txt = [f"対象：{period}　新着{len(rows)}件" + (f"（受信箱別 {forwarded}）" if forwarded else ""), ""]
    if hot:
        txt += ["★ 特に注目"] + [f"・{r['title']}（{r['score']}点）" for r in hot] + [""]
    for i, r in enumerate(shown, 1):
        e_label, e_val = earn_label(r)
        txt += [
            f"{i}位 {r['score']}点 【{r.get('status', '')}】",
            r["title"],
            f"{r.get('cat')}｜{r.get('region')}｜{r.get('src')}",
            f"売上 {yen(r.get('sales'))} ／ {e_label} {yen(e_val)} ／ 純資産 {yen(r.get('na'))} ／ 希望価格 {price_text(r)}",
        ]
        txt += [f"◎ 評価　{r['why'].replace('／', ' / ')}"] if r.get("why") else []
        txt += [f"△ 注意　{r['flags'].replace('／', ' / ')}"] if r.get("flags") else []
        txt += [f"→ 次の一手　{r.get('next', '')}", f"元メール：{mail_url(r)}", ""]
    if excluded:
        txt.append(f"除外：{excluded}")
    txt.append("点数は profile.json（買収基準v2・点検v3）による機械的な評価です。")
    return body, "\n".join(txt)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ranking")
    ap.add_argument("out")
    ap.add_argument("--period", required=True)
    ap.add_argument("--excluded", default="")
    ap.add_argument("--inboxes", "--forwarded", dest="forwarded", default="")
    ap.add_argument("--top", type=int, default=10)
    a = ap.parse_args()
    rows = json.loads(Path(a.ranking).read_text())
    h, t = build(rows, a.period, a.excluded, a.forwarded, a.top)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "email.html").write_text(h)
    (out / "email.txt").write_text(t)
    print(f"email.html {len(h):,} chars / email.txt {len(t):,} chars / {min(a.top, len(rows))} cards")


if __name__ == "__main__":
    main()
