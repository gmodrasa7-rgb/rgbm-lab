from __future__ import annotations

import argparse
import json
from pathlib import Path

from .edge_cases import seed_edge_cases
from .features import FlowWindow, absorption_score, sell_efficiency
from .inference import infer
from .schema import init_db


def cmd_init(args: argparse.Namespace) -> None:
    db = init_db(args.db)
    seed_edge_cases(db)
    print(json.dumps({"db": str(args.db), "status": "initialized", "model": "v0.01-r3"}, ensure_ascii=False))


def cmd_flow(args: argparse.Namespace) -> None:
    w = FlowWindow(args.price_start, args.price_end, args.program_start, args.program_end, args.volume, args.minutes)
    print(json.dumps({
        "sell_efficiency_krw_per_1k": sell_efficiency(w),
        "absorption_score": absorption_score(w),
    }, ensure_ascii=False, indent=2))


def cmd_infer(args: argparse.Namespace) -> None:
    features = json.loads(Path(args.features).read_text(encoding="utf-8"))
    r = infer(features)
    print(json.dumps({
        "ranking": r.ranking,
        "scores": r.scores,
        "contradictions": r.contradictions,
        "evidence_mass": r.evidence_mass,
        "status": r.status,
        "calibrated": r.calibrated,
    }, ensure_ascii=False, indent=2))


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

    s = sp.add_parser("infer")
    s.add_argument("features", type=Path)
    s.set_defaults(func=cmd_infer)

    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
