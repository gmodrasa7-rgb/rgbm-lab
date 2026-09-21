import numpy as np

# E043 reference implementation.
# Synthetic exploratory model: NOT empirically calibrated and NOT a probability forecast.

def sigmoid(x):
    return 1/(1+np.exp(-np.clip(x,-50,50)))

def step(state,p,tech=1.0):
    K,G,M,V,H=state
    c=sigmoid(p["c0"]+p["aK"]*np.log1p(K)-p["aM"]*M-p["aV"]*V)
    E=sigmoid(p["e0"]+p["eRet"]*(1-c)+p["eM"]*M+p["eV"]*V-p["eRisk"]*p["burden"])
    N0=sigmoid(p["n0"]+p["nM"]*M+p["nV"]*V-p["nK"]*np.log1p(K))
    N=N0*H
    Y=tech*G*(0.55+0.75*E)
    X=c*Y
    K2=max(0.01,K+p["rho_x"]*X/(1+p["k_sat"]*K)-p["dK"]*K-p["k_crowd"]*K*K)
    suppress=c*np.log1p(K)
    M2=np.clip(M+p["m_recover"]*(1-M)-p["m_suppress"]*suppress,0,1)
    V2=np.clip(V+p["v_recover"]*(1-V)-p["v_suppress"]*suppress,0,1)
    h_build=p["h_build"]*E*(G/(1+G))*(1-H)
    h_loss=p["h_loss"]*c*(1-M)*(1-V)*H+p["h_decay"]*(1-E)*H
    H2=float(np.clip(H+h_build-h_loss,0,1))
    growth=p["innov_prod"]*E*G*max(0,1-G/p["Gmax"])*(0.6+0.4*H)
    entry=p["entry_prod"]*N
    reinv=p["rho_g"]*X/(1+p["g_sat"]*G)
    depletion=p["deplete"]*c*G
    closure=p["closure"]*(1-M)*(1-V)*G
    G2=max(0.01,G+growth+entry+reinv-p["dG"]*G-depletion-closure)
    return (K2,G2,M2,V2,H2), {"capture":c,"explore":E,"entry":N,"Y":Y,"X":X}

# Full vectorized ensemble and scenario settings are specified in README_KO.md and RUN_RECORD.json.
# The repository intentionally treats this as a branch generator rather than a calibrated forecast.
