from __future__ import annotations
from typing import Optional

def scenario_update(confirmation: float, price: float, execution_strength: Optional[float]=None, program_net_shares: Optional[float]=None, high_exec_no_progress: bool=False) -> dict:
    up=0.22+0.58*confirmation; side=0.50-0.20*confirmation; down=1.0-up-side
    if program_net_shares is not None:
        if program_net_shares>0: up+=0.04; down-=0.02; side-=0.02
        elif program_net_shares<0: down+=0.04; up-=0.03; side-=0.01
    if execution_strength is not None and execution_strength>=84 and not high_exec_no_progress:
        up+=0.03; side-=0.02; down-=0.01
    if high_exec_no_progress:
        up-=0.14; down+=0.08; side+=0.06
    vals={"up_recovery":max(up,0.01),"absorption_sideways":max(side,0.01),"failure_retest":max(down,0.01)}
    s=sum(vals.values())
    return {k:round(v/s,4) for k,v in vals.items()}
