# -*- coding: utf-8 -*-
"""WineBank 27年9月期（第56期 2026/10〜2027/09）事業計画（単体・予算）を生成する。
出発点：26/9期の確定決算書（fy26.py）＋戸髙さん5か年事業計画の27/9期月次値（todaka27.py）。
実行：cd out/plan27 && python3 build27.py"""
import sys; sys.path.insert(0, '.')
from fy26 import PL as P26, SALES as S26, SGA as G26, SGA_MAP, BS as B26
from todaka27 import TODAKA_MM as TM, TODAKA_SGA as TS
import openpyxl, openpyxl.utils, openpyxl.worksheet.properties
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as CL
from openpyxl.formatting.rule import CellIsRule

CASE = sys.argv[1] if len(sys.argv) > 1 else 'A'    # A＝P5の2回目 / B＝P5からの販売益
SCEN = {'A': 1, 'B': 2}[CASE]
CNAME = {'A': 'A案（P5の2回目あり）', 'B': 'B案（P5からの販売益あり）'}[CASE]
OUT = {'A': 'WineBank_27年9月期_事業計画_A案_P5の2回目.xlsx', 'B': 'WineBank_27年9月期_事業計画_B案_P5販売益.xlsx'}[CASE]
F = 'メイリオ'
BK = Font(name=F); BL = Font(name=F, color='1F4E9E', bold=True); SB = Font(name=F, bold=True)
HD = Font(name=F, bold=True, color='FFFFFF'); SM = Font(name=F, size=9, color='7F7F7F')
NT = Font(name=F, size=9, color='333333'); RD = Font(name=F, size=9, color='C00000', bold=True)
HF = PatternFill('solid', fgColor='1A1A1A'); SF = PatternFill('solid', fgColor='EDEBE6')
YL = PatternFill('solid', fgColor='FFF4CC'); TF = PatternFill('solid', fgColor='F4F3EF')
OR_ = PatternFill('solid', fgColor='E8EEF7'); UP = PatternFill('solid', fgColor='EAF4E4')
TB = Border(top=Side(style='thin', color='1A1A1A'))
YEN = '#,##0;▲#,##0;-'; PCT = '0.0%'
MONTHS = ['2026/10', '2026/11', '2026/12', '2027/01', '2027/02', '2027/03',
          '2027/04', '2027/05', '2027/06', '2027/07', '2027/08', '2027/09']
M0 = 4                                  # 月次の先頭列（D）
MC = [CL(M0 + i) for i in range(12)]    # D..O
TC = CL(M0 + 12)                        # P：年計
NC = M0 + 13                            # Q：備考

wb = Workbook(); wb.remove(wb.active)
red = CellIsRule(operator='lessThan', formula=['0'], font=Font(name=F, color='C00000'))


def bar(ws, r, t, span=NC - 1):
    for c in range(2, 2 + span):
        ws.cell(r, c).fill = HF
    ws.cell(r, 2, t).font = HD


def hdr(ws, r, labels, c0=2):
    for j, t in enumerate(labels):
        c = ws.cell(r, c0 + j, t); c.font = HD; c.fill = HF
        c.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)


def inp(ws, r, c, v, fmt=YEN):
    x = ws.cell(r, c, v); x.number_format = fmt; x.font = BL; x.fill = YL; return x


def fml(ws, r, c, v, fmt=YEN, bold=False, fill=None):
    x = ws.cell(r, c, v); x.number_format = fmt; x.font = SB if bold else BK
    if fill: x.fill = fill
    return x


def month_hdr(ws, r, first='科目'):
    hdr(ws, r, [first, ''] + [m[2:].replace('/', '年') + '月' for m in MONTHS] + ['年計', '備考'])


def widths(ws, first=40):
    ws.column_dimensions['A'].width = 2
    ws.column_dimensions['B'].width = first
    ws.column_dimensions['C'].width = 3
    for c in MC: ws.column_dimensions[c].width = 13
    ws.column_dimensions[TC].width = 15
    ws.column_dimensions[CL(NC)].width = 62


# ======================================================================
# 前提
# ======================================================================
p = wb.create_sheet('前提')
widths(p, 50)
p['B1'] = '27年9月期（第56期：2026年10月〜2027年9月）事業計画　前提'; p['B1'].font = Font(name=F, bold=True, size=15)
p['B2'] = '黄色のセル＝入力値（変えるとすべてのシートに反映）。赤字の説明＝未確定。単位：円（税抜）。WineBank単体。'; p['B2'].font = SM
R = {}
r = 4; bar(p, r, '【1】数字の出どころ')
src = ['① 26/9期（前期）実績：決算書_20261223_1831.pdf（12/23 株主総会招集通知に添付して提出した版）。売上の内訳だけは残高試算表12/22版（合計は決算書と一致）。',
       '② 既存事業（EC・業務用卸／ワインテック／テラス・賃貸等）の売上・粗利、経営指導料、販管費（区分別）は、戸髙さん「WineBank_5か年事業計画_27-31期」（12/18更新）の27/9期の月次値をそのまま採用。',
       '　→ 3か年計画（out/plan3y、10/20指示ベース）ではなく戸髙さん版を採用。理由：月次・事業別・販管費区分別まで作り込まれた最新版で、5か年計画として外部に出している数字と揃うため。',
       '　→ 3か年計画との主な違い：経営指導料は3か年計画80百万円＋コンサル12.5百万円に対し、戸髙さん版52.5百万円。ワインテックの大口販売（5件・144.5百万円）は戸髙さん版のみ。',
       '③ 戸髙さん版から差し替えた点：P5②3億円分（計上月を切替式）、P5管理料（5億円×2%＝年1,000万円を今期計上）、P5の2回目・販売益（どちらか一方）、役員報酬（1行・入力式）、営業外・税。',
       '④ P5からの追加の利益は「2回目（2億円の追加販売・粗利7,000万円）」と「P5からの販売益（最大6,000万円）」のどちらか一方だけが入る前提。前提の「P5の追加分」で切り替え（1＝2回目、2＝販売益、0＝なし）。',
       '⑤ 期首の残高（現預金・借入・未払税金など）は26/9期末の決算書の貸借対照表から。']
