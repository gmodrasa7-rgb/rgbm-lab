from __future__ import annotations
import argparse, json
from pathlib import Path
import pandas as pd
from .models import IntradaySnapshot, Level
from .intraday import analyze_snapshot
from .engine import analyze_daily


def _snapshot_from_json(path: str) -> IntradaySnapshot:
    raw=json.loads(Path(path).read_text(encoding="utf-8")); raw["levels"]=[Level(**x) for x in raw.get("levels",[])]; return IntradaySnapshot(**raw)


def main():
    p=argparse.ArgumentParser(prog="hmilab"); sp=p.add_subparsers(dest="cmd",required=True)
    a=sp.add_parser("analyze-snapshot"); a.add_argument("path")
    d=sp.add_parser("analyze-daily"); d.add_argument("path"); d.add_argument("--current-price",type=float)
    args=p.parse_args()
    out=analyze_snapshot(_snapshot_from_json(args.path)) if args.cmd=="analyze-snapshot" else analyze_daily(pd.read_csv(args.path),args.current_price)
    print(json.dumps(out,ensure_ascii=False,indent=2,default=str))

if __name__=="__main__": main()
