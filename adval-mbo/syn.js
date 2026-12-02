const D=require('./design.js')();
const {p,C,F,T,light,card,badge,TH,tbl,slide}=D;
const s=slide(); light(s);
T(s,'スマサポ × あどばる（＋WineBank）のシナジー',{x:0.6,y:0.32,w:12.2,h:0.55,fontSize:24,bold:true,color:C.INK});
T(s,'3社が持つものを組み合わせ、物件の供給・送客・資金の3つで効果を出す　｜　2026年12月2日',
  {x:0.6,y:0.86,w:12.1,h:0.3,fontSize:11,color:C.MUT});
const CO=[
 ['スマサポ',C.BLUE,C.TINT_B,['賃貸管理会社のネットワーク（株主に大東建託パートナーズ・三好不動産）','入居者アプリ「totono」で入居者と直接つながる','上場会社の信用']],
 ['あどばる',C.ACC,C.TINT_A,['貸会議室・パーティースペースの出店と運営','ケータリング','不動産事業部（物件の仕入れ・売却）']],
 ['WineBank',C.WARN,C.TINT_W,['ワインオークション','直輸入ワインの調達','THIERRY MARX ブラッスリーの出店計画']]];
const W=3.95,G=0.15;
CO.forEach((c,i)=>{
  const x=0.6+i*(W+G);
  card(s,x,1.25,W,1.32,c[2],c[2]);
  badge(s,x+0.18,1.36,1.45,c[0],c[1],0.32);
  T(s,c[3].map((t,n)=>({text:t,options:{bullet:{indent:11},breakLine:n<c[3].length-1}})),
    {x:x+0.15,y:1.74,w:W-0.3,h:0.78,fontSize:9.5,color:C.INK2,valign:'top',paraSpaceAfter:1});
});
const hi=(t,c)=>({text:t,options:{bold:true,color:c}});
const R=[
 ['売上','物件の供給','スマサポ → あどばる','管理会社から空室・共用部・遊休区画の紹介を受け、出店候補と出店ペースを増やす。内装や保証金の負担も下げられる','出店年5〜10拠点で増収1〜3億','中'],
 ['売上','管理会社向けの商材','あどばる → スマサポ','共用部のラウンジ化や空室のスペース運営を、スマサポが管理会社・オーナーに提案できる商材にする','運営受託・手数料収入','中'],
 ['売上','入居者への送客','スマサポ → あどばる・WineBank','入居者アプリでパーティースペース・ケータリング・ワインの入居者特典を案内する','規模は小さいが追加費用ほぼゼロ','低〜中'],
 ['売上・原価','ワイン × スペース','WineBank ⇄ あどばる','スペース利用やケータリングで直輸入ワインを出し、飲料原価を下げる。試飲会・オークションの会場にスペースを使う','ドリンク粗利の改善','中'],
 ['財務','借入の借り換え','上場グループ → あどばる','上場会社の信用で、ビジョン借入（期末10億前後）を銀行の長期借入に借り換え、中野の連帯保証を外す。A案なら払込金5.8億で直接返済','返済負担の平準化','高'],
 ['コスト','管理部門・採用','グループ全体','上場会社の管理体制と採用力を共有する。一方で内部統制・監査対応で年数千万円のコストが増える','差し引きは小さい','中']];
const conf=c=>c=='高'?C.POS:(c=='中'?C.BLUE:C.WARN);
const H=['区分','シナジー','内容','効果の目安','確度'].map((t,i)=>({text:t,options:Object.assign({},TH,{fontSize:10,align:i==4?'center':'left'})}));
tbl(s,[H].concat(R.map((r,i)=>[
  {text:r[0],options:{color:C.MUT}},
  {text:[{text:r[1],options:{bold:true,color:C.INK,breakLine:true}},{text:r[2],options:{fontSize:8.5,color:C.MUT}}]},
  {text:r[3]},
  {text:r[4],options:{bold:true,color:C.INK}},
  {text:r[5],options:{align:'center',bold:true,color:conf(r[5])}}].map(c=>{c.options=Object.assign({fill:i%2?'F7F9FB':C.WHITE},c.options||{});return c;}))),
 {x:0.6,y:2.72,w:12.15,colW:[0.95,2.35,5.75,2.1,1.0],rowH:0.5,fontSize:9.5});
card(s,0.6,6.3,12.15,0.5,C.TINT_A,C.TINT_AL);
T(s,[{text:'目標：シナジーで営業利益 +0.74億以上　',options:{bold:true,color:C.ACC}},
     {text:'株式交換後の1株あたり利益をスマサポ単体並みに保つ水準。物件の供給数をKPIとして合意書に書き込む。',options:{color:C.INK}}],
  {x:0.8,y:6.3,w:11.8,h:0.5,fontSize:11,valign:'middle'});
T(s,'注：WineBankとの取引は、中野が両社に関わるため上場グループでは関連当事者取引として開示が必要になり、条件を第三者と同等にする必要がある。効果の目安は過去の試算（1拠点あたり年商2,000〜3,000万円）にもとづく概算。',
  {x:0.6,y:6.9,w:12.15,h:0.45,fontSize:8.5,color:C.MUT,valign:'top'});
s.addNotes('一番大きいのは物件の供給と借入の借り換え。送客やワインは小さいが費用がかからない。WineBankとの取引は関連当事者取引になる点に注意。');
p.writeFile({fileName:'あどばる_スマサポ_WineBank_シナジー_20261202.pptx'}).then(()=>console.log('ok'));