for t in src:
    r += 1; p.cell(r, 2, t).font = NT

r += 2; bar(p, r, '【2】切り替え・単一の入力')
r += 1; hdr(p, r, ['項目', '', '入力値', '', '説明'])
p.merge_cells(start_row=r, start_column=6, end_row=r, end_column=NC)
singles = [
    ('p5_amt', 'P5②3億円分 P5への売上（卸値・税抜）', 266829834, YEN, 'P2→WineBank→P5。卸値266,829,834円（税込293,512,817円）。総額で計上。WineBankの3億円はP5への売掛金として保有。'),
    ('p5_gp', 'P5②3億円分 粗利', 0, YEN, '仕入値＝卸値（P2に差益を残す）ので0。仕入値を約2.52億円にすると約1,500万円。'),
    ('p5_m', 'P5②3億円分 計上月（月番号：1＝10月、2＝11月、3＝12月…）', 3, '0', '★未確定：11月末か12/1か（12/16のMTGメモでは12/1へ寄せる話）。初期値は12月（3）。'),
    ('mf_base', 'P5管理料 対象の出資金', 500000000, YEN, '中野さん指示（予算）：5億円（投資家2億円＋WineBankの3億円）。2億円にすると投資家分のみ（年400万円）。'),
    ('mf_rate', 'P5管理料 料率（年）', 0.02, PCT, '匿名組合契約：出資金×年2%。'),
    ('mf_m', 'P5管理料 計上開始月（月番号）', 3, '0', '年額（出資金×2%）を今期の粗利（原価なし）として、開始月〜9月で按分して計上。12月開始で月100万円×10か月＝1,000万円（戸髙さん版と同じ）。'),
    ('scen', '★P5の追加分（1＝2回目、2＝販売益、0＝どちらもなし）', SCEN, '0', '★どちらか一方だけが入る前提。両方が同時に入ることはない。'),
    ('p52_amt', '（1）P5 2回目 売上（税抜）', 200000000, YEN, '戸髙さん版：2027年8月に2億円。P5に2億円の資金（新しい投資家の出資か、ワインの売却代金）があることが条件。'),
    ('p52_gp', '（1）P5 2回目 粗利', 70000000, YEN, '★戸髙さん版の月次モデルの値。同じファイルの私募案件シートでは1,000万円と食い違い。'),
    ('p52_m', '（1）P5 2回目 計上月（月番号）', 11, '0', '戸髙さん版：2027年8月（11）。'),
    ('up', '（2）P5からの販売益', 60000000, YEN, '★最大額。P5が5億円分のワインを市場に売り切った場合。売上＝粗利として計上（原価なし）。'),
    ('up_m', '（2）P5からの販売益 計上月（月番号）', 11, '0', '2027年8月（11）。匿名組合の最初の分配対象期間が2027年8月31日までのため。'),
    ('up_cash', '（2）販売益の入金（1＝期中、0＝翌期）', 0, '0', '匿名組合契約の分配は8月末から3か月以内（2027年11月まで）のため、初期値は翌期の入金。'),
    ('yaku', '役員報酬 月額（役員全員の合計）', 2104000, YEN, '★未確定：26/9期末の月額210.4万円（年2,524.8万円）を仮置き。個人別は載せない。月額・役員構成が決まったら差し替え（人件費の合計は変わらず、給与側との内訳だけが動く）。'),
    ('ni', '営業外収益（年）', 0, YEN, '26/9期は46万円（受取利息など）。保守的に0。'),
    ('int', '支払利息（年）', 12778241, YEN, '26/9期実績と同額（借入残高がほぼ同じ前提）。月割り。戸髙さん版は営業外費用1,500万円。'),
    ('tax', '法人税等（均等割など）', 550180, YEN, '繰越欠損金があるため所得課税はなし。26/9期と同額を9月に計上（支払いは翌期）。'),
    ('tax_m', '法人税等 計上月（月番号）', 12, '0', '9月（12）。'),
    ('cash0', '期首 現預金（2026/9末）', B26['現金及び預金'], YEN, '決算書の貸借対照表。'),
    ('ltr', '長期借入金 約定返済（月額）', 4093000, YEN, '★返済予定表で要確認：2026/7試算表の約定返済額4,093,000円。期首の長期借入金397,522,000円。'),
    ('tax0', '期首の未払消費税等・未払法人税等の支払', B26['未払消費税等'] + B26['未払法人税等'], YEN, '未払消費税等2,140,800円＋未払法人税等637,300円。'),
    ('tax0_m', '上記の支払月（月番号）', 2, '0', '11月（2）＝申告期限。'),
]
for k, lab, v, fmt, nt in singles:
    r += 1; R[k] = r
    p.cell(r, 2, lab).font = BK
    inp(p, r, 4, v, fmt)
    x = p.cell(r, 6, nt); x.font = RD if '★' in nt else NT
    p.merge_cells(start_row=r, start_column=6, end_row=r, end_column=NC)
S = lambda k: f"'前提'!$D${R[k]}"

