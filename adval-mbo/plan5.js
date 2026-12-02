const D=require('./design.js')();
const {p,C,F,T,light,card,TH,THR,tbl,slide}=D;
const Y=[
 {k:'2025年5月期',t:'実績', s:1835074645,g:424945357,a:248217863,o:176727494},
 {k:'2026年5月期',t:'実績', s:2180206388,g:489661300,a:331551545,o:158109755},
 {k:'2027年5月期',t:'着地見込',s:2490065916,g:444375506,a:390582188,o:53793319},
 {k:'2028年5月期',t:'計画', s:2635953928,g:572336495,a:441167146,o:131169349},
 {k:'2029年5月期',t:'計画', s:2959666890,g:673408287,a:487237129,o:186171158}];
const ok=v=>Math.round(v/1e6)/100;              // 億円・小数2桁
const labels=Y.map(y=>y.k.replace('年5月期','/5期')+'\n'+y.t);
const act=i=>i<2;
const s=slide(); light(s);
T(s,'あどばる 業績推移と3か年計画',{x:0.6,y:0.32,w:9.5,h:0.55,fontSize:24,bold:true,color:C.INK});
T(s,'2025年5月期・2026年5月期は決算書（実績）、2027年5月期以降は3か年計画　｜　2026年12月2日',
  {x:0.6,y:0.86,w:12.1,h:0.3,fontSize:11,color:C.MUT});
const ser=(f)=>[
 {name:'実績',labels,values:Y.map((y,i)=>act(i)?ok(f(y)):0)},
 {name:'見込・計画',labels,values:Y.map((y,i)=>act(i)?0:ok(f(y)))}];
const base={barDir:'col',barGrouping:'stacked',chartColors:[C.INK,C.ACC2],showValue:true,
  dataLabelPosition:'inEnd',dataLabelFormatCode:'0.00;-0.00;;',dataLabelFontFace:F,dataLabelFontSize:11,
  dataLabelFontBold:true,dataLabelColor:C.WHITE,showLegend:true,legendPos:'t',legendFontFace:F,legendFontSize:10,
  catAxisLabelFontFace:F,catAxisLabelFontSize:10,catAxisLabelColor:C.INK2,valAxisLabelFontFace:F,
  valAxisLabelFontSize:9,valAxisLabelColor:C.MUT,valGridLine:{color:C.LINE,size:0.5},catGridLine:{style:'none'},
  barGapWidthPct:55,showTitle:true,titleFontFace:F,titleFontSize:13,titleColor:C.INK};
card(s,0.6,1.28,6.0,3.3);
s.addChart(p.ChartType.bar,ser(y=>y.s),Object.assign({},base,{x:0.7,y:1.34,w:5.8,h:3.18,title:'売上高（億円）',valAxisMinVal:0,valAxisMaxVal:35}));
card(s,6.75,1.28,6.0,3.3);
s.addChart(p.ChartType.bar,ser(y=>y.o),Object.assign({},base,{x:6.85,y:1.34,w:5.8,h:3.18,title:'営業利益（億円）',valAxisMinVal:0,valAxisMaxVal:2.5}));
const pct=(a,b)=>(a/b*100).toFixed(1)+'%';
const cell=(v,i,o)=>({text:v,options:Object.assign({align:'right',fill:act(i)?'EEF1F4':'F7EEF0'},o||{})});
const H=[{text:'（億円）',options:TH}].concat(Y.map((y,i)=>({text:y.k+'\n'+y.t,options:Object.assign({},THR,{fill:act(i)?C.INK:C.ACC,fontSize:10})})));
const row=(lab,f,o)=>[{text:lab,options:{bold:true}}].concat(Y.map((y,i)=>cell(f(y),i,o)));
tbl(s,[H,
 row('売上高',y=>ok(y.s).toFixed(2),{bold:true}),
 row('売上総利益',y=>ok(y.g).toFixed(2)),
 row('　粗利率',y=>pct(y.g,y.s),{color:C.MUT}),
 row('販管費',y=>ok(y.a).toFixed(2)),
 row('営業利益',y=>ok(y.o).toFixed(2),{bold:true,color:C.ACC}),
 row('　営業利益率',y=>pct(y.o,y.s),{color:C.MUT})],
 {x:0.6,y:4.7,w:12.15,colW:[1.95,2.04,2.04,2.04,2.04,2.04],rowH:0.26,fontSize:10});
T(s,'出所：実績は各期の決算書（損益計算書）。2027年5月期は6〜9月確定・10月速報・11月見込み・12月以降計画の合計、2028・2029年5月期は事業計画PL-012（rev.77）。',
  {x:0.6,y:7.1,w:12.15,h:0.25,fontSize:8.5,color:C.MUT});
s.addNotes('売上は5年で1.6倍。営業利益は2027年5月期に0.54億円まで落ち、2029年5月期に1.86億円で2025年5月期の水準に戻る計画。');
p.writeFile({fileName:'あどばる_5か年業績推移と計画_20261202.pptx'}).then(()=>console.log('ok'));
