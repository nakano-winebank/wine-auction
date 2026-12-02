# -*- coding: utf-8 -*-
"""スマサポ(9342)×あどばる 株式交換 2:1（企業価値比 スマサポ2：あどばる1）
   太田家と中野の持分を揃えるための中野の必要資金"""
import csv
SM=2_405_200
OTA={'CABO DA ROCA':790_000,'太田 卓利':456_300,'太田 玲':63_016}   # 2026/3/31 半期報告書ベース
ADV_TOT=201_616
ADV={'ビジョン':94_400,'中野 邦人':74_000,'BOS':10_000,'エアトリ':8_000,'KUMA':6_000,
     'フィル・カンパニー':4_000,'ベクトル':3_216,'アンビション':2_000}
NEW=SM//2                      # 1,202,600株
R=NEW/ADV_TOT
TOT=SM+NEW
ota=sum(OTA.values()); nak=round(ADV['中野 邦人']*R); viz=round(ADV['ビジョン']*R)
print(f'交換比率 あどばる1株→スマサポ{R:.4f}株  交付{NEW:,}  交換後発行済{TOT:,}')
print(f'太田家 {ota:,} 単体{ota/SM:.2%} → 交換後{ota/TOT:.2%}')
print(f'中野  {nak:,} {nak/TOT:.2%} / ビジョン {viz:,} {viz/TOT:.2%}')
PX=[600,672,831.5,1000]
# A 第三者割当で太田家と同数
X=ota-nak; T2=TOT+X
print(f'\nA 第三者割当 {X:,}株 希薄化{X/TOT:.2%} → 両者 {ota/T2:.2%}')
for p in PX: print(f'   @{p}: {X*p/1e8:.2f}億 (90%発行 {X*p*0.9/1e8:.2f}億)')
# B 既存株買い 30%
tgt=round(TOT*0.30); B=tgt-nak; ota_sell=ota-tgt
print(f'\nB 既存株を買い30% 中野購入{B:,}株(うちビジョン{viz:,}) 太田家売却{ota_sell:,}')
for p in PX: print(f'   @{p}: {B*p/1e8:.2f}億')
# C ビジョンブロックのみ
print(f'\nC ビジョン株全部 {viz:,}株 → 中野 {(nak+viz)/TOT:.2%} vs 太田 {ota/TOT:.2%}')
for p in PX: print(f'   @{p}: {viz*p/1e8:.2f}億')
# D 太田家と同数を既存株で（1/3超）
print(f'\nD 既存株で太田家と同数 {X:,}株 → 両者 {ota/TOT:.2%}（1/3超）')
for p in PX: print(f'   @{p}: {X*p/1e8:.2f}億')
print(f'\n中野の交換後保有の時価 @672: {nak*672/1e8:.2f}億')
rows=[(k,'旧スマサポ',v) for k,v in OTA.items()]+[('その他（旧スマサポ）','旧スマサポ',SM-ota)]
ar=[(k,'旧あどばる',round(v*R)) for k,v in ADV.items()]
ar[0]=(ar[0][0],ar[0][1],ar[0][2]+NEW-sum(r[2] for r in ar))
rows+=ar; rows.sort(key=lambda r:-r[2])
with open('株主名簿_スマサポ株式交換2対1.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f); w.writerow(['株主','出身','交換後株数','交換後比率','中野第三者割当後比率'])
    for n,s,v in rows:
        v2=v+(X if n=='中野 邦人' else 0)
        w.writerow([n,s,v,f'{v/TOT:.2%}',f'{v2/T2:.2%}'])
    w.writerow(['中野 第三者割当','新株',X,'',''])
    w.writerow(['合計','',TOT,'100.00%',f'発行済{T2:,}'])
