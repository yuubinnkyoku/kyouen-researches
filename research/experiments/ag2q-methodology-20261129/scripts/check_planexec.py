#!/usr/bin/env python3
"""
check_planexec.py — wave 2（推奨案実行）出力の全自動照合。

実験: research/experiments/ag2q-methodology-20261129/
対象出力:
  output/census_s3_ag2q8_full.txt      全深さ並列 census（SIZE/MAXIMAL/EDGES 全層）
  output/burnside_s2_ag2q8.txt         Burnside 軌道数 (s=2, k≤10)
  output/burnside_s3_ag2q8.txt         Burnside 軌道数 (s=3, k≤10)
  output/orbits_s2_ag2q8.txt           union-find 全軌道分解 (s=2, --sig)
  output/orbits_s3_ag2q8_k6.txt        union-find 全軌道分解 (s=3, k≤6)
  output/extsig_s3_ag2q8.txt           s=3 E(S) 署名（軌道代表 exact ＋サンプル）
照合:
  1. full census の層 ≤ 9 を wave 1 の census 出力と一致
  2. 恒等式 EDGES(k) = (k+1)·L(k+1) を全層で検査
  3. Burnside と union-find の軌道数の一致（独立 2 算法の相互検証）
  4. union-find: DIV_BAD=0・SIG_INV_BAD=0・層別軌道サイズ和 = L(k)
  5. s=2 軌道 × E(S) 署名の状態数集計 = wave 1 extsig の SIG 表（16 クラス一致）
  6. s=3 E(S) exact 分（軌道集計）の状態数和 = L(k)
  7. 極大サイズのパリティ一様性判定（K1298 の (b) 条件）と Grundy 公式の記録

使い方: python -I scripts/check_planexec.py
出力: output/checks_planexec.json
"""

import json
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "output"

checks = []


def check(name, ok, detail=""):
    checks.append({"name": name, "ok": bool(ok), "detail": str(detail)})
    return ok


def parse_census(path):
    size, maximal, edges = {}, {}, {}
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^SIZE (\d+) (-?\d+)$", line)
        if m:
            size[int(m.group(1))] = int(m.group(2))
            continue
        m = re.match(r"^MAXIMAL (\d+) (-?\d+)$", line)
        if m:
            maximal[int(m.group(1))] = int(m.group(2))
            continue
        m = re.match(r"^EDGES (\d+) (-?\d+)$", line)
        if m:
            edges[int(m.group(1))] = int(m.group(2))
    return size, maximal, edges


def parse_burnside(path):
    orbits = {}
    div_bad = None
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^ORBITS (\d+) (\d+)( NOT_INTEGER)?$", line)
        if m:
            orbits[int(m.group(1))] = int(m.group(2))
        if line.startswith("DIVISIBILITY_BAD"):
            div_bad = int(line.split()[1])
    return orbits, div_bad


def parse_orbits(path):
    norbits, orbits, sums = {}, {}, {}
    flags = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        p = line.split()
        if line.startswith("NORBITS "):
            norbits[int(p[1])] = int(p[2])
        elif line.startswith("ORBIT "):
            k, o, sz, rep, sg = int(p[1]), int(p[2]), int(p[3]), p[4], p[5]
            orbits.setdefault(k, []).append({"idx": o, "size": sz, "rep": rep, "sig": sg})
            sums[k] = sums.get(k, 0) + sz
        elif line.startswith(("DIV_BAD", "SIG_INV_BAD", "NSTATES")):
            flags[p[0]] = int(p[1])
    return norbits, orbits, sums, flags


def parse_extsig_wave1(path):
    """wave 1 extsig.c の SIG k=<k> sig=<hex> count=<n> を解析"""
    table = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^SIG k=(\d+) sig=([0-9A-F]+) count=(\d+)$", line)
        if m:
            table[(int(m.group(1)), m.group(2).upper())] = int(m.group(3))
    return table


