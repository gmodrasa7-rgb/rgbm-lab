from __future__ import annotations


def ruin_tree(price: float, panic_low: float, reclaim1: float, reclaim2: float) -> dict:
    if price < panic_low:
        return {"state":"panic-low-broken","leading_signal":"prior panic low failed","transition":"support becomes resistance","amplifier":"margin/credit, program selling, macro risk-off","irreversible_point":f"sustained trade below {panic_low:,.0f}","lowest_cost_response":"reduce exposure before waiting for ideal recovery"}
    if price < reclaim1:
        return {"state":"fragile-repair","leading_signal":"low held but first reclaim incomplete","transition":f"reclaim {reclaim1:,.0f}","amplifier":"volume-backed program/foreign buying","irreversible_point":f"re-break {panic_low:,.0f}","lowest_cost_response":"treat rebounds as information-rich risk-reduction windows"}
    if price < reclaim2:
        return {"state":"repair","leading_signal":f"{reclaim1:,.0f} reclaimed","transition":f"reclaim {reclaim2:,.0f}","amplifier":"higher lows + expanding VPE","irreversible_point":f"loss of {reclaim1:,.0f} with expanding sell volume","lowest_cost_response":"wait for confirmation rather than chase"}
    return {"state":"trend-repair-confirmation","leading_signal":f"{reclaim2:,.0f} reclaimed","transition":"test next historical supply zone","amplifier":"foreign/program absorption and short-cover","irreversible_point":f"failed breakout back below {reclaim1:,.0f}","lowest_cost_response":"raise upside state only while confirmation persists"}