r += 2; bar(p, r, '【3】月次の入力（戸髙さん5か年計画 12/18版の27/9期の値）')
r += 1; month_hdr(p, r, '項目')
monthly = [
    ('s_ec', '既存：EC・業務用卸 売上', TM['EC/酒販店卸 売上'], '楽天・Yahoo!・TWM、Wine la Table・APICIUSなど業務用、Thierry Marx（2027/4開業）を含む'),
    ('g_ec', '既存：EC・業務用卸 粗利', TM['EC/酒販店卸 粗利'], ''),
    ('s_wt', '既存：ワインテック 売上（私募を除く）', TM['ワインテック 売上'], '投資の大口販売（5件・144.5百万円）、オークション、小口・MP、ワインマイル（2027/1開始）'),
    ('g_wt', '既存：ワインテック 粗利（私募を除く）', TM['ワインテック 粗利'], ''),
    ('s_ot', '既存：その他（テラス・賃貸等）売上', TM['その他 売上'], 'レストラン・事務所賃貸など。月13,657,666円'),
    ('g_ot', '既存：その他 粗利', TM['その他 粗利'], ''),
    ('g_adj', '既存：粗利の全社調整', TM['全社調整 粗利'], '戸髙さん版の調整（積み上げの粗利を実績の粗利率に合わせる差額）。売上はなし'),
    ('s_kei', '経営指導料（原価なし）', TM['経営指導料'], '★戸髙さん版：年52.5百万円（月4,375,000円）。3か年計画では80百万円'),
    ('sg_hr', '販管費：人件費（役員報酬を含む）', TS['人件費'], '戸髙さん版の人員計画（法定福利15%込み）。役員報酬は【2】の入力で分けて表示'),
    ('sg_rent', '販管費：地代家賃', TS['地代家賃'], ''),
    ('sg_dep', '販管費：減価償却費', TS['減価償却費'], 'マイルシステム関連10百万円を含む（戸髙さん版の注記）'),
    ('sg_fee', '販管費：支払手数料', TS['支払手数料'], 'オークションシステム利用料（月20万円）を含む'),
    ('sg_out', '販管費：業務委託費・支払報酬', TS['業務委託費・支払報酬'], ''),
    ('sg_ad', '販管費：広告宣伝・販促費', [a + b for a, b in zip(TS['広告宣伝・販促費'], TM['ワインマイル 広告宣伝費'])], 'ワインマイルのSNS広告など月100万円（2027/1〜）を含む'),
    ('sg_ship', '販管費：発送配達費', TS['発送配達費'], ''),
    ('sg_wh', '販管費：倉庫・保管料', TS['倉庫・保管料'], ''),
    ('sg_adm', '販管費：管理諸費', TS['管理諸費'], ''),
    ('sg_oth', '販管費：その他経費', TS['その他経費'], '通信交通・水道光熱・交際・保険・消耗品・租税公課など'),
]
for k, lab, vals, nt in monthly:
    r += 1; R[k] = r; p.cell(r, 2, lab).font = BK
    for i, v in enumerate(vals): inp(p, r, M0 + i, v)
    fml(p, r, M0 + 12, f'=SUM({MC[0]}{r}:{MC[11]}{r})', bold=True, fill=TF)
    p.cell(r, NC, nt).font = RD if '★' in nt else NT

r += 2; bar(p, r, '【4】資金繰りの月次入力')
r += 1; month_hdr(p, r, '項目')
cash_in = [
    ('c_p5in', 'P5からの入金（②代金・税込）', [0, 40000000] + [0] * 10, '11月末にGA様出資分から4,000万円を受領済み。残りはP5がワインを売ってから回収（売掛金で保有）'),
    ('c_p2out', 'P2への支払（②仕入代金・税込）', [0, 0, 40000000] + [0] * 9, '★受け取った4,000万円をP2に渡す案（12/16メール）。残りはP5から回収した時に支払う'),
    ('c_mf', 'P5管理料の入金のずれ（−＝未収）', [0] * 12, '管理料は計上月に入金する前提。半年ごとの入金にする場合はここで調整'),
    ('c_new', '新規借入', [0] * 12, '必要に応じて入力'),
    ('c_wc', '在庫・運転資本の増減（＋＝資金増）', [0] * 12, '在庫の圧縮、買掛金・売掛金の増減など。初期値0（在庫740.8百万円を維持）'),
    ('c_capex', '設備投資', [0] * 12, '初期値0'),
]
for k, lab, vals, nt in cash_in:
    r += 1; R[k] = r; p.cell(r, 2, lab).font = BK
    for i, v in enumerate(vals): inp(p, r, M0 + i, v)
    fml(p, r, M0 + 12, f'=SUM({MC[0]}{r}:{MC[11]}{r})', bold=True, fill=TF)
    p.cell(r, NC, nt).font = RD if '★' in nt else NT
Pm = lambda k, i: f"'前提'!{MC[i]}{R[k]}"

r += 2; R['mno'] = r; p.cell(r, 2, '月番号（計算用）').font = SM
for i in range(12): fml(p, r, M0 + i, i + 1, '0')
MN = lambda i: f"'前提'!{MC[i]}${R['mno']}"
p.freeze_panes = 'D4'

# ======================================================================
# 月次PL
# ======================================================================
m = wb.create_sheet('月次PL')
widths(m, 42)
m['B1'] = f'27年9月期　月次損益計画（単体）　{CNAME}'; m['B1'].font = Font(name=F, bold=True, size=15)
m['B2'] = '単位：円（税抜）。数字はすべて「前提」シートから計算。'; m['B2'].font = SM
r = 4; month_hdr(m, r)
L = {}


def line(ws, D, key, label, fn, bold=False, fill=None, note='', total=True):
    global r
    r += 1; D[key] = r
    ws.cell(r, 2, label).font = SB if bold else BK
    for i in range(12): fml(ws, r, M0 + i, fn(i), bold=bold, fill=fill)
    if total: fml(ws, r, M0 + 12, f'=SUM({MC[0]}{r}:{MC[11]}{r})', bold=True, fill=fill or TF)
    if note: ws.cell(r, NC, note).font = NT
    if bold:
        for c in range(2, NC): ws.cell(r, c).border = TB


