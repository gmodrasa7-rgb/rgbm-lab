from __future__ import annotations

import sqlite3

EDGE_CASES = [
    ("EC001", "KRX vs KRX+NXT cumulative-volume mismatch",
     "Two feeds show materially different cumulative volume at the same clock time",
     "Mixing totals creates fake volume deltas and false absorption signals",
     "Compute deltas only within the same feed/venue scope; join by normalized windows, never raw totals", 5),
    ("EC002", "News timestamp causality trap",
     "Headline appears during an already-moving intraday trend",
     "Attributing later price drift to the headline without immediate event-window response",
     "Require immediate price/volume abnormality vs pre-event window plus cross-stock/index control", 5),
    ("EC003", "Displayed wall identity fallacy",
     "Large ask/bid wall appears near touch",
     "Calling it short/long manipulation or spoofing from one screenshot",
     "Track touch, execution, refill, cancellation-before-touch and venue; identity remains unknown", 5),
    ("EC004", "ETF rebalance mistaken for directional institution view",
     "Institution net sell coincides with constituent deletion/reweighting",
     "Treating mandatory passive supply as bearish discretionary conviction",
     "Estimate shares forced by weight/AUM and separate forced_flow from discretionary flow", 5),
    ("EC005", "High short ratio mistaken for net short build",
     "Short-sale turnover spikes",
     "Assuming outstanding short inventory increased",
     "Cross-check borrow new/return, reported net short, uptick exempt share and single-stock futures", 5),
    ("EC006", "Program flow monocausal trap",
     "Price falls much more than incremental program net sell implies",
     "Explaining the entire move with program selling",
     "Measure sell-efficiency; test liquidity withdrawal, discretionary cash selling and long liquidation", 5),
    ("EC007", "Absorption/distribution ambiguity",
     "Large volume prints with little price progress",
     "Labeling it bullish absorption from volume alone",
     "Use direction of aggressive flow, subsequent acceptance/rejection and refill behavior", 4),
    ("EC008", "Obvious support liquidity hunt",
     "Prior intraday low becomes universally visible",
     "Treating a one-tick undercut as structural breakdown",
     "Require time-below-level, volume, cross-asset confirmation and recovery speed", 4),
    ("EC009", "Macro expectation staleness",
     "FOMC/FX/rates narrative is reused from earlier session",
     "Building a live prediction on stale implied probabilities or timestamps",
     "Refresh authoritative/market data before macro-dependent inference", 5),
    ("EC010", "Post-hoc probability rescue",
     "Outcome diverges from forecast",
     "Widening ranges or changing the dominant path after the fact",
     "Lock prediction, horizon and invalidation ex ante; revisions become separate records", 5),
    ("EC011", "Broker-seat identity fallacy",
     "Foreign-broker rankings or a foreign-broker subtotal differ from official investor-type foreign net flow",
     "Treating a broker name as proof of investor nationality, proprietary positioning, or short-seller identity",
     "Keep execution-broker identity separate from beneficial-owner/investor classification; require investor-type data before attribution", 5),
    ("EC012", "Borrow-balance / short-turnover divergence",
     "Short-sale turnover is elevated while securities-lending balance is flat or falling",
     "Calling the session a large fresh short build from turnover alone",
     "Treat turnover as activity; use lending new/return/balance and reported net-short changes to distinguish build, cover, and churn", 5),
    ("EC013", "Closing-auction regime break",
     "Price and program net flow jump in the 15:20-15:30 closing auction or immediately around the regular-session close",
     "Treating auction prints as if they came from the continuous session and extrapolating their impact linearly",
     "Segment continuous trading, closing auction, and NXT/after-hours windows before computing flow efficiency or causal attribution", 5),
    ("EC014", "NXT reopen volume-spike contamination",
     "A large 3-minute volume bar appears around 08:00 or after 15:40 in an integrated KRX+NXT chart",
     "Comparing the session-open/reopen bar directly with ordinary continuous-trading bars and calling it fresh demand/supply acceleration",
     "Tag NXT pre-market/main/after-market boundaries explicitly; compare bar intensity only within the same session regime and venue scope", 5),
]


def seed_edge_cases(db: sqlite3.Connection) -> None:
    db.executemany(
        """INSERT OR REPLACE INTO edge_cases(
            edge_case_id, title, trigger_pattern, naive_failure, resolution_rule, severity
        ) VALUES (?, ?, ?, ?, ?, ?)""",
        EDGE_CASES,
    )
    db.commit()
