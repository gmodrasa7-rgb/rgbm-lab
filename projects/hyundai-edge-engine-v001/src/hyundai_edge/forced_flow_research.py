from __future__ import annotations

import hashlib
import json
import sqlite3
from dataclasses import asdict
from datetime import datetime, timezone

from .forced_flow import ForcedFlowEstimate, ForcedFlowInput, estimate_rebalance
from .point_in_time import parse_aware

FORCED_FLOW_MODEL_VERSION = "forced-flow-v0.1"


REQUIRED_METRICS = {
    "aum": "etf_aum_krw",
    "old_weight": "old_weight",
    "new_weight": "new_weight",
    "price": "reference_price_krw",
}


def ensure_forced_flow_research_schema(db: sqlite3.Connection) -> None:
    db.executescript("""
    CREATE TABLE IF NOT EXISTS forced_flow_runs (
        forced_flow_run_id INTEGER PRIMARY KEY AUTOINCREMENT,
        created_at TEXT NOT NULL,
        as_of TEXT NOT NULL,
        constituent_symbol TEXT NOT NULL,
        instrument_label TEXT NOT NULL,
        aum_observation_id INTEGER NOT NULL,
        old_weight_observation_id INTEGER NOT NULL,
        new_weight_observation_id INTEGER NOT NULL,
        price_observation_id INTEGER NOT NULL,
        adv_observation_id INTEGER,
        model_version TEXT NOT NULL,
        config_json TEXT NOT NULL,
        input_sha256 TEXT NOT NULL,
        output_json TEXT NOT NULL,
        FOREIGN KEY(aum_observation_id) REFERENCES observations(observation_id),
        FOREIGN KEY(old_weight_observation_id) REFERENCES observations(observation_id),
        FOREIGN KEY(new_weight_observation_id) REFERENCES observations(observation_id),
        FOREIGN KEY(price_observation_id) REFERENCES observations(observation_id),
        FOREIGN KEY(adv_observation_id) REFERENCES observations(observation_id)
    );
    CREATE TRIGGER IF NOT EXISTS trg_forced_flow_runs_no_update
    BEFORE UPDATE ON forced_flow_runs
    BEGIN
        SELECT RAISE(ABORT, 'forced-flow runs are immutable');
    END;
    CREATE TRIGGER IF NOT EXISTS trg_forced_flow_runs_no_delete
    BEFORE DELETE ON forced_flow_runs
    BEGIN
        SELECT RAISE(ABORT, 'forced-flow runs are immutable');
    END;
    """)
    db.commit()


def _row(db: sqlite3.Connection, observation_id: int) -> sqlite3.Row:
    row = db.execute("SELECT * FROM observations WHERE observation_id=?", (int(observation_id),)).fetchone()
    if row is None:
        raise ValueError(f"unknown observation {observation_id}")
    if row["value"] is None:
        raise ValueError(f"observation {observation_id} has no numeric value")
    if not row["payload_sha256"]:
        raise ValueError(f"observation {observation_id} has no payload hash")
    return row


def _check_as_of(row: sqlite3.Row, cutoff) -> None:
    if row["available_at"] is None or parse_aware(row["available_at"]) > cutoff:
        raise ValueError(f"observation {row['observation_id']} was not available by as_of")


def _input_digest(
    rows: list[sqlite3.Row],
    *,
    config: dict,
    as_of: str,
    model_version: str,
) -> str:
    inputs = [(int(r["observation_id"]), str(r["payload_sha256"])) for r in rows]
    input_payload = json.dumps(
        {"inputs": inputs, "config": config, "as_of": parse_aware(as_of).isoformat(), "model": model_version},
        sort_keys=True,
        separators=(",", ":"),
    )
    return hashlib.sha256(input_payload.encode("utf-8")).hexdigest()


