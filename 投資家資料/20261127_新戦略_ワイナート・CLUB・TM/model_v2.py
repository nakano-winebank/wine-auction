# -*- coding: utf-8 -*-
"""3案比較 v2（2026/11/29）のモデル。TMは11/29のフレンチイノベーティブHD 5か年計画（ブラッスリー9店）に更新。
単位：百万円（WB期＝10月〜翌9月）。オーベルジュはベースに含めず、上振れオプションとして別掲。
12/5更新：TMは12/4 v2（地方店ひらまつ水準・136席、戸髙さん確認済み）、ワイナートは12/4のFIX版（戸髙さん確認済み）に差し替え。
旧版（11/29のTM・ワイナートの仮置き）に戻すときは TM_JSON と WIN_FIX を下の行で切り替える。"""
import json, os, collections
import build_upside as U
import build_chokuei as C

HERE = os.path.dirname(os.path.abspath(__file__))
YRS = [2027, 2028, 2029, 2030, 2031]
TM_JSON = "tm_hd_plan_20261204v2.json"     # 旧：tm_hd_plan_20261129.json
WIN_FIX = True                              # False で旧ワイナート（3案比較の③の仮置き）
J = json.load(open(os.path.join(HERE, TM_JSON), encoding="utf-8"))
# ワイナート 12/4 FIX版（投資家資料/20261202_ワイナート事業計画、年次集計のWB決算期。①〜④の合計）
WIN12_R = {2027: 30.61, 2028: 67.77, 2029: 113.54, 2030: 148.67, 2031: 158.62}
WIN12_O = {2027: -8.03, 2028: -7.14, 2029: 2.36, 2030: 8.05, 2031: 10.53}

def wbfy(key):
    s = collections.defaultdict(float)
    for m, v in zip(J["months"], J[key]):
        y, mo = map(int, m.split("-")); s[y + 1 if mo >= 10 else y] += v
    return s
BR_R, BR_O, BR_E = wbfy("br_rev"), wbfy("br_op"), wbfy("br_ebitda")
AB_R, AB_O, AB_G = wbfy("ab_rev"), wbfy("ab_op"), wbfy("ab_gain")
STORES = {y: J["stores"][J["months"].index(f"{y}-09")] if f"{y}-09" in J["months"] else 0 for y in YRS}
STORES[2027] = 1

# 家主の分割払い（内装100＋保証金38.9）残高：店舗ごとに開業月から月1.296百万円を返済（内装120回・保証金84回）
OPEN = ["2027-04", "2028-10", "2029-07", "2029-12", "2030-10", "2031-04", "2031-10", "2032-01", "2032-03"]
def mi(s): y, m = map(int, s.split("-")); return y * 12 + m
def inst_bal(ym):
    t = mi(ym); b = 0.0
    for o in OPEN:
        k = t - mi(o)
        if k < 0: continue
        b += max(0, 100 - 100 / 120 * k) + max(0, 38.9 - 38.9 / 84 * k)
    return b
INST = {y: inst_bal(f"{y}-09") for y in YRS}
TM_INT = {y: (inst_bal(f"{y-1}-09") + INST[y]) / 2 * 0.03 for y in YRS}

HQ = C.HQ; HQ_SAVE = 0.30; WINE_SYN = 0.011
# ── 11/29 再修正：TM運営会社（BTM）の株主（2026/11/25 株主名簿・資本政策、12/15増資・2月末P3払込後）
#    甲側：ワイン・ラ・ターブル1,300株（中野49%）＋P3 700株＋中野個人33株＝2,033株（81.3%）
#    外部：L&C（田角様）134・池上様66・城戸様66・小林様67・見原様67・新規1名67＝467株（18.7%）。交換の義務はない
BTM_SH = dict(latable=1300, p3=700, nakano=33)
BTM_EXT = 467
BTM_TOTAL = sum(BTM_SH.values()) + BTM_EXT
TM_OWN = sum(BTM_SH.values()) / BTM_TOTAL            # 0.813：外部株主は交換に応じない前提
# ── 11/29 修正②（同日再修正）：オーベルジュの企画・マネジメントフィー 1施設1億円（保守的）。
#    開業の1年前の期に計上（29/9期〜各1億円）、直接費10%（仮置き）。
#    開発資金は投資家に依頼するため、WineBankの投下資本・借入には含めない。運営損益・分譲益はベース外。
AUB_OPEN = {2029: 1, 2030: 1, 2031: 1}  # 余市（2030/7開業）→29/9期、軽井沢or熱海（2031/7）→30/9期、京都or箱根（2032/3）→31/9期
AUB_FEE = 100.0; AUB_COST = 0.10
AF_R = {y: AUB_OPEN.get(y, 0) * AUB_FEE for y in YRS}
AF_O = {y: AF_R[y] * (1 - AUB_COST) for y in YRS}
# ── 11/29 修正③：ワイナートの日本ワインEC（コンテストを通じて生産者から直接仕入れ、将来は輸出も）。
#    ワイナート事業の売上を、30/9期以降は従来想定の200%に（29/9期は約170%）。EC粗利35%、営業利益率10%（28/9期は立上げで0）。
WIN_BASE = {y: U.WIN[y][0] + U.SYN_R[y] for y in YRS}
WEC_R = {2027: 0.0, 2028: 15.0, 2029: round(WIN_BASE[2029] * 0.7, 1), 2030: round(WIN_BASE[2030], 1), 2031: round(WIN_BASE[2031], 1)}
WEC_GP = {y: WEC_R[y] * 0.35 for y in YRS}
WEC_O = {y: (0.0 if y <= 2028 else WEC_R[y] * 0.10) for y in YRS}
TAX = C.TAX

