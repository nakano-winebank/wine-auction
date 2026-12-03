const D=require('./design.js')();
const {p,C,F,T,light,head,card,badge,dot,TH,tbl,cover,slide}=D;
const TK=C.WARN, SM=C.BLUE, AD=C.ACC;
const L=(arr,o)=>arr.map((t,n)=>({text:t,options:Object.assign({bullet:{indent:11},breakLine:n<arr.length-1},o||{})}));
// ===== 1 cover
let s=slide();
cover(s,'ご提案','空室を収益に変える三者協業','宅都グループ × スマサポ × あどばる','2026年12月3日',
 [['ご提案先','宅都グループ 太田様／株式会社スマサポ 様'],['作成','株式会社あどばる 代表取締役 中野 邦人'],
  ['趣旨','三社それぞれの売上が上がる協業の形と、小さく始める試験運用のご提案']],
 '本資料は協議用の検討資料です。数値の一部は仮置きです。');
// ===== 2 triangle
s=slide(); light(s);
head(s,'三者の関係','宅都・スマサポ・あどばるが、互いに売上を生む三角形');
const ln=(x1,y1,x2,y2)=>s.addShape(p.ShapeType.line,{x:Math.min(x1,x2),y:Math.min(y1,y2),w:Math.abs(x2-x1),h:Math.abs(y2-y1),
  flipH:(x2<x1)!==(y2<y1),line:{color:C.MUT,width:2.25,beginArrowType:'triangle',endArrowType:'triangle'}});
ln(3.2,2.72,2.2,5.08); ln(4.7,2.72,5.7,5.08); ln(2.92,5.58,4.98,5.58);
const node=(cx,cy,name,sub,col)=>{
  s.addShape(p.ShapeType.roundRect,{x:cx-1.15,y:cy-0.5,w:2.3,h:1.0,rectRadius:0.5,fill:{color:col},line:{color:col,width:0}});
  T(s,[{text:name,options:{fontSize:16,bold:true,breakLine:true}},{text:sub,options:{fontSize:8.5}}],
    {x:cx-1.15,y:cy-0.5,w:2.3,h:1.0,color:C.WHITE,align:'center',valign:'middle'});
};
node(3.95,2.2,'宅都グループ','住宅管理1.5万戸・オフィス管理拡大中',TK);
node(1.75,5.58,'スマサポ','管理会社向け入居者アプリ',SM);
node(6.15,5.58,'あどばる','貸会議室・スペース運営',AD);
T(s,'空室・共用部を\n収益に変える',{x:2.95,y:3.9,w:2.0,h:0.62,fontSize:12.5,bold:true,color:C.INK,align:'center',valign:'middle'});
const pill=(x,y,w,r)=>{
  s.addShape(p.ShapeType.roundRect,{x,y,w,h:1.0,rectRadius:0.08,fill:{color:C.WHITE},line:{color:C.LINE,width:1}});
  T(s,[{text:r[0],options:{bold:true,color:C.INK,breakLine:true}},{text:r[1],options:{breakLine:true}},
       {text:r[2],options:{bold:true,color:C.INK,breakLine:true}},{text:r[3]}],
    {x:x+0.1,y:y+0.04,w:w-0.2,h:0.92,fontSize:8.5,color:C.INK2,valign:'middle'});
};
pill(0.55,3.05,2.1,['宅都 → スマサポ','1.5万戸で新機能を先行導入','スマサポ → 宅都','入居者の満足・退去の抑制']);
pill(5.27,3.05,2.15,['宅都 → あどばる','空室・退去予定の区画','あどばる → 宅都','歩合賃料・拠点の管理委託']);
pill(2.95,5.08,2.0,['あどばる → スマサポ','予約と運営代行の中身','スマサポ → あどばる','管理会社・入居者への販路']);
const RC=[['宅都グループの売上',TK,C.TINT_W,['空室を収益化できる管理会社として、新規の管理受託が増える','歩合賃料にかかる管理報酬','あどばる拠点の管理・仲介手数料']],
 ['スマサポの売上',SM,C.TINT_B,['共用施設の予約と運営代行を新商品に（月額利用料＋予約手数料）','宅都で実証し、取引先の管理会社へ横展開']],
 ['あどばるの売上',AD,C.TINT_A,['家具の持ち込みだけで拠点が増え、出店投資が小さい','時間貸しの売上と運営受託料']]];