def sec(ws, t, fill=SF):
    global r
    r += 1
    for c in range(2, NC + 1): ws.cell(r, c).fill = fill
    ws.cell(r, 2, t).font = SB


mf_fn = lambda i: f"=IF({MN(i)}>={S('mf_m')},{S('mf_base')}*{S('mf_rate')}/(13-{S('mf_m')}),0)"
sec(m, '売上高')
line(m, L, 's_ec', '　EC・業務用卸', lambda i: f"={Pm('s_ec', i)}")
line(m, L, 's_wt', '　ワインテック（私募を除く）', lambda i: f"={Pm('s_wt', i)}")
line(m, L, 's_ot', '　その他（テラス・賃貸等）', lambda i: f"={Pm('s_ot', i)}")
line(m, L, 's_kei', '　経営指導料', lambda i: f"={Pm('s_kei', i)}")
line(m, L, 's_p5', '　P5②3億円分（P2→WineBank→P5）', lambda i: f"=IF({MN(i)}={S('p5_m')},{S('p5_amt')},0)", note='計上月は前提で切替（初期値12月）')
line(m, L, 's_p52', '　P5 2回目', lambda i: f"=IF(AND({S('scen')}=1,{MN(i)}={S('p52_m')}),{S('p52_amt')},0)", note='A案のときだけ計上')
line(m, L, 's_up', '　P5からの販売益', lambda i: f"=IF(AND({S('scen')}=2,{MN(i)}={S('up_m')}),{S('up')},0)", note='B案のときだけ計上。原価なし')
line(m, L, 's_mf', '　P5管理料（5億円×年2%）', mf_fn, note='年額を開始月〜9月で按分。原価なし')
line(m, L, 'sales', '売上高 計', lambda i: f'=SUM({MC[i]}{L["s_ec"]}:{MC[i]}{L["s_mf"]})', bold=True, fill=OR_)
sec(m, '売上総利益')
line(m, L, 'g_ec', '　EC・業務用卸', lambda i: f"={Pm('g_ec', i)}")
line(m, L, 'g_wt', '　ワインテック（私募を除く）', lambda i: f"={Pm('g_wt', i)}")
line(m, L, 'g_ot', '　その他（テラス・賃貸等）', lambda i: f"={Pm('g_ot', i)}")
line(m, L, 'g_adj', '　粗利の全社調整', lambda i: f"={Pm('g_adj', i)}", note='戸髙さん版の調整額')
line(m, L, 'g_kei', '　経営指導料', lambda i: f'={MC[i]}{L["s_kei"]}')
line(m, L, 'g_p5', '　P5②3億円分', lambda i: f"=IF({MN(i)}={S('p5_m')},{S('p5_gp')},0)", note='仕入値＝卸値で0')
line(m, L, 'g_p52', '　P5 2回目', lambda i: f"=IF(AND({S('scen')}=1,{MN(i)}={S('p52_m')}),{S('p52_gp')},0)")
line(m, L, 'g_up', '　P5からの販売益', lambda i: f'={MC[i]}{L["s_up"]}')
line(m, L, 'g_mf', '　P5管理料', lambda i: f'={MC[i]}{L["s_mf"]}')
line(m, L, 'gp', '売上総利益 計', lambda i: f'=SUM({MC[i]}{L["g_ec"]}:{MC[i]}{L["g_mf"]})', bold=True, fill=OR_)
line(m, L, 'cogs', '（参考）売上原価', lambda i: f'={MC[i]}{L["sales"]}-{MC[i]}{L["gp"]}')
line(m, L, 'gpr', '（参考）売上総利益率', lambda i: f'=IF({MC[i]}{L["sales"]}=0,0,{MC[i]}{L["gp"]}/{MC[i]}{L["sales"]})')
for cc in range(M0, M0 + 13): m.cell(L['gpr'], cc).number_format = PCT
m.cell(L['gpr'], M0 + 12).value = f'=IF({TC}{L["sales"]}=0,0,{TC}{L["gp"]}/{TC}{L["sales"]})'
sec(m, '販売費及び一般管理費')
line(m, L, 'x_yaku', '　役員報酬', lambda i: f"={S('yaku')}", note='役員全員の合計（前提で入力）')
line(m, L, 'x_hr', '　給与・雑給・法定福利（役員以外）', lambda i: f"={Pm('sg_hr', i)}-{MC[i]}{L['x_yaku']}", note='戸髙さん版の人件費−役員報酬')
for k, lab in [('sg_rent', '地代家賃'), ('sg_dep', '減価償却費'), ('sg_fee', '支払手数料'), ('sg_out', '業務委託費・支払報酬'),
               ('sg_ad', '広告宣伝・販促費'), ('sg_ship', '発送配達費'), ('sg_wh', '倉庫・保管料'), ('sg_adm', '管理諸費'), ('sg_oth', 'その他経費')]:
    line(m, L, 'x_' + k, '　' + lab, lambda i, k=k: f"={Pm(k, i)}")
line(m, L, 'sga', '販管費 計', lambda i: f'=SUM({MC[i]}{L["x_yaku"]}:{MC[i]}{L["x_sg_oth"]})', bold=True, fill=OR_)
line(m, L, 'op', '営業利益', lambda i: f'={MC[i]}{L["gp"]}-{MC[i]}{L["sga"]}', bold=True, fill=OR_)
line(m, L, 'ni', '　営業外収益', lambda i: f"={S('ni')}/12")
line(m, L, 'ne', '　営業外費用（支払利息）', lambda i: f"={S('int')}/12")
line(m, L, 'ord', '経常利益', lambda i: f'={MC[i]}{L["op"]}+{MC[i]}{L["ni"]}-{MC[i]}{L["ne"]}', bold=True, fill=OR_)
line(m, L, 'xl', '　特別損益', lambda i: '=0', note='見込まない')
line(m, L, 'pt', '税引前当期純利益', lambda i: f'={MC[i]}{L["ord"]}+{MC[i]}{L["xl"]}', bold=True)
line(m, L, 'tax', '　法人税、住民税及び事業税', lambda i: f"=IF({MN(i)}={S('tax_m')},{S('tax')},0)")
line(m, L, 'net', '当期純利益', lambda i: f'={MC[i]}{L["pt"]}-{MC[i]}{L["tax"]}', bold=True, fill=OR_)
r += 1
line(m, L, 'cum', '（参考）経常利益の累計', lambda i: f'=SUM(${MC[0]}{L["ord"]}:{MC[i]}{L["ord"]})', total=False)
m.freeze_panes = 'D5'
m.conditional_formatting.add(f'D5:{TC}{r}', red)
Lm = lambda k: f"'月次PL'!{TC}{L[k]}"