def estimate_rebalance_from_observations(
    db: sqlite3.Connection,
    *,
    as_of: str,
    instrument_label: str,
    aum_observation_id: int,
    old_weight_observation_id: int,
    new_weight_observation_id: int,
    price_observation_id: int,
    adv_observation_id: int | None = None,
    tracking_fraction_low: float = 0.85,
    tracking_fraction_high: float = 1.0,
    aum_uncertainty_pct: float = 0.05,
    store_run: bool = True,
) -> ForcedFlowEstimate:
    """Point-in-time Forced-Flow Atlas estimate sealed to source observations."""
    ensure_forced_flow_research_schema(db)
    cutoff = parse_aware(as_of)
    if not instrument_label.strip():
        raise ValueError("instrument_label is required")

    rows = {
        "aum": _row(db, aum_observation_id),
        "old_weight": _row(db, old_weight_observation_id),
        "new_weight": _row(db, new_weight_observation_id),
        "price": _row(db, price_observation_id),
    }
    if adv_observation_id is not None:
        rows["adv"] = _row(db, adv_observation_id)

    for row in rows.values():
        _check_as_of(row, cutoff)

    for key, expected_metric in REQUIRED_METRICS.items():
        if rows[key]["metric"] != expected_metric:
            raise ValueError(
                f"{key} observation must use metric {expected_metric}, got {rows[key]['metric']}"
            )
    if "adv" in rows and rows["adv"]["metric"] != "adv_shares":
        raise ValueError("adv observation must use metric adv_shares")

    symbols = {rows[key]["symbol"] for key in ("old_weight", "new_weight", "price")}
    if len(symbols) != 1:
        raise ValueError("weight/price observations must refer to the same constituent symbol")
    constituent_symbol = next(iter(symbols))

    if rows["new_weight"]["temporal_semantics"] not in {"scheduled", "reference"}:
        raise ValueError("new_weight should be a scheduled/reference constraint, not an after-the-fact realized label")

    inp = ForcedFlowInput(
        aum_krw=float(rows["aum"]["value"]),
        old_weight=float(rows["old_weight"]["value"]),
        new_weight=float(rows["new_weight"]["value"]),
        reference_price_krw=float(rows["price"]["value"]),
        tracking_fraction_low=tracking_fraction_low,
        tracking_fraction_high=tracking_fraction_high,
        aum_uncertainty_pct=aum_uncertainty_pct,
        adv_shares=float(rows["adv"]["value"]) if "adv" in rows else None,
    )
    estimate = estimate_rebalance(inp)

    if store_run:
        ordered = [rows["aum"], rows["old_weight"], rows["new_weight"], rows["price"]]
        if "adv" in rows:
            ordered.append(rows["adv"])
        config = {
            "tracking_fraction_low": tracking_fraction_low,
            "tracking_fraction_high": tracking_fraction_high,
            "aum_uncertainty_pct": aum_uncertainty_pct,
        }
        digest = _input_digest(
            ordered,
            config=config,
            as_of=cutoff.isoformat(),
            model_version=FORCED_FLOW_MODEL_VERSION,
        )
        with db:
            db.execute(
                """INSERT INTO forced_flow_runs(
                    created_at, as_of, constituent_symbol, instrument_label,
                    aum_observation_id, old_weight_observation_id,
                    new_weight_observation_id, price_observation_id,
                    adv_observation_id, model_version, config_json,
                    input_sha256, output_json
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                (
                    datetime.now(timezone.utc).isoformat(), cutoff.isoformat(), constituent_symbol,
                    instrument_label, aum_observation_id, old_weight_observation_id,
                    new_weight_observation_id, price_observation_id, adv_observation_id,
                    FORCED_FLOW_MODEL_VERSION, json.dumps(config, sort_keys=True),
                    digest, json.dumps(asdict(estimate), ensure_ascii=False, sort_keys=True),
                ),
            )
    return estimate


def verify_forced_flow_run(db: sqlite3.Connection, forced_flow_run_id: int) -> bool:
    """Verify that the run still points to the exact hashed source observations/config."""
    ensure_forced_flow_research_schema(db)
    run = db.execute(
        "SELECT * FROM forced_flow_runs WHERE forced_flow_run_id=?",
        (int(forced_flow_run_id),),
    ).fetchone()
    if run is None:
        return False
    ids = [
        run["aum_observation_id"], run["old_weight_observation_id"],
        run["new_weight_observation_id"], run["price_observation_id"],
    ]
    if run["adv_observation_id"] is not None:
        ids.append(run["adv_observation_id"])
    try:
        rows = [_row(db, int(observation_id)) for observation_id in ids]
        config = json.loads(run["config_json"])
    except (ValueError, json.JSONDecodeError):
        return False
    digest = _input_digest(
        rows,
        config=config,
        as_of=run["as_of"],
        model_version=run["model_version"],
    )
    return digest == run["input_sha256"]
