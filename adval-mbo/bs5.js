const D=require('./design.js')();
const {p,C,F,T,light,card,TH,THR,tbl,slide}=D;
const J=require('./bs.json');
const ys=['2026','2027','2028','2029'];
const tag={'2026':'実績','2027':'着地見込','2028':'計画','2029':'計画'};
const labels=ys.map(y=>y+'/5期\n'+tag[y]);
const ok=v=>Math.round(v)/100;   // 百万円→億円
const B=ys.map(y=>J[y]);
const s=slide(); light(s);
T(s,'あどばる 貸借対照表の推移と3か年見通し',{x:0.6,y:0.32,w:11,h:0.55,fontSize:24,bold:true,color:C.INK});
T(s,'2026年5月期は決算書（実績）、2027年5月期以降は承認済み5か年PLから試算　｜　2026年12月2日',
  {x:0.6,y:0.86,w:12.1,h:0.3,fontSize:11,color:C.MUT});
// chart: interest-bearing debt
card(s,0.6,1.25,6.0,2.95);
s.addChart(p.ChartType.bar,[
  {name:'ビジョン',labels,values:B.map(b=>ok(b.vis))},
  {name:'銀行・公庫',labels,values:B.map(b=>ok(b.bank))}],
 {x:0.7,y:1.3,w:5.8,h:2.85,barDir:'col',barGrouping:'stacked',chartColors:[C.ACC,C.INK2],
  showValue:true,dataLabelPosition:'ctr',dataLabelFormatCode:'0.00;-0.00;;',dataLabelFontFace:F,
  dataLabelFontSize:11,dataLabelFontBold:true,dataLabelColor:C.WHITE,showLegend:true,legendPos:'t',
  legendFontFace:F,legendFontSize:10,catAxisLabelFontFace:F,catAxisLabelFontSize:10,catAxisLabelColor:C.INK2,
  valAxisLabelFontFace:F,valAxisLabelFontSize:9,valAxisLabelColor:C.MUT,valGridLine:{color:C.LINE,size:0.5},
  catGridLine:{style:'none'},barGapWidthPct:55,valAxisMinVal:0,valAxisMaxVal:15,
  showTitle:true,title:'有利子負債（億円）',titleFontFace:F,titleFontSize:13,titleColor:C.INK});
// bridge card
card(s,6.75,1.25,6.0,2.95);
T(s,'確認：ビジョン借入は2027年5月期末に+1億か',{x:7.0,y:1.35,w:5.6,h:0.32,fontSize:13,bold:true,color:C.INK});
T(s,[{text:'→ 試算では ',options:{color:C.INK2}},{text:'+2.27億（10.17億）',options:{bold:true,color:C.ACC}}],
  {x:7.0,y:1.66,w:5.6,h:0.3,fontSize:12});
const v=J['2027'],v0=J['2026'];
const ocfNet=(v._ocf-50.661)/100;
const br=[['期首残高（2026年5月期 決算書）','7.90'],
 ['約定返済（短期1.08＋1年内長期2.81）','△3.88'],
 ['出店資金の借入（2027年5月末）','+3.50'],
 ['返済原資の不足分を再借入','+'+(3.88-ocfNet).toFixed(2)],
 ['期末残高（見込）',ok(v.vis).toFixed(2)]];
tbl(s,br.map((r,i)=>[{text:r[0],options:{bold:i==4}},{text:r[1],options:{align:'right',bold:i==4,color:i==4?C.ACC:C.INK2}}]),
 {x:7.0,y:2.0,w:5.5,colW:[4.1,1.4],rowH:0.27,fontSize:10.5,fill:{color:C.WHITE}});
T(s,'営業CF 1.74億から銀行返済0.51億を払うと、ビジョン返済に回せるのは1.23億。約定返済3.88億との差2.65億は借り直しになる。+1億に収めるには、出店費のうち約1.3億をリース・未払金にするか、別の調達が必要。',
  {x:7.0,y:3.47,w:5.5,h:0.68,fontSize:9.5,color:C.INK2,valign:'top'});
// table
const act=i=>i==0;
const cell=(t,i,o)=>({text:t,options:Object.assign({align:'right',fill:act(i)?'EEF1F4':'F7EEF0'},o||{})});
const H=[{text:'（億円）',options:TH}].concat(ys.map((y,i)=>({text:y+'年5月期\n'+tag[y],options:Object.assign({},THR,{fill:act(i)?C.INK:C.ACC,fontSize:10})})));
const row=(lab,f,o)=>[{text:lab,options:{bold:true}}].concat(B.map((b,i)=>cell(f(b),i,o)));
const fa=b=>b.ppe+b.intg+b.gw;
tbl(s,[H,
 row('総資産',b=>ok(b._ta||1316.028).toFixed(2),{bold:true}),
 row('　うち固定資産（有形・無形・のれん）',b=>ok(fa(b)).toFixed(2)),
 row('ビジョン借入',b=>ok(b.vis).toFixed(2),{color:C.ACC}),
 row('銀行・公庫借入',b=>ok(b.bank).toFixed(2)),
 row('有利子負債 計',b=>ok(b.vis+b.bank).toFixed(2),{bold:true}),
 row('純資産（マイナス＝債務超過）',b=>ok(b.eq).toFixed(2),{bold:true,color:C.ACC}),
 row('　当期純利益',b=>b._ni?ok(b._ni).toFixed(2):'0.62',{color:C.MUT})],
 {x:0.6,y:4.36,w:12.15,colW:[3.75,2.1,2.1,2.1,2.1],rowH:0.26,fontSize:10});
T(s,'前提：現預金は0.40億を維持し、資金の過不足はビジョン借入で調整。出店3.5億は有形固定資産に計上し10年で償却（2028年5月期から年0.35億）。既存の償却費1.05億/年、のれん償却は残高まで。銀行・公庫は約定どおり返済（十六・大垣共立は2027年5月期で完済）。支払利息は平均有利子負債×1.8%。繰越欠損金6.36億により法人税は均等割のみ。売掛金・未払金・前受金・預り金は売上に比例。',
  {x:0.6,y:6.95,w:12.15,h:0.45,fontSize:8.5,color:C.MUT,valign:'top'});
s.addNotes('2027年5月期は出店3.5億で有利子負債が13.35億まで増えるが、翌2年は出店なしで返済のみのため2029年5月期に7.31億まで減る。債務超過は△4.09億→△0.96億に縮小し、2030年5月期に解消する見込み。ビジョン借入の期末残高は約定返済だけで見ると7.52億だが、営業CFでは約定返済を賄えないため実際は10.17億程度になる。');
p.writeFile({fileName:'あどばる_BS推移と3か年見通し_20261202.pptx'}).then(()=>console.log('ok'));
