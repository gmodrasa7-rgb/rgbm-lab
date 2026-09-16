from __future__ import annotations

import argparse
import json
from dataclasses import asdict
from pathlib import Path

from .calibration import confidence_calibration_report
from .edge_cases import seed_edge_cases
from .features import FlowWindow, absorption_score, sell_efficiency
from .forced_flow import ForcedFlowInput, estimate_rebalance
from .inference import infer
from .integrity import integrity_check
from .normalization import infer_with_provenance
from .schema import init_db
from .short_reconstruction import TimedSignal, reconstruct_short_state


def cmd_init(args: argparse.Namespace) -> None:
    db = init_db(args.db)
    seed_edge_cases(db)
    print(json.dumps({"db": str(args.db), "status": "initialized", "model": "v0.01-r9"}, ensure_ascii=False))


def cmd_flow(args: argparse.Namespace) -> None:
    w = FlowWindow(args.price_start, args.price_end, args.program_start, args.program_end, args.volume, args.minutes)
    print(json.dumps({
        "sell_efficiency_krw_per_1k": sell_efficiency(w),
        "absorption_score": absorption_score(w),
    }, ensure_ascii=False, indent=2))


def _result_json(r) -> dict:
    return {
        "ranking": r.ranking,
        "scores": r.scores,
        "contradictions": r.contradictions,
        "evidence_mass": r.evidence_mass,
        "status": r.status,
        "calibrated": r.calibrated,
    }


def cmd_infer(args: argparse.Namespace) -> None:
    payload = json.loads(Path(args.features).read_text(encoding="utf-8"))
    if not isinstance(payload, dict) or not isinstance(payload.get("values"), dict):
        raise SystemExit("research-grade infer expects JSON: {values:{...}, normalization_versions:{...}}")
    versions = payload.get("normalization_versions", {})
    if not isinstance(versions, dict):
        raise SystemExit("normalization_versions must be an object")
    db = init_db(args.db)
    r = infer_with_provenance(db, payload["values"], versions, model_version="v0.01-r9")
    output = _result_json(r)
    output["research_grade"] = True
    print(json.dumps(output, ensure_ascii=False, indent=2))


def cmd_infer_unsafe(args: argparse.Namespace) -> None:
    features = json.loads(Path(args.features).read_text(encoding="utf-8"))
    r = infer(features)
    output = _result_json(r)
    output["research_grade"] = False
    output["warning"] = "unsafe exploratory path: no normalization provenance is enforced"
    print(json.dumps(output, ensure_ascii=False, indent=2))


def cmd_integrity(args: argparse.Namespace) -> None:
    db = init_db(args.db)
    r = integrity_check(db)
    output = {
        "passed": r.passed,
        "fatal_count": r.fatal_count,
        "checked_predictions": r.checked_predictions,
        "checked_deterministic_outcomes": r.checked_deterministic_outcomes,
        "checked_inference_runs": r.checked_inference_runs,
        "checked_forced_flow_runs": r.checked_forced_flow_runs,
        "violations": [asdict(v) for v in r.violations],
    }
    print(json.dumps(output, ensure_ascii=False, indent=2))
    if not r.passed:
        raise SystemExit(2)


def cmd_calibration(args: argparse.Namespace) -> None:
    db = init_db(args.db)
    r = confidence_calibration_report(db, minimum_samples=args.minimum_samples, n_bins=args.bins)
    print(json.dumps(asdict(r), ensure_ascii=False, indent=2))


def cmd_forced_flow(args: argparse.Namespace) -> None:
    r = estimate_rebalance(ForcedFlowInput(
        aum_krw=args.aum,
        old_weight=args.old_weight,
        new_weight=args.new_weight,
        reference_price_krw=args.price,
        tracking_fraction_low=args.tracking_low,
        tracking_fraction_high=args.tracking_high,
        aum_uncertainty_pct=args.aum_uncertainty,
        adv_shares=args.adv,
    ))
    print(json.dumps(asdict(r), ensure_ascii=False, indent=2))


def cmd_short_state(args: argparse.Namespace) -> None:
    payload = json.loads(Path(args.signals).read_text(encoding="utf-8"))
    signals = {
        name: TimedSignal(
            value_z=float(spec["value_z"]),
            age_days=float(spec["age_days"]),
            half_life_days=float(spec["half_life_days"]),
        )
        for name, spec in payload.items()
    }
    r = reconstruct_short_state(signals)
    print(json.dumps(asdict(r), ensure_ascii=False, indent=2))


def main() -> None:
    p = argparse.ArgumentParser(prog="hyundai-edge")
    sp = p.add_subparsers(required=True)

    s = sp.add_parser("init-db")
    s.add_argument("db", type=Path)
    s.set_defaults(func=cmd_init)

    s = sp.add_parser("flow-window")
    s.add_argument("--price-start", type=float, required=True)
    s.add_argument("--price-end", type=float, required=True)
    s.add_argument("--program-start", type=float)
    s.add_argument("--program-end", type=float)
    s.add_argument("--volume", type=float)
    s.add_argument("--minutes", type=float)
    s.set_defaults(func=cmd_flow)

    s = sp.add_parser("infer", help="research-grade provenance-aware inference")
    s.add_argument("db", type=Path)
    s.add_argument("features", type=Path)
    s.set_defaults(func=cmd_infer)

    s = sp.add_parser("infer-unsafe", help="exploratory inference without normalization provenance")
    s.add_argument("features", type=Path)
    s.set_defaults(func=cmd_infer_unsafe)

    s = sp.add_parser("integrity", help="fail if research artifacts violate provenance invariants")
    s.add_argument("db", type=Path)
    s.set_defaults(func=cmd_integrity)

    s = sp.add_parser("calibration", help="confidence reliability/Brier diagnostic; minimum sample gate enforced")
    s.add_argument("db", type=Path)
    s.add_argument("--minimum-samples", type=int, default=30)
    s.add_argument("--bins", type=int, default=5)
    s.set_defaults(func=cmd_calibration)

    s = sp.add_parser("forced-flow", help="estimate mechanical ETF/index rebalance constraint")
    s.add_argument("--aum", type=float, required=True)
    s.add_argument("--old-weight", type=float, required=True)
    s.add_argument("--new-weight", type=float, required=True)
    s.add_argument("--price", type=float, required=True)
    s.add_argument("--tracking-low", type=float, default=0.85)
    s.add_argument("--tracking-high", type=float, default=1.0)
    s.add_argument("--aum-uncertainty", type=float, default=0.05)
    s.add_argument("--adv", type=float)
    s.set_defaults(func=cmd_forced_flow)

    s = sp.add_parser("short-state", help="freshness-aware short inventory reconstruction")
    s.add_argument("signals", type=Path)
    s.set_defaults(func=cmd_short_state)

    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
