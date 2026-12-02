"""Aggregate every res_*.json produced by cpsat_tau.py into results.json + a table.

Also re-verifies every witness that a run produced, against a geometry rebuilt from
scratch (and, for q=7, against the sibling board file w37_board.txt).
"""
import glob
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from cpsat_tau import build, check_witness  # noqa: E402


def main():
    rows = []
    for f in sorted(glob.glob(str(HERE / "res_*.json"))):
        d = json.loads(Path(f).read_text(encoding="utf-8"))
        d["file"] = Path(f).name
        # independent re-verification of any witness
        if d.get("points"):
            d["reverify"] = check_witness(d["q"], d["points"])
        rows.append(d)

    # cross-check the rebuilt q=7 board against the sibling file
    ref = Path("research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt")
    board = {}
    if ref.exists():
        txt = ref.read_text().split("\n")
        ref_lines = sorted(tuple(int(t) for t in ln.split()) for ln in txt[1:] if ln.strip())
        _, lines, _ = build(7)
        board = {"ref": str(ref).replace("\\", "/"), "n_ref_lines": len(ref_lines),
                 "n_rebuilt_lines": len(lines), "identical": ref_lines == list(lines)}

    out = {"runs": rows, "board_crosscheck_q7": board}
    (HERE / "results.json").write_text(json.dumps(out, indent=1), encoding="utf-8")

    hdr = ("q", "k", "variant", "status", "obj", "bound", "sec", "conflicts", "branches", "witness")
    print("%-3s %-4s %-9s %-11s %-5s %-6s %-8s %-10s %-9s %s" % hdr)
    for r in sorted(rows, key=lambda r: (r["q"], r["k"], r["variant"])):
        w = ""
        if r.get("points"):
            rv = r.get("reverify") or r.get("witness_check") or {}
            w = "size=%s blocking=%s maxload=%s" % (rv.get("size"), rv.get("blocking"),
                                                    rv.get("max_line_load"))
        print("%-3s %-4s %-9s %-11s %-5s %-6s %-8s %-10s %-9s %s" % (
            r["q"], r["k"], r["variant"], r["status"], r["objective"], r["best_bound"],
            r["seconds"], r["conflicts"], r["branches"], w))
    print("\nboard crosscheck q=7:", json.dumps(board))


if __name__ == "__main__":
    main()
