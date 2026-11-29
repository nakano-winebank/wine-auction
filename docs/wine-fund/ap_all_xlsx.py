import json,sys,openpyxl
from openpyxl.styles import Font,PatternFill,Alignment
d=json.load(open(sys.argv[1])); out=sys.argv[2]
order={'ブルゴーニュ':0,'ボルドー':1,'シャンパーニュ':2,'その他':3}
d.sort(key=lambda o:(order[o['reg']],o['src']=='価格なし',-((o['ev'] or 0)-o['p2'])*o['q']))
wb=openpyxl.Workbook(); ws=wb.active; ws.title='全在庫'
ws.append(['旧アピシウス在庫（P2保有）全銘柄：①P5に卸す値段 − ②P2原価']); ws['A1'].font=Font(bold=True,size=13)
ws.append(['①＝楽天最安値（税込）÷1.1×0.9516×0.755。参照楽天価格は「同一VT」以外は仮置き。黄色欄に同一VTの楽天最安値を入れると置き換わります。②＝WineBankがP2に売った価格（税抜）。'])
ws.append([])
ws.append(['地域','商品コード','銘柄','本数','②P2原価(税抜/本)','価格根拠','参照楽天価格(税込)','楽天最安値(税込)←確認','①卸値(税抜/本)','①卸値合計(税抜)','②P2原価合計(税抜)','①−②差益(税抜)','差益率'])
for c in ws[4]: c.font=Font(bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='2B2622'); c.alignment=Alignment(wrap_text=True)
yel=PatternFill('solid',fgColor='FFF2CC')
for i,o in enumerate(d):
    n=5+i
    ws.append([o['reg'],o['code'],o['name'],o['q'],o['p2'],o['src'],round(o['rk']) if o['rk'] else None,None,
      f'=IF(AND(H{n}="",G{n}=""),"",ROUND(IF(H{n}="",G{n},H{n})/1.1*0.9516129*0.755,0))',
      f'=IF(I{n}="","",I{n}*D{n})',f'=E{n}*D{n}',f'=IF(I{n}="","",J{n}-K{n})',f'=IF(I{n}="","",L{n}/J{n})'])
    ws[f'H{n}'].fill=yel; ws[f'M{n}'].number_format='0.0%'
    for col in 'EGIJKL': ws[f'{col}{n}'].number_format='#,##0'
last=4+len(d); t=last+2
ws.append([]); ws.append(['合計','','',f'=SUM(D5:D{last})','','','','','',f'=SUM(J5:J{last})',f'=SUMIF(J5:J{last},"<>",K5:K{last})',f'=SUM(L5:L{last})',f'=L{t}/J{t}'])
ws[f'M{t}'].number_format='0.0%'
for col in 'JKL': ws[f'{col}{t}'].number_format='#,##0'
for col,w in zip('ABCDEFGHIJKLM',[11,16,58,6,12,9,13,14,12,13,13,13,8]): ws.column_dimensions[col].width=w
ws.freeze_panes='D5'; wb.save(out)