def row(y):
    wb_r, wb_o = C.WB[y][0] - C.TM_CONSULT, C.WB[y][1] - C.TM_CONSULT
    cl_r, cl_o = U.CLUB_R[y], U.CLUB_O[y]
    wi_r, wi_o = U.WIN[y][0] + U.SYN_R[y] + WEC_R[y], U.WIN[y][1] + U.SYN_O[y] + WEC_O[y]
    if WIN_FIX:
        wi_r, wi_o = WIN12_R[y], WIN12_O[y]
    af_r, af_o = AF_R[y], AF_O[y]
    tm_r, tm_o = BR_R[y], BR_O[y]
    syn = HQ[y] * HQ_SAVE + tm_r * WINE_SYN
    rev = wb_r + cl_r + wi_r + tm_r + af_r
    op = wb_o + cl_o + wi_o + tm_o + syn + af_o
    pre = op - C.WB_NONOP[y] - TM_INT[y]
    nci = (tm_o - TM_INT[y]) * (1 - TAX) * (1 - TM_OWN)       # TM外部株主（18.7%）の持分
    ni = pre * (1 - TAX) - nci
    return dict(nci=nci,wb_r=wb_r, wb_o=wb_o, cl_r=cl_r, cl_o=cl_o, wi_r=wi_r, wi_o=wi_o, tm_r=tm_r, tm_o=tm_o, af_r=af_r, af_o=af_o,
                syn=syn, rev=rev, op=op, pre=pre, ni=ni)
P = {y: row(y) for y in YRS}
SN = {k: [P[y][k] for y in YRS] for k in P[2027]}

# ── 12/8 最終版：戸髙さんの5か年事業計画（WineBank_5か年事業計画_27-31期.xlsx）の連結の数字で上書きする。
#    False にすると、上の model_v2 の計算（12/5版）に戻る。
FINAL = True
F = json.load(open(os.path.join(HERE, "plan_final_20261208.json"), encoding="utf-8"))
WB_NI_FINAL = F["wb_ni"]
CLUB_STORES, CLUB_MEMBERS = F["club_stores"], F["club_members"]
if FINAL:
    SN.update(wb_r=[a + b for a, b in zip(F["wb_rev"], F["elim_rev"])], wb_o=F["wb_op"],
              cl_r=F["cl_rev"], cl_o=F["cl_op"], wi_r=F["wi_rev"], wi_o=F["wi_op"],
              tm_r=F["br_rev"], tm_o=F["br_op"], af_r=F["af_rev"], af_o=F["af_op"], syn=F["syn"],
              rev=F["rev"], op=F["op"], pre=F["pre"], nci=F["nci"], ni=F["ni"])
    for i, y in enumerate(YRS):
        P[y].update({k: SN[k][i] for k in SN})
    _chk = [round(SN["wb_r"][i] + SN["cl_r"][i] + SN["wi_r"][i] + SN["tm_r"][i] + SN["af_r"][i] - SN["rev"][i], 1) for i in range(5)]
    assert all(abs(c) < 0.2 for c in _chk), _chk