# ======================================================================
# 26/9期比較
# ======================================================================
c = wb.create_sheet('26-9期比較')
for col, w in zip('ABCDEFG', [2, 40, 17, 17, 17, 9, 74]): c.column_dimensions[col].width = w
c['B1'] = '26/9期（実績）と27/9期（計画）の比較'; c['B1'].font = Font(name=F, bold=True, size=15)
c['B2'] = '26/9期＝決算書_20261223_1831.pdf。27/9期＝月次PLの年計。単位：円'; c['B2'].font = SM
r = 4; hdr(c, r, ['科目', '26/9期 実績', '27/9期 計画', '増減', '増減率', '主な理由'])
C = {}
OTH = sum(G26[a] for a in SGA_MAP['その他経費'])
rows = [
    ('sales', '売上高', P26['売上高'], 'sales', True,
     '26/9期はP5①2億円分181.8百万円（WineBank→P2）とアレンジメント報酬45.5百万円の一過性を含む。27/9期はP5②266.8百万円（粗利0）を総額で計上し、' + {'A': '2回目200.0百万円', 'B': '販売益60.0百万円'}[CASE] + 'を含む'),
    ('cogs', '売上原価', P26['売上原価'], 'cogs', False, 'P5②の仕入266.8百万円を含む'),
    ('gp', '売上総利益', P26['売上総利益'], 'gp', True,
     '26/9期の粗利にはP5関連75.5百万円（①粗利30.0＋アレンジメント報酬45.5）を含む。27/9期のP5関連は管理料10.0百万円と、' + {'A': '2回目70.0百万円', 'B': '販売益60.0百万円'}[CASE]),
    ('x_yaku', '　役員報酬', G26['役員報酬'], 'x_yaku', False, '期末月額210.4万円×12を仮置き（未確定）'),
    ('x_hr', '　給与・雑給・法定福利（役員以外）', sum(G26[a] for a in SGA_MAP['給与・雑給・法定福利（役員以外）']), 'x_hr', False,
     '戸髙さん版の人員計画（ワインテックで2027/1・4・7に各1名採用）'),
    ('x_sg_rent', '　地代家賃', G26['地代家賃'], 'x_sg_rent', False, ''),
    ('x_sg_dep', '　減価償却費', G26['減価償却費'], 'x_sg_dep', False, 'マイルシステム関連10百万円を含む'),
    ('x_sg_fee', '　支払手数料', G26['支払手数料'], 'x_sg_fee', False, ''),
    ('x_sg_out', '　業務委託費・支払報酬', G26['業務委託料'] + G26['支払報酬'], 'x_sg_out', False, ''),
    ('x_sg_ad', '　広告宣伝・販促費', G26['広告宣伝・販売促進費'], 'x_sg_ad', False, 'ワインマイルのSNS広告9百万円（2027/1〜）'),
    ('x_sg_ship', '　発送配達費', G26['発送配達費'], 'x_sg_ship', False, ''),
    ('x_sg_wh', '　倉庫・保管料', 0, 'x_sg_wh', False, '26/9期は他の科目に含まれる'),
    ('x_sg_adm', '　管理諸費', G26['管理諸費'], 'x_sg_adm', False, ''),
    ('x_sg_oth', '　その他経費', OTH, 'x_sg_oth', False, '通信交通・水道光熱・交際・保険・消耗品・租税公課など18科目の合計'),
    ('sga', '販管費 計', P26['販管費'], 'sga', True, ''),
    ('op', '営業利益', P26['営業利益'], 'op', True, ''),
    ('ni', '営業外収益', P26['営業外収益'], 'ni', False, '保守的に0'),
    ('ne', '営業外費用', P26['営業外費用'], 'ne', False, '支払利息は26/9期と同額。雑損失は見込まない'),
    ('ord', '経常利益', P26['経常利益'], 'ord', True, ''),
    ('xl', '特別損益', -P26['特別損失'], 'xl', False, '26/9期は固定資産除却損38.7百万円・和解金0.9百万円'),
    ('pt', '税引前当期純利益', P26['税引前当期純利益'], 'pt', True, ''),
    ('tax', '法人税等', P26['法人税等'], 'tax', False, ''),
    ('net', '当期純利益', P26['当期純利益'], 'net', True, ''),
]
for k, lab, v26, lk, bold, why in rows:
    r += 1; C[k] = r
    c.cell(r, 2, lab).font = SB if bold else BK
    fml(c, r, 3, v26, bold=bold)
    fml(c, r, 4, f'={Lm(lk)}', bold=bold, fill=OR_ if bold else None)
    fml(c, r, 5, f'=D{r}-C{r}', bold=bold)
    fml(c, r, 6, f'=IF(C{r}=0,"-",(D{r}-C{r})/ABS(C{r}))', PCT)
    c.cell(r, 7, why).font = NT
    if bold:
        for cc in range(2, 8): c.cell(r, cc).border = TB