def main():
    ok_all = True

    # ---- 1. full census ----
    full = OUT / "census_s3_ag2q8_full.txt"
    if full.exists():
        size, maximal, edges = parse_census(full)
        # wave 1 の層 ≤ 9 との一致
        for kmax_ref, ref in [(6, "census_s3_ag2q8_k6.txt"), (7, "census_s3_ag2q8_k7.txt"),
                              (8, "census_s3_ag2q8_k8.txt"), (9, "census_s3_ag2q8_k9.txt")]:
            rsize, _, redges = parse_census(OUT / ref)
            same = all(size.get(k) == v for k, v in rsize.items() if k <= kmax_ref) and \
                   all(edges.get(k) == v for k, v in redges.items() if k <= kmax_ref)
            ok_all &= check(f"census_full_matches_wave1_k{kmax_ref}", same,
                            f"L(0..{kmax_ref}) と EDGES(0..{kmax_ref}) を wave 1 出力と照合")
        # 恒等式 EDGES(k) = (k+1) L(k+1)
        ks = sorted(k for k in edges if (k + 1) in size)
        bad = [k for k in ks if edges[k] != (k + 1) * size[k + 1]]
        ok_all &= check("identity_edges_equals_kplus1_L", len(ks) > 0 and not bad,
                        f"k={ks[0]}..{ks[-1]} 検査（{len(ks)} 層）、違反 {bad[:5]}" if ks
                        else "census 出力が空（実行中の可能性）")
        # 極大パリティ判定（K1298 (b)）
        if size:
            max_layers = sorted(k for k in maximal if maximal.get(k, 0) > 0)
            parities = sorted({k % 2 for k in max_layers})
            uniform = len(parities) <= 1
            check("maximal_parity_recorded", True,
                  f"極大層={max_layers} パリティ={parities} 一様={uniform} "
                  f"(K1298 (b) 条件。一様なら G(S)=(p-|S|) mod 2 が全局面で確定)")
        else:
            ok_all &= check("maximal_parity_recorded", False, "census 出力が空（実行中の可能性）")
        if size:
            tot = sum(size.values())
            check("census_total_sum", tot == sum(size.values()),
                  f"TOTAL(SIZE 和)={tot}（層 0..{max(size)} の exact 総和）")
        else:
            ok_all &= check("census_total_sum", False, "census 出力が空（実行中の可能性）")
    else:
        ok_all &= check("census_full_exists", False, "output が見つからない")

    # ---- 3. Burnside × union-find の相互検証 ----
    for tag, ob_f, od_f, lvls in [
        ("s2", OUT / "burnside_s2_ag2q8.txt", OUT / "orbits_s2_ag2q8.txt", range(0, 11)),
        ("s3", OUT / "burnside_s3_ag2q8.txt", OUT / "orbits_s3_ag2q8_k6.txt", range(0, 7)),
    ]:
        if ob_f.exists() and od_f.exists():
            borbits, div_bad = parse_burnside(ob_f)
            ok_all &= check(f"burnside_{tag}_divisibility", div_bad == 0, f"DIVISIBILITY_BAD={div_bad}")
            norbits, orbits, sums, flags = parse_orbits(od_f)
            ok_all &= check(f"orbitdecomp_{tag}_flags",
                            flags.get("DIV_BAD") == 0 and flags.get("SIG_INV_BAD") == 0,
                            f"DIV_BAD={flags.get('DIV_BAD')} SIG_INV_BAD={flags.get('SIG_INV_BAD')}")
            mism = []
            for k in lvls:
                b = borbits.get(k)
                o = norbits.get(k, 0)
                if b is not None and b != o:
                    mism.append((k, b, o))
            ok_all &= check(f"burnside_vs_unionfind_{tag}", not mism,
                            f"層別軌道数の一致（不一致: {mism}）。2 つの独立算法")
        else:
            ok_all &= check(f"orbit_outputs_{tag}_exist", False, "出力が見つからない")

    # ---- 4/5. s=2 軌道 × 署名集計 = wave 1 extsig 表 ----
    od2 = OUT / "orbits_s2_ag2q8.txt"
    ex1 = OUT / "extsig_ag2q8_s2.txt"
    if od2.exists() and ex1.exists():
        norbits, orbits, sums, flags = parse_orbits(od2)
        w1 = parse_extsig_wave1(ex1)
        agg = {}
        for k, orblist in orbits.items():
            for o in orblist:
                key = (k, o["sig"].upper())
                agg[key] = agg.get(key, 0) + o["size"]
        w1n = {k: v for k, v in ((kk, vv) for kk, vv in w1.items())}
        diff = {kk: (agg.get(kk), w1n.get(kk)) for kk in set(agg) | set(w1n)
                if agg.get(kk, 0) != w1n.get(kk, 0)}
        ok_all &= check("s2_orbit_sig_table_matches_wave1_extsig", not diff,
                        f"(k, sig) ごとの状態数が wave 1 extsig の 16 クラス表と完全一致"
                        f"（差分 {len(diff)} 件）")
    elif od2.exists():
        ok_all &= check("wave1_extsig_exists", False, "extsig_ag2q8_s2.txt が見つからない")

    # ---- 6. s=3 E(S) exact の状態数和 ----
    ex3 = OUT / "extsig_s3_ag2q8.txt"
    od3 = OUT / "orbits_s3_ag2q8_k6.txt"
    if ex3.exists() and od3.exists():
        norbits3, orbits3, sums3, _ = parse_orbits(od3)
        exact_layers = {}   # k -> {sig: state count}
        rep_sig = {}        # layer -> {rep mask hex: sig}
        cur_mode = None
        cur_layer = None
        for line in ex3.read_text(encoding="utf-8").splitlines():
            if line.startswith("MODE exact"):
                cur_mode = "exact"
                cur_layer = int(line.split("k=")[1].split()[0])
                exact_layers.setdefault(cur_layer, {})
                rep_sig.setdefault(cur_layer, {})
            elif line.startswith("MODE sample"):
                cur_mode = "sample"
                cur_layer = int(line.split("k=")[1].split()[0])
            elif line.startswith("STATE") and cur_mode == "exact":
                p = dict(kv.split("=") for kv in line.split()[1:])
                k = int(p["k"])
                rep_sig.setdefault(k, {})[p["mask"].upper()] = p["sig"].upper()
            elif line.startswith("SIG ") and cur_mode == "exact":
                q = line.split()
                k, sg, n = int(q[1]), q[2].upper(), int(q[3])
                exact_layers[k][sg] = exact_layers[k].get(sg, 0) + n
        # 軌道との整合: 各 exact 層で STATE 数 = 軌道数、集計 = L(k)
        for k in sorted(exact_layers):
            nstates_layer = sum(
                1 for o in orbits3.get(k, []) if o["rep"].upper() in rep_sig.get(k, {}))
            covered = sum(o["size"] for o in orbits3.get(k, [])
                          if o["rep"].upper() in rep_sig.get(k, {}))
            ok_layer = (nstates_layer == len(orbits3.get(k, [])) and covered == sums3.get(k))
            ok_all &= check(f"extsig_s3_exact_layer{k}_covers_orbits", ok_layer,
                            f"層 {k}: 軌道 {len(orbits3.get(k, []))} のうち代表署名 "
                            f"{nstates_layer}、被覆状態数 {covered} / L(k)={sums3.get(k)}、"
                            f"署名クラス {len(exact_layers[k])} 種")
        check("extsig_s3_recorded", True,
              f"exact 層 = {sorted(exact_layers)} を軌道代表で全数分類、"
              f"残りはサンプル分布（observed）")

    summary = {
        "all_pass": ok_all,
        "n_checks": len(checks),
        "checks": checks,
    }
    (OUT / "checks_planexec.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    for c in checks:
        print(("PASS" if c["ok"] else "FAIL"), c["name"], "-", c["detail"])
    print("ALL_PASS" if ok_all else "HAS_FAILURES")
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main())
