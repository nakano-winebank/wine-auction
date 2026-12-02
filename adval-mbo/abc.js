const D=require('./design.js')();
const {p,C,F,T,light,card,badge,dot,slide}=D;
const s=slide(); light(s);
T(s,'スマサポ株式交換後、中野が太田家と並ぶための3つのスキーム',{x:0.6,y:0.32,w:12.2,h:0.55,fontSize:24,bold:true,color:C.INK});
T(s,'合併比率2：1（スマサポ2：あどばる1）、ビジョンは交換後に市場で売却する前提　｜　2026年12月2日',
  {x:0.6,y:0.86,w:12.1,h:0.3,fontSize:11,color:C.MUT});
// premise strip
card(s,0.6,1.25,12.15,0.62,C.WHITE);
T(s,'交換後の持分（何もしない場合）',{x:0.8,y:1.25,w:3.2,h:0.62,fontSize:11,bold:true,color:C.INK,valign:'middle'});
[['太田家','36.29%',C.BLUE],['ビジョン（売却）','15.61%',C.MUT],['中野','12.23%',C.ACC]].forEach((r,i)=>{
  const x=4.0+i*2.35;
  T(s,[{text:r[0]+'  ',options:{fontSize:10.5,color:C.INK2}},{text:r[1],options:{fontSize:16,bold:true,color:r[2]}}],
    {x,y:1.25,w:2.3,h:0.62,valign:'middle'});
});
T(s,'交換後発行済 360.8万株／株価672円（11月下旬）',{x:10.45,y:1.25,w:2.2,h:0.62,fontSize:8.5,color:C.MUT,valign:'middle'});
const K=[
 {id:'A',name:'中野に新株を発行',rec:true,ota:29.25,nak:29.25,amt:'5.83',sub:'時価から10%割引なら5.25億／株価831円なら7.22億',
  how:'スマサポが中野に新株86.8万株を発行（第三者割当）',
  pro:['太田家が売らずに同じ持分に揃う','払込金5.8億でビジョン借入を返済できる','中野は3分の1未満でTOB不要'],
  con:['必要資金が3案で最大','株数増24.06%で、総会決議が要る25%に近い','スマサポ取締役会（太田家）の同意が前提']},
 {id:'B',name:'既存株を買い30%ずつ',ota:30.00,nak:30.00,amt:'4.31',sub:'株価831円なら5.33億',
  how:'ビジョン株56.3万株＋市場7.8万株を中野が取得',
  pro:['A案より必要資金が1.5億少ない','株数が増えず、既存株主が薄まらない','ビジョン株の受け皿になり株価を支える'],
  con:['太田家に22.7万株（約6%）の売却が必要','会社にお金が入らず、ビジョン借入は残る','市場で7.8万株を集めると株価が上がる']},
 {id:'C',name:'ビジョン株だけ買う',ota:36.29,nak:27.84,amt:'3.78',sub:'株価831円なら4.68億',
  how:'ビジョンの56.3万株を中野が市場外でまとめて取得',
  pro:['必要資金が3案で最小','相手1社・取得後3分の1未満でTOB不要','ビジョン売却による株価下落を避けられる'],
  con:['太田家と8.45ポイント差で対等にならない','太田家は単独で特別決議を否決できる','会社にお金が入らず、ビジョン借入は残る']}];
const W=3.95,G=0.15,Y0=2.02,H=4.48;
K.forEach((k,i)=>{
  const x=0.6+i*(W+G);
  card(s,x,Y0,W,H,k.rec?C.TINT_A:C.WHITE,k.rec?C.ACC:null);
  badge(s,x+0.2,Y0+0.18,0.44,k.id,k.rec?C.ACC:C.INK2,0.44);
  T(s,k.name,{x:x+0.75,y:Y0+0.18,w:W-1.0,h:0.44,fontSize:15,bold:true,color:C.INK,valign:'middle'});
  if(k.rec) badge(s,x+W-0.95,Y0+0.23,0.75,'推奨',C.ACC,0.32);
  T(s,k.how,{x:x+0.2,y:Y0+0.66,w:W-0.4,h:0.28,fontSize:9.5,color:C.INK2});
  // bars
  [['太田家',k.ota,C.BLUE],['中野',k.nak,C.ACC]].forEach((b,j)=>{
    const yy=Y0+0.98+j*0.28;
    T(s,b[0],{x:x+0.2,y:yy,w:0.6,h:0.24,fontSize:9.5,color:C.INK2,valign:'middle'});
    s.addShape(p.ShapeType.rect,{x:x+0.85,y:yy+0.03,w:2.2,h:0.18,fill:{color:'E6EAEE'},line:{color:'E6EAEE',width:0}});
    s.addShape(p.ShapeType.rect,{x:x+0.85,y:yy+0.03,w:2.2*b[1]/40,h:0.18,fill:{color:b[2]},line:{color:b[2],width:0}});
    T(s,b[1].toFixed(2)+'%',{x:x+3.08,y:yy,w:0.75,h:0.24,fontSize:10,bold:true,color:b[2],valign:'middle'});
  });
  T(s,'中野の必要資金（株価672円）',{x:x+0.2,y:Y0+1.6,w:W-0.4,h:0.24,fontSize:9.5,color:C.MUT});
  T(s,[{text:k.amt,options:{fontSize:28,bold:true,color:k.rec?C.ACC:C.INK}},{text:' 億円',options:{fontSize:13,bold:true,color:k.rec?C.ACC:C.INK}}],
    {x:x+0.2,y:Y0+1.8,w:W-0.4,h:0.5});
  T(s,k.sub,{x:x+0.2,y:Y0+2.28,w:W-0.4,h:0.22,fontSize:8.5,color:C.MUT});
  const list=(title,arr,col,yy,hh)=>{
    dot(s,x+0.2,yy+0.06,col,0.13);
    T(s,title,{x:x+0.4,y:yy,w:2,h:0.24,fontSize:10.5,bold:true,color:col});
    T(s,arr.map((t,n)=>({text:t,options:{bullet:{indent:11},breakLine:n<arr.length-1}})),
      {x:x+0.2,y:yy+0.26,w:W-0.35,h:hh,fontSize:9,color:C.INK2,valign:'top',paraSpaceAfter:2});
  };
  list('メリット',k.pro,C.POS,Y0+2.58,0.78);
  list('デメリット',k.con,C.NEG,Y0+3.5,0.82);
});
T(s,[{text:'推奨はA案。',options:{bold:true,color:C.ACC}},{text:'太田家に売却を求めずに対等（29.25%ずつ）になり、払込金でビジョン借入も減らせる。B・C案は資金が少なくて済むが、会社にお金が残らない。',options:{color:C.INK}}],
  {x:0.6,y:6.6,w:12.15,h:0.32,fontSize:11});
T(s,'前提：スマサポ発行済240.52万株、太田家130.93万株（CABO DA ROCA・太田卓利氏・太田玲氏、2026年3月末）。あどばる株主に120.26万株を交付（あどばる1株→5.9648株）。株価672円であどばるの評価は約8.1億。スマサポのストックオプション残高は未確認で、残っていれば全比率が下がる。',
  {x:0.6,y:6.95,w:12.15,h:0.42,fontSize:8.5,color:C.MUT,valign:'top'});
s.addNotes('A案：新株で双方29.25%、5.83億。B案：既存株で30%ずつ、4.31億だが太田家の売却が前提。C案：ビジョン株だけ、3.78億だが27.84%対36.29%で対等にならない。');
p.writeFile({fileName:'あどばる_スマサポ株式交換_中野持分スキーム比較_20261202.pptx'}).then(()=>console.log('ok'));
