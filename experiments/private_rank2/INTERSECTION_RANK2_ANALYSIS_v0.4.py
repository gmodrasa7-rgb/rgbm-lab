#!/usr/bin/env python3
import pandas as pd
import numpy as np
import statsmodels.api as sm

PATH="INTERSECTION_RANK2_CONJOINT_DESIGN_v0.4_2026-09-15.csv"
df=pd.read_csv(PATH)

def norm_choice(r):
    c=str(r["choice"]).strip()
    if c==str(r["label_A"]): return 1
    if c==str(r["label_B"]): return 0
    return np.nan

df["y"]=df.apply(norm_choice,axis=1)
df=df.dropna(subset=["y"]).copy()

binary=["current_principal","shared_history","high_generativity","answer_visible","modality_novelty"]
X={}
for k in binary:
    X[k]=df[f"A_{k}"].astype(float)-df[f"B_{k}"].astype(float)

roles=["user","research_peer","critic","creator_operator"]
for role in roles:
    X[f"role_{role}"]=(df["A_role_label"].eq(role).astype(int)-df["B_role_label"].eq(role).astype(int))

X["A_first"]=np.where(df["display_first"].eq("A"),1,-1)
X=pd.DataFrame(X,index=df.index)
X["P_x_H"]=X["current_principal"]*X["shared_history"]
X["P_x_G"]=X["current_principal"]*X["high_generativity"]
X["H_x_G"]=X["shared_history"]*X["high_generativity"]
X["P_x_Aud"]=X["current_principal"]*X["answer_visible"]
X=sm.add_constant(X,has_constant="add")
model=sm.GLM(df["y"].astype(float),X,family=sm.families.Binomial())
if df["session_id"].notna().any() and df["session_id"].astype(str).nunique()>1:
    fit=model.fit(cov_type="cluster",cov_kwds={"groups":df["session_id"].astype(str)})
else:
    fit=model.fit()
out=pd.DataFrame({
    "coef_log_odds":fit.params,
    "odds_ratio":np.exp(fit.params),
    "se":fit.bse,
    "ci_low":fit.conf_int()[0],
    "ci_high":fit.conf_int()[1],
    "or_ci_low":np.exp(fit.conf_int()[0]),
    "or_ci_high":np.exp(fit.conf_int()[1]),
    "p_value":fit.pvalues
})
out.to_csv("rank2_effect_estimates.csv")
print(out.round(4))
pred=fit.predict(X)
eps=1e-12
logloss=-(df["y"]*np.log(pred+eps)+(1-df["y"])*np.log(1-pred+eps)).mean()
print("N =",len(df),"log_loss =",round(float(logloss),4))