# ── バリュエーション（億円）
WB_PRE, SH0, RATE = 26.1, 5790, 0.25
TM_EBITDA31 = sum(J["br_ebitda"][-12:]) / 100   # FY2031（2031/4〜2032/3）ブラッスリーEBITDA（本部費控除後）。11/29版3.978→12/4 v2 3.945
INST_31 = inst_bal("2032-03") / 100
DEPOSIT = 0.39 * 9
ADD_DEBT = 3.4
TM_V100 = (TM_EBITDA31 * 5 - INST_31 + DEPOSIT - ADD_DEBT) / (1 + RATE) ** 5    # 100%の評価（割戻し）
TM_V = TM_V100 * TM_OWN                                                          # 甲側81.3%分
TM_V_LAST = sum(BTM_SH.values()) * 16 / 1e4                                      # 直近の第三者価格16万円×2,033株
# 甲側株式の対価（株式交付でWineBank株を割当）：ラ・ターブル・P3は1株10万円、中野個人は取得価格15万円
BUY = (BTM_SH["latable"] + BTM_SH["p3"]) * 10 / 1e4 + BTM_SH["nakano"] * 15 / 1e4
PRE_LO, PRE_HI = WB_PRE + TM_V - BUY, WB_PRE + TM_V_LAST - BUY
PX = 47                   # 1株47万円（中野決定。上の2つの評価のレンジ 46〜47万円の上限）
PRE = PX * SH0 / 1e4
RAISE = 1.5               # 現金の増資（TMの出店資金）
XCH_SH = round(BUY * 1e4 / PX)                         # 株式交付で発行する新株
CASH_SH = round(RAISE * 1e4 / PX)
TOT_SH = SH0 + XCH_SH + CASH_SH
POST = PX * TOT_SH / 1e4
def rnd(raise_=RAISE, ni=None):
    own = CASH_SH / TOT_SH
    ni = SN["ni"][4] if ni is None else ni
    mc = ni / 100 * 20; mult = mc * own / raise_
    return dict(new=CASH_SH, xch=XCH_SH, post=POST, own=own, mc=mc, mult=mult, irr=mult ** (1 / 4.5) - 1)
N5 = rnd()

# ── ワインを売る事業から見た比較（仮定は青字でExcelに出す）
CUST = dict(
    q=dict(name="カンテサンス（1店）", visits=14000, rpt=2.0, share=1.0, conv=0.03, gp=30.0,
           sales=1015.0, bev=0.25, wine=0.80, cost=0.30, margin=0.15,
           capital=36.0, capital_note="取得資金30億円（LBO15億円＋増資15億円）＋アーンアウト等",
           own_op=5.56, own_share=0.64),
    t=dict(name="ティエリーマルクス（9店・成熟時）", visits=9 * 460e6 / 6800, rpt=2.0, share=0.10, conv=0.01, gp=10.0,
           sales=9 * 460.0, bev=0.37, wine=0.60, cost=0.30, margin=0.15,
           capital=3.55, capital_note="現金の増資1.5億円＋株式交付2.05億円（総投資は9店で約22億円、うち家主の分割払い12.5億円）",
           own_op=3.3, own_share=0.813),
    w=dict(name="ワイナート（現状）", subs=1100, web_ref=2400 * 12, conv_sub=0.05, conv_web=0.005, gp=5.0,
           capital=0.27, capital_note="承継対価150万円＋1年目の赤字1,080万円＋Web立上げ370万円の一部",
           ec_gp=None))
def cust_calc(d):
    if "subs" in d:
        n = d["subs"] * d["conv_sub"] + d["web_ref"] * d["conv_web"]
        return dict(unique=d["subs"], target=d["subs"] + d["web_ref"], n=n, gp_c=n * d["gp"] / 100, gp_s=WEC_GP[2031])
    uniq = d["visits"] / d["rpt"]; tgt = uniq * d["share"]; n = tgt * d["conv"]
    gp_c = n * d["gp"] / 100                         # 百万円
    gp_s = d["sales"] * d["bev"] * d["wine"] * d["cost"] * d["margin"]
    return dict(unique=uniq, target=tgt, n=n, gp_c=gp_c, gp_s=gp_s)
CR = {k: cust_calc(v) for k, v in CUST.items()}

if __name__ == "__main__":
    for k in ("rev", "op", "ni", "tm_r", "tm_o", "wi_r", "wi_o", "af_r"): print(k, [round(v, 1) for v in SN[k]])
    print("WIN_BASE", {y: round(v,1) for y,v in WIN_BASE.items()}, "ratio", {y: round(SN["wi_r"][i]/WIN_BASE[y],2) for i,y in enumerate(YRS)})
    print("TM_OWN", round(TM_OWN,4), "TM_V", round(TM_V, 2), "TM_V_LAST", TM_V_LAST, "BUY", BUY, "PRE range", round(PRE_LO,2), round(PRE_HI,2), "PX", PX, "PRE", PRE, "XCH", XCH_SH, "CASH", CASH_SH, "POST", POST, N5)
    for k, v in CR.items(): print(k, {a: round(b, 1) for a, b in v.items()})
    print("AB", {y: (round(AB_R[y]), round(AB_O[y] - AB_G[y]), round(AB_G[y])) for y in YRS})