RC.forEach((r,i)=>{const y=1.62+i*1.62;
  card(s,7.75,y,5.0,1.48,r[2],r[2]);
  dot(s,7.95,y+0.2,r[1],0.16);
  T(s,r[0],{x:8.2,y:y+0.12,w:4.4,h:0.3,fontSize:12.5,bold:true,color:r[1]});
  T(s,L(r[3]),{x:7.95,y:y+0.48,w:4.65,h:0.95,fontSize:10.5,color:C.INK2,valign:'top',paraSpaceAfter:2});
});
T(s,'一方向の物件紹介ではなく、三社それぞれに売上が立つ形にします。',{x:0.6,y:6.7,w:12.15,h:0.35,fontSize:12,bold:true,color:C.INK});
s.addNotes('前回は「管理会社が物件を出し、あどばるが出店する」一方向だった。今回は宅都・スマサポにも売上が立つ形にした。');
// ===== 3 skima
s=slide(); light(s);
head(s,'スキマレンタル','空室期間を、家具を持ち込むだけで収益に変える');
const seg=[['入居中',2.55,'E3E7EB',C.INK2],['退去予告〜退去',2.35,'D3D9DF',C.INK2],['空室期間（次の入居者が決まるまで）',4.9,AD,C.WHITE],['次の入居',2.35,'E3E7EB',C.INK2]];
let x=0.6; const segX={};
seg.forEach((g,i)=>{s.addShape(p.ShapeType.rect,{x,y:1.65,w:g[1],h:0.5,fill:{color:g[2]},line:{color:C.WHITE,width:2}});
  T(s,g[0],{x,y:1.65,w:g[1],h:0.5,fontSize:11,bold:true,color:g[3],align:'center',valign:'middle'}); segX[i]=x; x+=g[1];});
T(s,[{text:'これまで：',options:{bold:true}},{text:'賃料はゼロ、管理コストだけが出ていく'}],{x:segX[2],y:2.22,w:4.9,h:0.28,fontSize:10.5,color:C.MUT,align:'center'});
T(s,[{text:'スキマレンタル：',options:{bold:true}},{text:'あどばるが時間貸しし、売上の約5割をオーナーへ'}],{x:segX[2],y:2.5,w:4.9,h:0.3,fontSize:11,color:AD,align:'center'});
const SC=[['オーナー',C.INK,['家具・備品・集客・予約・受付はあどばるが負担し、費用も手間もかからない','一時使用の契約なので、次の入居が決まれば明け渡す','空室期間にも売上の約5割が入る']],
 ['宅都グループ（管理会社）',TK,['空室対策としてオーナーに提案でき、管理受託の営業材料になる','空室期間の収入をオーナーへの報告に載せられる','管理物件の空室情報が、そのまま出店候補になる']],
 ['あどばる',AD,['内装工事なし、家具の使い回しで出店投資が小さい','管理会社経由で物件が入り、1件ずつの開拓が不要','稼働の高い区画は、長期契約や直営への切り替えも提案']]];
SC.forEach((c,i)=>{const cx=0.6+i*4.1;
  card(s,cx,3.05,3.95,2.15);
  dot(s,cx+0.2,3.25,c[1],0.16);
  T(s,c[0],{x:cx+0.45,y:3.17,w:3.3,h:0.3,fontSize:12.5,bold:true,color:c[1]});
  T(s,L(c[2]),{x:cx+0.2,y:3.58,w:3.6,h:1.55,fontSize:11,color:C.INK2,valign:'top',paraSpaceAfter:3});
});
card(s,0.6,5.42,12.15,1.25,C.TINT_A,C.TINT_AL);
T(s,'これまでの実績と、宅都グループと組む意味',{x:0.85,y:5.52,w:11.6,h:0.3,fontSize:12.5,bold:true,color:AD});
T(s,'あどばるは2023年12月時点で提携・運営330件の実績があります。一方、単独では物件を1件ずつ開拓する必要があり、オーナーが固定収入を好む時期には伸び悩みました。管理会社の空室情報と直結すれば物件開拓の課題は解消し、空室期間は比べる相手が「収入ゼロ」なので、歩合でもオーナーに提案が通りやすくなります。',
  {x:0.85,y:5.84,w:11.7,h:0.78,fontSize:10.5,color:C.INK2,valign:'top'});
s.addNotes('スキマレンタルは、立ち退き予定や次のテナントが決まるまでの空きスペースを時間貸しする事業。オーナーへの歩合賃料は売上の5割前後。');
// ===== 4 menu
s=slide(); light(s);
head(s,'協業メニュー','5つの施策と、三社それぞれに入る売上');
const hc=(t,col)=>({text:t,options:Object.assign({},TH,{fill:col,fontSize:10.5})});
const M=[['① スキマレンタル','オフィスの空室期間','管理オフィスの空室・退去予定区画を、次の入居まで時間貸しする','空室対策で管理受託が増える。歩合賃料にかかる管理報酬','—','時間貸しの売上'],
 ['② 共用会議室・ラウンジ','オフィスビル','管理ビルの空きスペースに入居企業向けの会議室をつくり、あどばるが運営する','ビルの付加価値が上がり、リーシングと管理受託に効く','—','運営受託料と一般向けの時間貸し'],
 ['③ 共用施設の予約と運営代行','賃貸住宅','共用ラウンジやパーティールームをスマサポのアプリで予約でき、あどばるが運営を代行する','入居者の満足が上がり、退去を抑える','新商品の月額利用料と予約手数料。取引先の管理会社へ横展開','運営代行料'],
 ['④ 入居者・入居企業への特典','住宅・オフィス','会議室・パーティースペース・ケータリング・ワイン（WineBank）を特典として案内する','入居者サービスの充実','アプリ内の提携サービスが増える','送客による売上'],
 ['⑤ あどばる拠点の管理・仲介','あどばる → 宅都','あどばるの賃借拠点や不動産事業の物件の管理・仲介を宅都に任せる','管理・仲介手数料','—','物件探しの手間とコストが減る']];
