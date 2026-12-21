"""Aggregate a sweep jsonl into progress/result JSON."""
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
from gq import verify_blocking, NP  # noqa

MAX_PAIRS = NP * (NP - 1) // 2


def analyze(path):
    recs = [json.loads(l) for l in Path(path).read_text(encoding="utf-8").splitlines() if l.strip()]
    counts = Counter(r["status"] for r in recs)
    resolved = [r for r in recs if r["status"] in ("SAT", "UNSAT")]
    unk = [r for r in recs if r["status"] == "UNKNOWN"]
    sats = [r for r in recs if r["status"] == "SAT"]
    bad = []
    for r in sats:
        C = set(r["witness"])
        ok, miss = verify_blocking(C)
        if not ok or len(C) > 28 or not set(r["pair"]) <= C:
            bad.append({"pair": r["pair"], "size": len(C), "blocking": ok, "miss": miss[:5]})
    conf = sorted(r["conflicts"] for r in recs if r.get("conflicts"))
    med = conf[len(conf) // 2] if conf else None
    secs = sum(r["sec"] for r in recs)
    return {
        "sweep_file": str(path),
        "pairs_in_file": len(recs),
        "pairs_possible": MAX_PAIRS,
        "coverage_frac": round(len(recs) / MAX_PAIRS, 6),
        "counts": dict(counts),
        "sat_witnesses": len(sats),
        "sat_witness_verification_failures": bad,
        "conflicts_median_unsat": med,
        "conflicts_max": conf[-1] if conf else None,
        "solve_seconds_sum": round(secs, 1),
        "resolved_pairs_sample": sorted(tuple(r["pair"]) for r in resolved)[:5],
    }, recs


if __name__ == "__main__":
    out = {}
    for p in sys.argv[1:]:
        res, _ = analyze(p)
        out[Path(p).name] = res
        print(json.dumps(res, indent=1))
    Path(HERE / "progress.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
