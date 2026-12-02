import json
M=1e6
# FY2026/5 actual (百万円)
S26=2180.206
bs={'cash':40.415,'ar':171.870,'re':113.446,'oca':64.956+8.018+17.810+1.554+0.350+17.415,
    'ppe':561.446,'intg':98.318-31.619,'gw':31.619,'dep':219.967,'oth':1.385+24.552-25.474,
    'bank':369.005,'vis':790.047,'ap':179.043,'adv':86.812,'dpst':34.594,'ocl':1.801+0.048,
    'ncl':161.459+52.119+35.924+14.612,'eq':-409.433}
PL={2027:(2490.066,53.793),2028:(2635.954,131.169),2029:(2959.667,186.171)}
bankrep={2027:50.661,2028:42.627,2029:42.627}
gwam={2027:15.557,2028:15.557,2029:0.505}
capex={2027:350.0,2028:0,2029:0}
dep_base=105.346; new_dep=35.0   # 出店設備10年償却
rate=0.018; tax=1.9; minc=40.0
out={2026:dict(bs)}
prev=dict(bs); sp=S26
for y in (2027,2028,2029):
    s,op=PL[y]; b=dict(prev); k=s/sp
    da=dep_base+(new_dep if y>=2028 else 0)
    for w in ('ar','ap','adv','dpst'): b[w]=prev[w]*k
    b['bank']=prev['bank']-bankrep[y]
    # iterate interest
    vis=prev['vis']
    for _ in range(20):
        avg=(prev['bank']+b['bank'])/2+(prev['vis']+vis-(capex[y] if y==2027 else 0))/2
        intr=avg*rate
        ni=op+1.7-intr-tax
        wc=(b['ar']-prev['ar'])-(b['ap']-prev['ap'])-(b['adv']-prev['adv'])-(b['dpst']-prev['dpst'])
        ocf=ni+da+gwam[y]-wc
        need=capex[y]+bankrep[y]-ocf+(minc-prev['cash'])
        vis=prev['vis']+need
    b['vis']=vis; b['cash']=minc
    b['ppe']=prev['ppe']+capex[y]-da*0.89; b['intg']=prev['intg']-da*0.11
    b['gw']=prev['gw']-gwam[y]; b['eq']=prev['eq']+ni
    b['_ni']=ni;b['_int']=intr;b['_ocf']=ocf;b['_da']=da
    ta=sum(b[x] for x in ('cash','ar','re','oca','ppe','intg','gw','dep','oth'))
    tl=sum(b[x] for x in ('bank','vis','ap','adv','dpst','ocl','ncl'))
    b['_ta']=ta;b['_tl']=tl;b['_chk']=ta-tl-b['eq']
    out[y]=b; prev=b; sp=s
for y,b in out.items():
    ta=sum(b[x] for x in ('cash','ar','re','oca','ppe','intg','gw','dep','oth'))
    tl=sum(b[x] for x in ('bank','vis','ap','adv','dpst','ocl','ncl'))
    print(y,'TA%.0f TL%.0f EQ%.0f chk%.1f | cash%.0f bank%.0f vis%.0f debt%.0f | NI%s OCF%s int%s'%(ta,tl,b['eq'],ta-tl-b['eq'],b['cash'],b['bank'],b['vis'],b['bank']+b['vis'],
      ('%.1f'%b['_ni']) if '_ni' in b else '-',('%.1f'%b['_ocf']) if '_ocf' in b else '-',('%.1f'%b['_int']) if '_int' in b else '-'))
json.dump({str(k):v for k,v in out.items()},open('/tmp/claude-0/-home-user-wine-auction/d4718115-3178-526d-aceb-96c25df987b7/scratchpad/bs.json','w'))