r += 1; C['chk'] = r; c.cell(r, 2, '検算：26/9期の列の計算').font = SM
fml(c, r, 3, f'=IF(AND(C{C["sales"]}-C{C["cogs"]}=C{C["gp"]},C{C["gp"]}-C{C["sga"]}=C{C["op"]},'
             f'C{C["op"]}+C{C["ni"]}-C{C["ne"]}=C{C["ord"]},C{C["ord"]}+C{C["xl"]}=C{C["pt"]},C{C["pt"]}-C{C["tax"]}=C{C["net"]},'
             f'SUM(C{C["x_yaku"]}:C{C["x_sg_oth"]})=C{C["sga"]}),"OK","NG")', '@')

r += 2; bar(c, r, '【参考】26/9期 売上の内訳（残高試算表12/22版。合計は決算書と一致）と27/9期の対応', 6)
r += 1; hdr(c, r, ['26/9期の科目', '26/9期 実績', '', '', '', '27/9期の計画での扱い'])
how = {'商品売上高': 'EC・業務用卸、ワインテック、P5②。うち181.8百万円はP5①（WineBank→P2、9/30）で27/9期にはない',
       '会員売上': 'ワインテック（CLUB会費など）', 'レストラン売上高': 'その他（テラス・賃貸等）', '販売手数料': 'ワインテック（オークション）',
       '業務受託収入': '経営指導料（52.5百万円）', '管理業務受託': '—', '管理委託期中報酬': 'ワインテック', 'アレンジメント報酬': 'なし（前期で完了した取りまとめの報酬）',
       '事務所賃貸料': 'その他（テラス・賃貸等）'}
r0 = r + 1
for k, v in S26.items():
    r += 1; c.cell(r, 2, k).font = BK; fml(c, r, 3, v); c.cell(r, 7, how.get(k, '')).font = NT
r += 1; C['s_tot'] = r; c.cell(r, 2, '合計').font = SB; fml(c, r, 3, f'=SUM(C{r0}:C{r - 1})', bold=True, fill=TF)
fml(c, r, 4, f'=IF(C{r}=C{C["sales"]},"決算書と一致","不一致")', '@')
c.freeze_panes = 'C5'

# ======================================================================
# 月次資金繰り
# ======================================================================
f = wb.create_sheet('月次資金繰り')
widths(f, 50)
f['B1'] = '27年9月期　月次資金繰り表（簡易）'; f['B1'].font = Font(name=F, bold=True, size=15)
f['B2'] = '期首の現預金51,439,412円（26/9期末）から。損益は発生月に入出金する前提（P5②は掛けのため別建て）。消費税の納付は期首未払分のみ。P5からの販売益は翌期入金の前提（前提で切替）。'; f['B2'].font = SM
r = 4; month_hdr(f, r)
K = {}
PLm = lambda k, i: f"'月次PL'!{MC[i]}{L[k]}"
end_row = r + 16
line(f, K, 'beg', '月初 現預金', lambda i: f"={S('cash0')}" if i == 0 else f'={MC[i - 1]}{end_row}', bold=True, fill=TF, total=False)
line(f, K, 'op', '　営業利益', lambda i: f'={PLm("op", i)}')
line(f, K, 'dep', '　＋減価償却費（資金の出ない費用）', lambda i: f'={PLm("x_sg_dep", i)}')
line(f, K, 'p5', '　−P5②の粗利（掛けのため入金まで資金にならない）', lambda i: f'=-{PLm("g_p5", i)}', note='粗利0の初期値では0')
line(f, K, 'p5in', '　＋P5からの入金（②代金）', lambda i: f"={Pm('c_p5in', i)}")
line(f, K, 'p2out', '　−P2への支払（②仕入代金）', lambda i: f"=-{Pm('c_p2out', i)}")
line(f, K, 'mf', '　±P5管理料の入金のずれ', lambda i: f"={Pm('c_mf', i)}")
line(f, K, 'up', '　−P5販売益のうち翌期の入金分', lambda i: f'=-{PLm("s_up", i)}*(1-{S("up_cash")})', note='B案のみ')
line(f, K, 'nio', '　＋営業外収益−支払利息', lambda i: f'={PLm("ni", i)}-{PLm("ne", i)}')
line(f, K, 'tax0', '　−期首の未払消費税等・法人税等の支払', lambda i: f"=IF({MN(i)}={S('tax0_m')},-{S('tax0')},0)")
line(f, K, 'wc', '　±在庫・運転資本の増減', lambda i: f"={Pm('c_wc', i)}")
line(f, K, 'capex', '　−設備投資', lambda i: f"=-{Pm('c_capex', i)}")
line(f, K, 'ltr', '　−長期借入金 約定返済', lambda i: f"=-{S('ltr')}")
line(f, K, 'new', '　＋新規借入', lambda i: f"={Pm('c_new', i)}")
line(f, K, 'net', '当月の収支', lambda i: f'=SUM({MC[i]}{K["op"]}:{MC[i]}{K["new"]})', bold=True, fill=OR_)
line(f, K, 'end', '月末 現預金', lambda i: f'={MC[i]}{K["beg"]}+{MC[i]}{K["net"]}', bold=True, fill=OR_, total=False)
assert K['end'] == end_row, (K['end'], end_row)
fml(f, K['end'], M0 + 12, f'={MC[11]}{K["end"]}', bold=True, fill=OR_)
r += 2; K['min'] = r; f.cell(r, 2, '期中の最低残高').font = SB
fml(f, r, 4, f'=MIN({MC[0]}{K["end"]}:{MC[11]}{K["end"]})', bold=True, fill=YL)
f.cell(r, 6, '0を下回る月は追加の資金手当て（新規借入・在庫の圧縮・P5からの早期回収など）が必要').font = RD
r += 2; bar(f, r, '【参考】期末時点の主な残高（計画上の概算）')
ref = [('P5への売掛金（②代金の未回収・税込）', f"=ROUND(({S('p5_amt')}+{S('p5_gp')}*0)*1.1,0)-SUM('前提'!{MC[0]}{R['c_p5in']}:{MC[11]}{R['c_p5in']})",
        '卸値税込293,512,817円−入金。P5がワインを市場に売ってから回収'),
       ('P2への買掛金（②仕入代金の未払・税込）', f"=ROUND(({S('p5_amt')}-{S('p5_gp')})*1.1,0)-SUM('前提'!{MC[0]}{R['c_p2out']}:{MC[11]}{R['c_p2out']})",
        'P5から回収した時に支払う（バック・トゥ・バック）前提'),
       ('長期借入金 残高', f"={B26['長期借入金']}-{S('ltr')}*12+SUM('前提'!{MC[0]}{R['c_new']}:{MC[11]}{R['c_new']})",
        '期首397,522,000円−約定返済＋新規借入（新規は長期で借りる前提）'),
       ('短期借入金 残高', f"={B26['短期借入金']}", '借り換えで維持する前提')]
