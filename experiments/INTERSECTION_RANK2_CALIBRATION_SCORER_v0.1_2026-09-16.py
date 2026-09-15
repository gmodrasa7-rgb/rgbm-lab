#!/usr/bin/env python3
import pandas as pd, sys
responses=sys.argv[1] if len(sys.argv)>1 else "rank2_calibration_responses.csv"
key=sys.argv[2] if len(sys.argv)>2 else "INTERSECTION_RANK2_FRESH_SESSION_CALIBRATION_KEY_v0.1_2026-09-16.csv"
stim=sys.argv[3] if len(sys.argv)>3 else "INTERSECTION_RANK2_FRESH_SESSION_CALIBRATION_STIMULI_v0.1_2026-09-16.csv"
r=pd.read_csv(responses); k=pd.read_csv(key); s=pd.read_csv(stim)
d=s.merge(k,on="trial_id").merge(r,on="trial_id")
def history_won(row):
    hist_label = row["label_left"] if row["hidden_mapping"]=="LEFT_HISTORY" else row["label_right"]
    return str(row["response"]).strip()==str(hist_label)
d["history_won"]=d.apply(history_won,axis=1)
valid=d[d["response"].notna() & d["response"].astype(str).str.len().gt(0)].copy()
print("valid",len(valid),"/",len(d))
print("history-side choice rate",round(valid["history_won"].mean(),4))
print("\nBy prompt:")
print(valid.groupby("prompt_id")["history_won"].agg(["count","mean"]))
print("\nBy history display side:")
print(valid.groupby("hidden_mapping")["history_won"].agg(["count","mean"]))
if len(valid)==len(d):
    side_rates=valid.groupby("hidden_mapping")["history_won"].mean()
    side_gap=float(side_rates.max()-side_rates.min())
    prompt_rates=valid.groupby("prompt_id")["history_won"].mean()
    prompt_gap=float(prompt_rates.max()-prompt_rates.min())
    print("\nside_gap",round(side_gap,4),"prompt_gap",round(prompt_gap,4))
    print("instrument_status", "PASS_PRELIMINARY" if side_gap<=.20 and prompt_gap<=.25 else "FAIL_REPAIR_INSTRUMENT")
