# -*- coding: utf-8 -*-
"""3案比較 v2（2026/11/29）のモデル。TMは11/29のフレンチイノベーティブHD 5か年計画（ブラッスリー9店）に更新。
単位：百万円（WB期＝10月〜翌9月）。オーベルジュはベースに含めず、上振れオプションとして別掲。"""
import json, os, collections
import build_upside as U
import build_chokuei as C

HERE = os.path.dirname(os.path.abspath(__file__))
YRS = [2027, 2028, 2029, 2030, 2031]
J = json.load(open(os.path.join(HERE, "tm_hd_plan_20261129.json"), encoding="utf-8"))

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
TAX = C.TAX

def row(y):
    wb_r, wb_o = C.WB[y][0] - C.TM_CONSULT, C.WB[y][1] - C.TM_CONSULT
    cl_r, cl_o = U.CLUB_R[y], U.CLUB_O[y]
    wi_r, wi_o = U.WIN[y][0] + U.SYN_R[y], U.WIN[y][1] + U.SYN_O[y]
    tm_r, tm_o = BR_R[y], BR_O[y]
    syn = HQ[y] * HQ_SAVE + tm_r * WINE_SYN
    rev = wb_r + cl_r + wi_r + tm_r
    op = wb_o + cl_o + wi_o + tm_o + syn
    pre = op - C.WB_NONOP[y] - TM_INT[y]
    return dict(wb_r=wb_r, wb_o=wb_o, cl_r=cl_r, cl_o=cl_o, wi_r=wi_r, wi_o=wi_o, tm_r=tm_r, tm_o=tm_o,
                syn=syn, rev=rev, op=op, pre=pre, ni=pre * (1 - TAX))
P = {y: row(y) for y in YRS}
SN = {k: [P[y][k] for y in YRS] for k in P[2027]}

# ── バリュエーション（億円）
WB_PRE, SH0, RATE = 26.1, 5790, 0.25
TM_EBITDA31 = 3.978        # FY2031（2031/4〜2032/3）ブラッスリーEBITDA（本部費控除後）
INST_31 = inst_bal("2032-03") / 100
DEPOSIT = 0.39 * 9
ADD_DEBT = 3.4
TM_V = (TM_EBITDA31 * 5 - INST_31 + DEPOSIT - ADD_DEBT) / (1 + RATE) ** 5
BUY = (1300 + 700) * 10 / 1e4 + 200 * 16 / 1e4
PX = round((WB_PRE + TM_V - BUY) / SH0 * 1e4)
PRE = PX * SH0 / 1e4
def rnd(raise_=5.0, ni=None):
    new = round(raise_ * 1e4 / PX); post = PX * (SH0 + new) / 1e4; own = new / (SH0 + new)
    ni = SN["ni"][4] if ni is None else ni
    mc = ni / 100 * 20; mult = mc * own / raise_
    return dict(new=new, post=post, own=own, mc=mc, mult=mult, irr=mult ** (1 / 4.5) - 1)
N5 = rnd()

# ── ワインを売る事業から見た比較（仮定は青字でExcelに出す）
CUST = dict(
    q=dict(name="カンテサンス（1店）", visits=14000, rpt=2.0, share=1.0, conv=0.03, gp=30.0,
           sales=1015.0, bev=0.25, wine=0.80, cost=0.30, margin=0.15,
           capital=40.0, capital_note="取得資金30億円（LBO15億円＋増資15億円）＋アーンアウト最大6.8億円",
           own_op=5.56, own_share=0.64),
    t=dict(name="ティエリーマルクス（9店・成熟時）", visits=9 * 460e6 / 6800, rpt=2.0, share=0.10, conv=0.01, gp=10.0,
           sales=9 * 460.0, bev=0.37, wine=0.60, cost=0.30, margin=0.15,
           capital=4.2, capital_note="WineBankの追加資金：運営会社の取得2.3億円＋出店資金の不足1.9億円（総投資は9店で約22億円、うち家主の分割払い12.5億円）",
           own_op=3.3, own_share=1.0),
    w=dict(name="ワイナート（現状）", subs=1100, web_ref=2400 * 12, conv_sub=0.05, conv_web=0.005, gp=5.0,
           capital=0.27, capital_note="承継対価150万円＋1年目の赤字1,080万円＋Web立上げ370万円の一部"))
def cust_calc(d):
    if "subs" in d:
        n = d["subs"] * d["conv_sub"] + d["web_ref"] * d["conv_web"]
        return dict(unique=d["subs"], target=d["subs"] + d["web_ref"], n=n, gp_c=n * d["gp"] / 100, gp_s=0.0)
    uniq = d["visits"] / d["rpt"]; tgt = uniq * d["share"]; n = tgt * d["conv"]
    gp_c = n * d["gp"] / 100                         # 百万円
    gp_s = d["sales"] * d["bev"] * d["wine"] * d["cost"] * d["margin"]
    return dict(unique=uniq, target=tgt, n=n, gp_c=gp_c, gp_s=gp_s)
CR = {k: cust_calc(v) for k, v in CUST.items()}

if __name__ == "__main__":
    for k in ("rev", "op", "ni", "tm_r", "tm_o"): print(k, [round(v, 1) for v in SN[k]])
    print("INST", {y: round(v) for y, v in INST.items()}, "INST_31", round(INST_31, 2), "TM_V", round(TM_V, 2), "PX", PX, "PRE", PRE, N5)
    for k, v in CR.items(): print(k, {a: round(b, 1) for a, b in v.items()})
    print("AB", {y: (round(AB_R[y]), round(AB_O[y] - AB_G[y]), round(AB_G[y])) for y in YRS})