for lab, fm, nt in ref:
    r += 1; f.cell(r, 2, lab).font = BK; fml(f, r, 4, fm); f.cell(r, 6, nt).font = NT
f.conditional_formatting.add(f'D5:{TC}{K["end"]}', red)
f.conditional_formatting.add(f'D{K["min"]}', red)
f.freeze_panes = 'D5'

# ======================================================================
# 期首BS
# ======================================================================
b = wb.create_sheet('期首BS(26-9末)')
for col, w in zip('ABCD', [2, 34, 18, 70]): b.column_dimensions[col].width = w
b['B1'] = '期首の貸借対照表（2026年9月30日・決算書）'; b['B1'].font = Font(name=F, bold=True, size=15)
b['B2'] = '資金繰りの起点。単位：円'; b['B2'].font = SM
r = 4; hdr(b, r, ['科目', '金額', '備考'])
bsn = {'現金及び預金': '資金繰りの期首残高', '売掛金': '9/30にP2向け2億円は中野からの借入2億円と相殺済み',
       '商品': '期末在庫740.8百万円（P5向けは含まない）', '買掛金': 'P2向けを含む',
       '預り金': '9/24入金の2億円は相殺により消込み済み', '未払消費税等': '11月に支払う前提（前提シート）',
       '未払法人税等': '同上', '長期借入金': '約定返済は前提シートで入力'}
for k, v in B26.items():
    r += 1
    bold = '合計' in k
    b.cell(r, 2, k).font = SB if bold else BK
    fml(b, r, 3, v, bold=bold, fill=TF if bold else None)
    b.cell(r, 4, bsn.get(k, '')).font = NT
r += 1; b.cell(r, 2, '検算（資産＝負債＋純資産）').font = SM
fml(b, r, 3, f'=IF({B26["資産の部合計"]}={B26["負債・純資産の部合計"]},"OK","NG")', '@')

# ======================================================================
# 未確定事項
# ======================================================================
u = wb.create_sheet('未確定事項')
for col, w in zip('ABCDEF', [2, 5, 30, 46, 64, 26]): u.column_dimensions[col].width = w
u['B1'] = '中野さんに決めていただきたいこと（未確定事項）'; u['B1'].font = Font(name=F, bold=True, size=15)
u['B2'] = '影響額は初期値からの営業利益の増減（年額・概算）'; u['B2'].font = SM
r = 4; hdr(u, r, ['No', '項目', '現在の置き方（初期値）', '選択肢と営業利益への影響', '前提シートのセル'])
items = [
    ('P5の2回目（A案）', '売上2億円・粗利7,000万円を2027年8月に計上', 'P5に2億円の資金があることが条件（新しい投資家の出資か、ワインの売却代金）。粗利は戸髙さん版の中で7,000万円と1,000万円に食い違い。1,000万円なら営業利益は▲6,000万円', '（1）P5 2回目 売上・粗利'),
    ('P5からの販売益（B案）', '最大額の6,000万円を2027年8月に計上', '8月末までにP5が5億円分を売り切ることが条件。匿名組合契約の第11条第3項には、WineBankへの成果報酬を費用にできる定めがない。受け取り方（出資者としての分配、販売手数料、契約の変更）を決める必要がある。分配なら営業外収益になり、営業利益には入らない', '（2）P5からの販売益'),
    ('3億円の扱い（売掛金か出資か）', '売掛金', '売掛金のままだと、P5の利益の分配を受ける権利がなく、管理料の対象にもならない（年400万円）。出資なら管理料は5億円が対象で、利益の約60％の分配を受けられる', '—'),
    ('P5管理料の対象出資金', '5億円×年2%＝年1,000万円（12月〜9月で按分）', '投資家の2億円のみにすると年400万円で▲600万円。厳密に月割り（12月〜）だと5億円でも833万円', 'P5管理料 対象の出資金・開始月'),
    ('P5②の計上月', '12月（12/1）', '11月末にしても年間の損益は同じ（粗利0）。月次の形と11月の試算表が変わる', 'P5②3億円分 計上月'),
    ('P5②のP2からの仕入値', '卸値と同額（粗利0、P2に差益16.8百万円）', '仕入値を約2.52億円にするとWineBankの粗利＋1,500万円（P2は約1.8百万円）', 'P5②3億円分 粗利'),
    ('役員報酬', '月210.4万円（26/9期末の水準）×12＝2,524.8万円', '月額・役員構成が決まったら差し替え。注意：人件費の合計は戸髙さん版の90.7百万円で固定しているため、役員報酬を変えても給与側が同額動くだけで営業利益は変わらない。人件費の総額が変わる場合は月次入力「販管費：人件費」を直す。総額が前年の枠内なら株主総会の決議は不要', '役員報酬 月額'),
    ('経営指導料', '戸髙さん版の年52.5百万円', '3か年計画（10/20指示）の80百万円＋コンサル12.5百万円にすると＋4,000万円', '月次入力「経営指導料」'),
    ('ワインテックの大口販売', '戸髙さん版の5件・144.5百万円（粗利39.0百万円）', '件数が1件減ると売上▲2,500万円・粗利▲675万円', '月次入力（戸髙さん版の値）'),
    ('資金繰り', '新規借入0、在庫は740.8百万円のまま', '月次資金繰りの最低残高がマイナスになる月は、借入・在庫圧縮・P5からの早期回収のいずれかが必要', '資金繰りの月次入力'),
    ('長期借入金の約定返済', '月4,093,000円（2026/7試算表）', '返済予定表で確認して差し替え', '長期借入金 約定返済'),
    ('粗利の全社調整', '戸髙さん版の＋24.4百万円をそのまま採用', '売上の裏付けがない調整額（積み上げの粗利を実績の粗利率に合わせる差額）。外すと営業利益は▲24.4百万円', '月次入力「既存：粗利の全社調整」'),
    ('P5からの回収とP2への支払', '11月に4,000万円受領、12月に4,000万円をP2へ。残り2億5,351万円は期末も売掛・買掛のまま', '4,000万円の名目（吉田さんと相談中）が決まれば入出金の月を調整', '資金繰りの月次入力'),
]
for i, (a, bb, cc, dd) in enumerate(items, 1):
    r += 1
    for j, v in enumerate([i, a, bb, cc, dd]):
        x = u.cell(r, 2 + j, v); x.font = BK if j else SB
        x.alignment = Alignment(wrap_text=True, vertical='top')
    u.row_dimensions[r].height = 52