tbl(s,[[hc('施策',C.INK),hc('内容',C.INK),hc('宅都グループ',TK),hc('スマサポ',SM),hc('あどばる',AD)]].concat(M.map((r,i)=>{
  const f=i%2?'F7F9FB':C.WHITE;
  return [{text:[{text:r[0],options:{bold:true,color:C.INK,breakLine:true}},{text:r[1],options:{fontSize:8.5,color:C.MUT}}],options:{fill:f}},
   {text:r[2],options:{fill:f}},{text:r[3],options:{fill:f,color:r[3]=='—'?C.MUT:C.INK2}},
   {text:r[4],options:{fill:f,color:r[4]=='—'?C.MUT:C.INK2,align:r[4]=='—'?'center':'left'}},{text:r[5],options:{fill:f}}];})),
 {x:0.6,y:1.62,w:12.15,colW:[2.3,3.85,2.1,2.05,1.85],rowH:[0.38,0.74,0.74,0.74,0.74,0.74],fontSize:9.5});
card(s,0.6,6.0,12.15,0.55,C.TINT_A,C.TINT_AL);
T(s,[{text:'最も効くのは①と③。',options:{bold:true,color:AD}},{text:'①は宅都グループ、③はスマサポの売上に直結し、どちらも小さく始められます。',options:{color:C.INK}}],
  {x:0.85,y:6.0,w:11.7,h:0.55,fontSize:12,valign:'middle'});
s.addNotes('①はオフィス管理の拡大、③はスマサポの新商品。太田さんの「スマサポか宅都に売上を」に正面から答える2本。');
// ===== 5 pilot
s=slide(); light(s);
head(s,'進め方','小さく始めて、数字で判断する');
const ST=[['STEP 1','開始〜3か月',['宅都の管理オフィスで、空室5区画にスキマレンタルを開始','1棟で共用会議室を試行'],AD],
 ['STEP 2','4〜9か月',['宅都の賃貸住宅で、スマサポのアプリに共用施設の予約を載せて実証','オフィスの区画を20区画へ広げる'],SM],
 ['STEP 3','10か月目以降',['スマサポの取引先の管理会社へ、共用施設の予約を横展開','成果をもとに、資本面を含む関係を協議'],TK]];
ST.forEach((t,i)=>{const cx=0.6+i*4.1;
  card(s,cx,1.62,3.95,1.9);
  badge(s,cx+0.2,1.78,1.05,t[0],t[3],0.32);
  T(s,t[1],{x:cx+1.4,y:1.78,w:2.4,h:0.32,fontSize:12,bold:true,color:C.INK,valign:'middle'});
  T(s,L(t[2]),{x:cx+0.2,y:2.25,w:3.6,h:1.2,fontSize:11,color:C.INK2,valign:'top',paraSpaceAfter:4});
});
tbl(s,[[{text:'見る数字',options:TH},{text:'誰の成果か',options:TH}],
 ['稼働区画数・稼働率・1区画あたりの月売上','あどばる'],['オーナーへの還元額','オーナー'],
 ['空室対策をきっかけにした新規の管理受託件数','宅都グループ'],['共用施設予約の導入管理会社数・予約件数','スマサポ']],
 {x:0.6,y:3.78,w:7.3,colW:[5.2,2.1],rowH:0.4,fontSize:11});
card(s,8.1,3.78,4.65,2.0,C.WHITE);
T(s,'規模感（仮置き）',{x:8.3,y:3.9,w:4.3,h:0.28,fontSize:11,bold:true,color:C.MUT});
T(s,'オフィスの空室20区画 × 1区画の月売上30万円',{x:8.3,y:4.2,w:4.3,h:0.28,fontSize:10,color:C.INK2});
T(s,[{text:'年 7,200',options:{fontSize:26,bold:true,color:AD}},{text:' 万円の売上',options:{fontSize:12,bold:true,color:AD}}],{x:8.3,y:4.52,w:4.3,h:0.55});
T(s,'うちオーナーへの還元 約3,600万円。1区画の月売上は仮置きで、実績値に置き換えて精査します。',{x:8.3,y:5.1,w:4.3,h:0.6,fontSize:9,color:C.MUT,valign:'top'});
card(s,0.6,6.1,12.15,0.62,C.TINT_W,C.TINT_WL);
T(s,[{text:'お願い：',options:{bold:true,color:TK}},{text:'まずは試験運用の対象となる、管理オフィスの空室区画をご紹介いただけないでしょうか。',options:{color:C.INK}}],
  {x:0.85,y:6.1,w:11.7,h:0.62,fontSize:12,valign:'middle'});
s.addNotes('資本の話は最後のSTEPに置く。太田さんは売り急いでいないので、まず協業の数字を作る。');
p.writeFile({fileName:'あどばる_宅都スマサポ三者協業のご提案_20261203.pptx'}).then(()=>console.log('ok'));
