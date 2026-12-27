#!/usr/bin/env python3
"""Pre-run controls for the unmodified independent enumerator in scratch.

Runs explicit indices in mode a20 (and the a24 positive control), saves raw
stdout/stderr, and compares each a20 control row against the tracked round23
final a20 certificate in every data field.
"""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
EXE = HERE / "indep_unmodified.exe"
GEOM = HERE / "geom.txt"
TRACKED = ROOT / "research/experiments/w37-partial-exhaustive-round23-20261227/progress_final.tsv"
IDXS_A20 = [0, 4, 7, 7890]
IDXS_A24 = [7890]


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def parse_leaves(s: str) -> dict:
    body = s[:-1] if s.endswith(",") else s
    if not body:
        return {}
    d = {}
    for kv in body.split(","):
        m = re.fullmatch(r"k(\d+):(\d+)", kv)
        assert m, kv
        d[int(m.group(1))] = int(m.group(2))
    return d


def parse_tracked(path: Path):
    raw = path.read_bytes()
    # The tracked round23 final certificate is pure CRLF (all 16,808 lines).
    assert raw.count(b"\r\n") == raw.count(b"\n") and raw.count(b"\r") == raw.count(b"\r\n")
    lines = raw.decode("ascii").splitlines()
    rows = {}
    for ln in lines[1:]:
        f = ln.split("\t")
        assert len(f) == 11, (len(f), ln[:100])
        rows[int(f[0])] = f
    return rows


def fmt_leaves(d: dict) -> str:
    return "".join(f"k{k}:{d[k]}," for k in sorted(d)) if d else ","


def main() -> int:
    tracked = parse_tracked(TRACKED)
    out = {}
    rc = 0
    for mode, idxs, tag in (("a20", IDXS_A20, "a20"), ("a24", IDXS_A24, "a24")):
        cmd = [str(EXE), str(GEOM), mode] + [str(i) for i in idxs]
        p = subprocess.run(cmd, cwd=str(HERE), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        tsv = HERE / f"controls_{tag}_unmodified.tsv"
        err = HERE / f"controls_{tag}_unmodified.err.log"
        tsv.write_bytes(p.stdout)
        err.write_bytes(p.stderr)
        text = p.stdout.decode("ascii")
        lines = text.splitlines()
        print(f"mode={mode} idxs={idxs} exit={p.returncode} stderr_bytes={len(p.stderr)} header={lines[0]!r}")
        assert p.returncode == 0 and len(p.stderr) == 0
        rows = {}
        for ln in lines[1:]:
            if not ln.startswith("ROW\t"):
                continue
            f = ln.split("\t")
            assert len(f) == 15, (len(f), ln[:120])
            rows[int(f[1])] = f
        details = []
        for idx in idxs:
            f = rows[idx]
            cross = f[3].split(",")
            leaves = parse_leaves(f[5])
            rec = dict(idx=idx, mode=f[2], crossers=cross, nodes=int(f[4]),
                       leaves_by_k={str(k): v for k, v in sorted(leaves.items())},
                       completionsTried=int(f[6]), Dleaves=int(f[7]),
                       invocations=int(f[8]), exactCalls=int(f[9]),
                       exactNodes=int(f[10]), found=int(f[11]),
                       recCallsAll=int(f[12]), recNodesAll=int(f[13]),
                       recSolutionsAll=int(f[14]))
            print(f"  {mode} idx={idx}: {rec}")
            if mode == "a20":
                t = tracked[idx]
                t_leaves = parse_leaves(t[4])
                fields = dict(
                    # ROW prints the 8 crosser ids without a trailing comma; the
                    # tracked TSV has a trailing comma.  Compare the integer lists.
                    crossers_equal=([int(x) for x in f[3].split(",")] == [int(x) for x in t[1].rstrip(",").split(",")]),
                    nodes_equal=(int(f[4]) == int(t[2])),
                    capped_zero=(int(t[3]) == 0),
                    leaves_equal=(leaves == t_leaves),
                    leaves_text_equal=(fmt_leaves(leaves) == t[4]),
                    tried_equal=(int(f[6]) == int(t[5])),
                    Dleaves_equal=(int(f[7]) == int(t[6])),
                    exactCalls_equal=(int(f[9]) == int(t[7])),
                    exactNodes_equal=(int(f[10]) == int(t[8])),
                    found_equal=(int(f[11]) == int(t[9])),
                    source=t[10],
                )
                rec["tracked_final_fields"] = t[:10]
                rec["compare_to_tracked_final"] = fields
                rec["all_data_fields_equal"] = all(v for k, v in fields.items() if k != "source")
                print(f"    vs tracked final: all_data_fields_equal={rec['all_data_fields_equal']} details={fields}")
                if not rec["all_data_fields_equal"]:
                    rc = 1
            details.append(rec)
        out[mode] = dict(exit=p.returncode, stderr_bytes=len(p.stderr),
                         stdout_sha256=sha256(tsv), rows=details)
    # Known positive control values from round23 REPORT section 6 / round26 control.
    c = out["a24"]["rows"][0]
    checks = dict(
        nodes=c["nodes"] == 45617,
        leaves=c["leaves_by_k"] == {"20": 4, "21": 14, "22": 47, "23": 75},
        tried=c["completionsTried"] == 140,
        Dleaves=c["Dleaves"] == 8593,
        exactCalls=c["exactCalls"] == 1,
        exactNodes=c["exactNodes"] == 16,
        found=c["found"] == 1,
        invocations=c["invocations"] == 75 + 8593,
    )
    out["a24_known_control_checks"] = checks
    out["all_ok"] = (rc == 0 and all(checks.values()))
    print("a24 known checks:", checks)
    print("all_ok:", out["all_ok"])
    (HERE / "controls_a20_round27.json").write_text(json.dumps(out, indent=1) + "\n")
    return 0 if out["all_ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