# ======================================================================
# P5シナリオ比較
# ======================================================================
q = wb.create_sheet('P5シナリオ比較')
for col, w in zip('ABCDEFG', [2, 30, 19, 19, 19, 19, 60]): q.column_dimensions[col].width = w
q['B1'] = 'P5の追加分によるちがい（27年9月期・年計）'; q['B1'].font = Font(name=F, bold=True, size=15)
q['B2'] = f'このファイルの選択：{CNAME}。前提シートを変えると、3つとも自動で変わる。単位：円（税抜）'; q['B2'].font = SM
r = 4; hdr(q, r, ['科目', 'どちらもなし', 'A案：P5の2回目', 'B案：P5からの販売益', 'B案−A案', '備考'])
PL = lambda k: Lm(k)
add = {'sales': ('p52_amt', 'up'), 'gp': ('p52_gp', 'up'), 'sga': None, 'op': ('p52_gp', 'up'), 'ord': ('p52_gp', 'up'), 'net': ('p52_gp', 'up')}
for k, lab, nt in [('sales', '売上高', '2回目は2億円の売上、販売益は6,000万円だけが売上になる'), ('gp', '売上総利益', ''), ('sga', '販管費', '同じ'),
                   ('op', '営業利益', '販売益を分配で受け取る場合は営業外収益になり、B案の営業利益は「どちらもなし」と同じになる'),
                   ('ord', '経常利益', ''), ('net', '当期純利益', '繰越欠損金の範囲内で、法人税等は均等割だけの前提')]:
    r += 1; q.cell(r, 2, lab).font = SB
    if add[k]:
        base = (f"{Lm(k)}-IF({S('scen')}=1,{S(add[k][0])},0)-IF({S('scen')}=2,{S(add[k][1])},0)")
        fml(q, r, 3, f'={base}'); fml(q, r, 4, f"=C{r}+{S(add[k][0])}", bold=True, fill=OR_); fml(q, r, 5, f"=C{r}+{S(add[k][1])}", bold=True, fill=UP)
    else:
        for cc in (3, 4, 5): fml(q, r, cc, f'={Lm(k)}')
    fml(q, r, 6, f'=E{r}-D{r}'); q.cell(r, 7, nt).font = NT
r += 1; q.cell(r, 2, '売上総利益率').font = BK
for cc, col in ((3, 'C'), (4, 'D'), (5, 'E')): fml(q, r, cc, f'={col}6/{col}5', PCT)
r += 1; q.cell(r, 2, '期末の現預金').font = SB
endc = f"'月次資金繰り'!{TC}{K['end']}"
fml(q, r, 3, f"={endc}-IF({S('scen')}=1,{S('p52_gp')},0)-IF({S('scen')}=2,{S('up')}*{S('up_cash')},0)")
fml(q, r, 4, f"=C{r}+{S('p52_gp')}", bold=True, fill=OR_); fml(q, r, 5, f"=C{r}+{S('up')}*{S('up_cash')}", bold=True, fill=UP)
fml(q, r, 6, f'=E{r}-D{r}'); q.cell(r, 7, 'A案は8月に代金を受け取る前提。B案は入金が翌期（2027年11月まで）の前提').font = NT
for rr in range(5, r + 1): q.cell(rr, 7).alignment = Alignment(wrap_text=True, vertical='top')
q.conditional_formatting.add(f'C5:F{r}', red)

order = ['前提', 'P5シナリオ比較', '月次PL', '26-9期比較', '月次資金繰り', '期首BS(26-9末)', '未確定事項']
wb._sheets = [wb[n] for n in order]
for ws in wb.worksheets:
    ws.sheet_view.showGridLines = False
    # 数字が「###」にならないよう、狭い列を広げる（余白用のA列は除く）
    for col in range(2, ws.max_column + 1):
        d = ws.column_dimensions[openpyxl.utils.get_column_letter(col)]
        if (d.width or 0) < 15.5: d.width = 15.5
    # 印刷は横向き・横1ページに収める
    ws.page_setup.orientation = 'landscape'; ws.page_setup.paperSize = 8
    ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr = openpyxl.worksheet.properties.PageSetupProperties(fitToPage=True)
wb.save(OUT)
print('saved', OUT)
