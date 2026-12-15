---
name: document-font-biz-udp
description: 中野さん（WineBank）向けに作る資料のフォント指定。PDF・Excel・Word・PowerPoint・HTMLなど、社内外に出す資料やファイルを作るときは必ずこのスキルに従い、フォントを「BIZ UDPゴシック」に統一する。資料・リスト・PDF・見積書・提案書・表の作成や体裁の修正のときに使う。
---

# 資料のフォントは「BIZ UDPゴシック」に統一する

中野さんの指示（2026/12/15）：「これからフォントは全てBIZ UDPでお願いします」。
IPAゴシックなどの等幅フォントは「AIっぽい」ので使わない。メイリオはMicrosoftの有償フォントで、この環境では使えずPDFにも埋め込めないため、見た目が近く読みやすいBIZ UDPゴシック（モリサワ、SIL Open Font License）を使う。

## 1. フォントファイル
- このスキルの `fonts/` に同梱：`BIZUDPGothic-Regular.ttf`、`BIZUDPGothic-Bold.ttf`（ライセンスは `fonts/COPYRIGHT.txt`）。
- 見つからない場合は Debian パッケージから取る：
  `apt-get download fonts-morisawa-bizud-gothic && dpkg-deb -x fonts-morisawa-bizud-gothic*.deb ext`
  → `ext/usr/share/fonts/truetype/bizud-gothic/` にTTFがある。
- GitHub（google/fonts）からは取れない環境がある。

## 2. 形式ごとの指定方法

### PDF（reportlab）
```python
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping
F='.claude/skills/document-font-biz-udp/fonts/'
pdfmetrics.registerFont(TTFont('JP', F+'BIZUDPGothic-Regular.ttf'))
pdfmetrics.registerFont(TTFont('JPB', F+'BIZUDPGothic-Bold.ttf'))
addMapping('JP',0,0,'JP'); addMapping('JP',1,0,'JPB'); addMapping('JP',0,1,'JP'); addMapping('JP',1,1,'JPB')
# ParagraphStyle(fontName='JP') ／ TableStyle ('FONT',...,'JP') ／ 見出しは 'JPB' か <b>
```
- 欧文も同じフォントで組む（日本語と欧文を混ぜても違和感がない）。
- BIZ UDPゴシックは欧文が少し大きめなので、表の見出しは折り返さないよう列幅に余裕を持たせる（例：Vintage列16mm、Qty列10mm、本文7.2pt）。
- 作成後に `pdffonts` で BIZUDPGothic が埋め込まれていることを確認する。

### Excel（openpyxl）
- `Font(name='BIZ UDPゴシック', ...)` を全セルに指定する（見出し・本文・注記とも）。
- 既存ファイルを直すときは、全シートの使用セルのフォント名だけを差し替え、太字・色・サイズは保つ。

### Word（python-docx）・PowerPoint（python-pptx）
- 本文・見出しのフォント名を「BIZ UDPゴシック」に指定する。Wordは東アジア用フォント（`w:eastAsia`）も同じ名前にする。

### HTML・アーティファクト
- `font-family: "BIZ UDPGothic", "BIZ UDPゴシック", sans-serif;`。Webフォントが必要ならGoogle Fonts の `BIZ UDPGothic` を読み込む。

## 3. 適用例
- `output/202612クローズドワインリスト.pdf`（海外投資家向けワインリスト、2026/12/15）：本文・表・見出しすべてBIZ UDPゴシック。
