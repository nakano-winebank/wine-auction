import json,sys,re,openpyxl,warnings,collections,statistics as st
warnings.filterwarnings('ignore')
rows=json.load(open(sys.argv[1])); K=0.951612903225807*0.755
nk=lambda t: re.sub(r'[^a-z0-9]','',str(t).lower())
def strip_v(n): return nk(re.sub(r'^\s*[\*＊　 ]*(\d{4}|NV)\s*','',str(n)))
rk={}; rkw=collections.defaultdict(list)
def add(name,p):
    if name and isinstance(p,(int,float)) and p>0:
        rk.setdefault(nk(name),p); rkw[strip_v(name)].append(p)
wb=openpyxl.load_workbook(sys.argv[2],data_only=True,read_only=True)
for r in wb.worksheets[0].iter_rows(min_row=13,values_only=True): add(r[32],r[54])
wb=openpyxl.load_workbook(sys.argv[3],data_only=True,read_only=True)
for n in ['P2 2025-10 (20261027Rev.)','P2 202509追加分','P2 2025-09']:
    for r in wb[n].iter_rows(min_row=12,values_only=True): add(r[32],r[54])
def region(n):
    s=n.lower()
    if 'champagne' in s: return 'シャンパーニュ'
    if re.search(r'\bch\. |chateau|pauillac|margaux|pomerol|emilion|pessac|julien|estephe|sauternes|bordeaux',s): return 'ボルドー'
    if re.search(r'grand cru|1er cru|chambertin|vosne|musigny|nuits|meursault|montrachet|corton|romanee|beaune|volnay|pommard|chablis|bourgogne|morey|chambolle|vougeot|echezeaux|dujac|rousseau|drc|leroy|roumier',s): return 'ブルゴーニュ'
    if re.search(r'napa|california|sonoma|harlan|opus|screaming|kapcsandy',s): return 'アメリカ'
    if re.search(r'barolo|toscana|piemonte|sassicaia|ornellaia|brunello|italia|barbaresco',s): return 'イタリア'
    return 'その他'
out=[]; T=collections.defaultdict(lambda:[0,0,0,0,0,0])
for x in rows:
    try: p2=float(x['sell']); q=float(x['q'])
    except: continue
    if q<=0: continue
    try: cost=float(x['cost']); ins=float(x['ins'])
    except: cost=ins=0
    if nk(x['name']) in rk: rp=rk[nk(x['name'])]; src='同一VT'
    elif strip_v(x['name']) in rkw: rp=st.median(rkw[strip_v(x['name'])]); src='他VT'
    elif ins>0 and cost>0 and not (2.1<=ins/cost<=2.4): rp=ins/0.88; src='保険'
    else: rp=None; src='価格なし'
    ev=round((rp/1.1*0.903225806451613+rp/1.1)/2*0.755) if rp else None
    g=region(x['name']); a=T[g]
    if ev is None: a[4]+=q; a[5]+=p2*q
    else: a[0]+=q; a[1]+=ev*q; a[2]+=p2*q; a[3]+=(ev-p2)*q
    out.append(dict(code=x['code'],name=x['name'],q=q,p2=p2,rk=rp,src=src,ev=ev,reg=g))
print('地域 | 価格あり本数 ①卸値 ②P2原価 ①-② 差益率 | 価格なし本数 そのP2原価')
S=[0]*6
for g,a in sorted(T.items(),key=lambda t:-t[1][1]):
    print(g,int(a[0]),round(a[1]/1e4),round(a[2]/1e4),round(a[3]/1e4),f"{a[3]/a[1]:.1%}" if a[1] else '-','|',int(a[4]),round(a[5]/1e4))
    S=[s+v for s,v in zip(S,a)]
print('合計',int(S[0]),round(S[1]/1e4),round(S[2]/1e4),round(S[3]/1e4),f"{S[3]/S[1]:.1%}",'|',int(S[4]),round(S[5]/1e4))
by=collections.defaultdict(lambda:[0,0,0])
for o in out:
    b=by[o['src']]; b[0]+=o['q']
    if o['ev']: b[1]+=o['ev']*o['q']; b[2]+=(o['ev']-o['p2'])*o['q']
print({k:(int(v[0]),round(v[1]/1e4),round(v[2]/1e4)) for k,v in by.items()})
neg=[o for o in out if o['ev'] and o['ev']<o['p2']]; print('赤字行',len(neg),round(sum((o['ev']-o['p2'])*o['q'] for o in neg)/1e4))
json.dump(out,open(sys.argv[4],'w'),ensure_ascii=False)
