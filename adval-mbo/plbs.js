const D=require('./design.js')();
const {p,C,F,T,light,card,TH,THR,tbl,slide}=D;
const J=require('./bs.json');
// 百万円
const Y=[
 {k:'2025',t:'実績',   s:1835.075,o:176.727,ni:131.985,ta:1003.192,vis:480.853,bank:464.918,eq:-471.124},
 {k:'2026',t:'実績',   s:2180.206,o:158.110,ni:61.691},
 {k:'2027',t:'着地見込',s:2490.066,o:53.793},
 {k:'2028',t:'計画',   s:2635.954,o:131.169},
 {k:'2029',t:'計画',   s:2959.667,o:186.171}];
Y.forEach(y=>{const b=J[y.k]; if(!b) return;
  y.ta=b._ta||1316.028; y.vis=b.vis; y.bank=b.bank; y.eq=b.eq; if(y.ni===undefined) y.ni=b._ni;});
const ok=v=>Math.round(v)/100;
const act=i=>i<2;
const labels=Y.map(y=>y.k+'/5期\n'+y.t);
const s=slide(); light(s);
T(s,'あどばる 5か年の業績と財務（PL・BS）',{x:0.6,y:0.32,w:11,h:0.55,fontSize:24,bold:true,color:C.INK});
T(s,'2025・2026年5月期は決算書（実績）、2027年5月期以降は3か年計画とそこから試算したBS　｜　2026年12月2日',
  {x:0.6,y:0.86,w:12.1,h:0.3,fontSize:11,color:C.MUT});
const base={barDir:'col',showValue:true,dataLabelFormatCode:'0.00;-0.00;;',dataLabelFontFace:F,dataLabelFontSize:9.5,
  dataLabelFontBold:true,dataLabelColor:C.WHITE,showLegend:true,legendPos:'t',legendFontFace:F,legendFontSize:9,
  catAxisLabelFontFace:F,catAxisLabelFontSize:8.5,catAxisLabelColor:C.INK2,valAxisLabelFontFace:F,
  valAxisLabelFontSize:8,valAxisLabelColor:C.MUT,valGridLine:{color:C.LINE,size:0.5},catGridLine:{style:'none'},
  barGapWidthPct:50,showTitle:true,titleFontFace:F,titleFontSize:12,titleColor:C.INK,valAxisMinVal:0};
const ser=f=>[{name:'実績',labels,values:Y.map((y,i)=>act(i)?ok(f(y)):0)},
              {name:'見込・計画',labels,values:Y.map((y,i)=>act(i)?0:ok(f(y)))}];
const W=3.95,G=0.15,cy=1.22,ch=2.62;
[[0,'売上高（億円）',ser(y=>y.s),{valAxisMaxVal:35}],
 [1,'営業利益（億円）',ser(y=>y.o),{valAxisMaxVal:2.5}],
 [2,'有利子負債（億円）',[{name:'ビジョン',labels,values:Y.map(y=>ok(y.vis))},{name:'銀行・公庫',labels,values:Y.map(y=>ok(y.bank))}],
   {valAxisMaxVal:15,chartColors:[C.ACC,C.INK2]}]].forEach(([i,title,data,o])=>{
  const x=0.6+i*(W+G);
  card(s,x,cy,W,ch);
  s.addChart(p.ChartType.bar,data,Object.assign({},base,{barGrouping:'stacked',chartColors:[C.INK,C.ACC2],
    dataLabelPosition:i==2?'ctr':'inEnd',x:x+0.05,y:cy+0.05,w:W-0.1,h:ch-0.1,title},o));
});
const cell=(t,i,o)=>({text:t,options:Object.assign({align:'right',fill:act(i)?'EEF1F4':'F7EEF0'},o||{})});
const H=[{text:'（億円）',options:Object.assign({},TH,{colspan:2})}].concat(Y.map((y,i)=>({text:y.k+'年5月期\n'+y.t,
  options:Object.assign({},THR,{fill:act(i)?C.INK:C.ACC,fontSize:10})})));
const sec=(t,n)=>({text:t,options:{rowspan:n,bold:true,align:'center',color:C.WHITE,fill:C.INK2,fontSize:11}});
const row=(lab,f,o,first)=>(first?[first]:[]).concat([{text:lab,options:{bold:true}}]).concat(Y.map((y,i)=>cell(f(y),i,o)));
const f2=v=>ok(v).toFixed(2);
tbl(s,[H,
 row('売上高',y=>f2(y.s),{bold:true},sec('PL',4)),
 row('営業利益',y=>f2(y.o),{bold:true,color:C.ACC}),
 row('　営業利益率',y=>(y.o/y.s*100).toFixed(1)+'%',{color:C.MUT}),
 row('当期純利益',y=>f2(y.ni)),
 row('総資産',y=>f2(y.ta),{bold:true},sec('BS',4)),
 row('ビジョン借入',y=>f2(y.vis),{color:C.ACC}),
 row('有利子負債 計',y=>f2(y.vis+y.bank),{bold:true}),
 row('純資産（マイナス＝債務超過）',y=>f2(y.eq),{bold:true,color:C.ACC})],
 {x:0.6,y:4.0,w:12.15,colW:[0.55,2.85,1.75,1.75,1.75,1.75,1.75],rowH:0.25,fontSize:10});
T(s,'出所：実績は各期の決算書。PLの2027年5月期は6〜11月の実績・見込みと12月以降の計画の合計、2028・2029年5月期は事業計画PL-012（rev.77）。BSの見込みは、現預金0.40億を維持して過不足をビジョン借入で調整、出店3.5億（2027年5月末）を10年償却、銀行・公庫は約定返済、金利1.8%、繰越欠損金6.36億により法人税は均等割のみ、として試算。',
  {x:0.6,y:6.88,w:12.15,h:0.5,fontSize:8.5,color:C.MUT,valign:'top'});
s.addNotes('売上は5年で1.6倍。営業利益は2027年5月期に0.54億まで落ち、2029年5月期に1.86億へ戻る計画。有利子負債は出店で2027年5月期に13.35億まで増え、その後2年の返済で7.31億に下がる。債務超過は△4.71億から△0.96億へ縮小。');
p.writeFile({fileName:'あどばる_PL_BS_5か年推移と計画_20261202.pptx'}).then(()=>console.log('ok'));
