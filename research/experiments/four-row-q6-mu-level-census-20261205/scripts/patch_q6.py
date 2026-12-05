# Rebuild script: q=6 census port from the published q=7 census scripts.
# Deterministic; safe to re-run after a sandbox reset.
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# ---------- Node: search_mu6_census.js ----------
s = open('search_mu7_census.js').read()
new_header = """// search_mu6_census.js — FULL CENSUS of mu-level maximal safe configurations
// for q=6 on the 4 x m board (m=6..15 at Sigma = mu(4,m) =
// 12,13,14,16,16,17,17,18,19,19).  Derived from the published
// search_mu7_census.js (four-row-q7-mu-level-census-20261205, K1677 census
// addition) with the search core unchanged except the q=6 levels:
//   * circle catalog threshold >= 6 board points (6- and 8-point circles;
//     the known q=6 census m=6..16 is 17,24,35,46,61,76,95,114,137,162,191,
//     re-derived from scratch in calib mode; 7-point circles do not occur,
//     machine-checked for m=6..16)
//   * circle-block condition |C n S| = 5 (NEED[id] = 5 - f)
//   * row cap 5 (6 horizontal collinear is the only line violation:
//     non-horizontal lines meet 4 horizontal rows in <= 4 < 6 points)
// Arrangement contract identical to the q=7 census: ALL tuples
// (a0,..,a3) with a_i in [0,5] summing to sigma; fix the TWO SMALLEST rows
// (ties by lower row index); a fixed row with < 5 stones demands circle
// blocks for all its empty cells; a free row with target < 5 gets a
// completion check at fill leaves; all-solutions semantics with per-pair
// dedup by placed mask.
//
// Published inputs used (not re-proved here):
//   * mu(4,m) values for q=6 (K1662/K1669/K1672..K1676): the census level
//     Sigma = mu(4,m) per m; levels < mu are excluded by the published
//     complete eliminations (not re-run here).
//   * E-characterization (L4, proved for general q in four-row-q6-q7-mu):
//     maximal safe <=> safe + every empty cell row-blocked (its row has
//     exactly 5 stones) or circle-blocked (a catalog circle through the
//     cell has exactly 5 stones).
//
// Modes:
//   node search_mu6_census.js calib
//   node search_mu6_census.js controlW <witnesses.jsonl>
//   node search_mu6_census.js census <m> <sigma>
//     env: PERM_FROM (default 0), PERM_TO (default all),
//          DUMP_SEARCHED=<prefix>, DUMP_WITNESS=<file>,
//          CAP_NODES (default 2e9), CAP_FILL (default 5e8)
"""
s = new_header + s[s.index("'use strict';"):]
s = s.replace("if (points.length >= 7) out.push({ mask, points });",
              "if (points.length >= 6) out.push({ mask, points });")
s = s.replace("function arrangementsQ7(sigma) {\n  const out = [];\n  for (let a0 = 0; a0 <= 6; a0++) for (let a1 = 0; a1 <= 6; a1++)\n    for (let a2 = 0; a2 <= 6; a2++) for (let a3 = 0; a3 <= 6; a3++) {",
              "function arrangementsQ6(sigma) {\n  const out = [];\n  for (let a0 = 0; a0 <= 5; a0++) for (let a1 = 0; a1 <= 5; a1++)\n    for (let a2 = 0; a2 <= 5; a2++) for (let a3 = 0; a3 <= 5; a3++) {")
s = s.replace("arrangementsQ7(sigma)", "arrangementsQ6(sigma)")
s = s.replace("for (let p = 0; p < 2; p++) if (targets[p] < 6) completion.push(p);",
              "for (let p = 0; p < 2; p++) if (targets[p] < 5) completion.push(p);")
s = s.replace("if (pc(mFix[p]) < 6)", "if (pc(mFix[p]) < 5)")
s = s.replace("NEED[id] = 6 - f;", "NEED[id] = 5 - f;")
old_calib = s[s.index("if (mode === 'calib') {"):s.index("if (mode === 'controlW') {")]
new_calib = """if (mode === 'calib') {
  // q=6 catalog census m=6..16: expect the published counts
  // 17,24,35,46,61,76,95,114,137,162,191 (6- and 8-point circles only;
  // 7-point circles do not occur, machine-checked here for m=6..16).
  const expect = { 6: 17, 7: 24, 8: 35, 9: 46, 10: 61, 11: 76, 12: 95, 13: 114, 14: 137, 15: 162, 16: 191 };
  let allOK = true;
  const out = [];
  for (let m = 6; m <= 16; m++) {
    const cat = buildCatalog(m, [0, 3], [1, 2]);
    const sizes = {};
    for (const c of cat.circles) sizes[c.points.length] = (sizes[c.points.length] || 0) + 1;
    const no7 = !sizes[7];
    const ok = cat.NC === expect[m] && no7;
    if (!ok) allOK = false;
    out.push({ m, circles: cat.NC, expect: expect[m], size_hist: sizes, no_7point: no7, ok });
  }
  out.push({ calib: allOK ? 'PASS' : 'FAIL' });
  console.log(JSON.stringify(out));
  process.exit(allOK ? 0 : 1);
}

"""
s = s.replace(old_calib, new_calib)
old_ctl = s[s.index("if (mode === 'controlK1177_10') {"):s.index("if (mode === 'census') {")]
new_ctl = """if (mode === 'controlPub15') {
  // Published q=6 m=15 19-stone witness (K1669/K1672 lineage):
  //   rows [0,1,4,6],[4,5,8,9,11],[2,3,6,11,12],[3,4,5,9,10]
  // arrangementOf([4,5,5,5]) fixes rows (0,1) = (4 stones, full):
  // demands come from row 0 only (11 empty cells); free rows (2,3)
  // targets (5,5), no completion.
  const m = 15;
  const W = [[0,1,4,6],[4,5,8,9,11],[2,3,6,11,12],[3,4,5,9,10]];
  const arr = arrangementOf(W.map(r => r.length));
  const cat = buildCatalog(m, arr.fix, arr.free);
  const mFix = [W[arr.fix[0]].reduce((a, x) => a | (1 << x), 0),
                W[arr.fix[1]].reduce((a, x) => a | (1 << x), 0)];
  const res = searchPair(mFix, cat, arr.targets, arr.completion, 20000000n, 2000000);
  console.log(JSON.stringify({ control: 'q6-m15-19stone-fix(0,1)-(4,full)', circles: cat.NC,
    search: { status: res.status, nodes: res.nodes, fillLeafs: res.fillLeafs, rows: res.rows || null } }, null, 1));
  process.exit(res.status === 'witness' ? 0 : 1);
}

"""
s = s.replace(old_ctl, new_ctl)
s = s.replace("witLines.push(JSON.stringify({ m, q: 7, size: sigma, profile, perm: pi, i, j, rows }));",
              "witLines.push(JSON.stringify({ m, q: 6, size: sigma, profile, perm: pi, i, j, rows }));")
s = s.replace("summary: 'mu7-mu-level-full-census', q: 7,", "summary: 'mu6-mu-level-full-census', q: 6,")
open('search_mu6_census.js', 'w').write(s)

# ---------- Python: census_stage2_q6.py ----------
s = open('census_stage2_q7.py').read()
hdr_new = """#!/usr/bin/env python3
# census_stage2_q6.py — INDEPENDENT Python ALL-SOLUTIONS re-census of the q=6
# mu-level maximal safe configurations (m=6..15 at Sigma = mu(4,m) =
# 12,13,14,16,16,17,17,18,19,19).  Derived from the published
# census_stage2.py (four-row-q7-mu-level-census-20261205) with the q=6
# levels: catalog threshold >= 6 board points, circle-block |C n S| = 5,
# row cap 5.  No code shared with the Node implementation.
#
#   census                       — catalog census m=6..16 (published counts
#                                  17,24,35,46,61,76,95,114,137,162,191)
#   controlW <witnesses.jsonl>   — re-find every published witness
#   geom <m> <witnesses.jsonl>   — independent geometry verification
#   fullperm <m> <sigma> <perm> [i_from] [i_to] — scan ALL pairs of the
#       arrangement, collect all solutions, compare EXACT set equality with
#       the Node census JSONL (out/census_m<m>_s<sigma>.jsonl restricted to
#       this perm and i-range).
#
"""
s = hdr_new + s[s.index('import sys'):]
s = s.replace("        if len(full) >= 7:\n            fam.add(full)", "        if len(full) >= 6:\n            fam.add(full)")
s = s.replace("    for a0 in range(7):\n        for a1 in range(7):\n            for a2 in range(7):\n                for a3 in range(7):",
              "    for a0 in range(6):\n        for a1 in range(6):\n            for a2 in range(6):\n                for a3 in range(6):")
s = s.replace('completion = [p for p in (0, 1) if targets[p] < 6]',
              'completion = [p for p in (0, 1) if targets[p] < 5]')
s = s.replace("            NEED[id] = 6 - f", "            NEED[id] = 5 - f")
s = s.replace("            if len(s) < 6:", "            if len(s) < 5:")
old_census = s[s.index('    if mode == "census":'):s.index('    if mode == "controlW":')]
new_census = """    if mode == "census":
        expect = {6: 17, 7: 24, 8: 35, 9: 46, 10: 61, 11: 76, 12: 95, 13: 114,
                  14: 137, 15: 162, 16: 191}
        ok_all = True
        for m in range(6, 17):
            cat = build_catalog(m)
            sizes = {}
            for c in cat:
                sizes[len(c)] = sizes.get(len(c), 0) + 1
            ok = len(cat) == expect[m] and sizes.get(7, 0) == 0
            print(json.dumps({"m": m, "circles": len(cat), "expect": expect[m],
                              "size_hist": sizes, "no_7point": sizes.get(7, 0) == 0, "ok": ok}))
            ok_all = ok_all and ok
        print(json.dumps({"census": "PASS" if ok_all else "FAIL"}))
        sys.exit(0 if ok_all else 1)
"""
s = s.replace(old_census, new_census)
s = s.replace('                assert max(prof) <= 6, f"row cap violated {w}"',
              '                assert max(prof) <= 5, f"row cap violated {w}"')
s = s.replace("                safe = all(len(c & S) <= 6 for c in fam) and all(len(L & S) <= 6 for L in linelist)",
              "                safe = all(len(c & S) <= 5 for c in fam) and all(len(L & S) <= 5 for L in linelist)")
s = s.replace("                    row_blocked = sum(1 for (x, y) in S if y == ey) == 6",
              "                    row_blocked = sum(1 for (x, y) in S if y == ey) == 5")
s = s.replace("                    circ_blocked = any(len(c & S) == 6 for c in fam if e in c)",
              "                    circ_blocked = any(len(c & S) == 5 for c in fam if e in c)")
s = s.replace('    assert eng.NC == m - 3, f"catalog mismatch: {eng.NC} != {m-3}"\n    if mode == "stage2":',
              '    EXPECT = {6: 17, 7: 24, 8: 35, 9: 46, 10: 61, 11: 76, 12: 95, 13: 114, 14: 137, 15: 162, 16: 191}\n    assert eng.NC == EXPECT[m], f"catalog mismatch: {eng.NC} != {EXPECT[m]}"\n    if mode == "stage2":')
s = s.replace('        assert eng.NC == m - 3, f"catalog mismatch: {eng.NC} != {m-3}"\n        n0 = len(eng.A0)',
              '        EXPECT = {6: 17, 7: 24, 8: 35, 9: 46, 10: 61, 11: 76, 12: 95, 13: 114, 14: 137, 15: 162, 16: 191}\n        assert eng.NC == EXPECT[m], f"catalog mismatch: {eng.NC} != {EXPECT[m]}"\n        n0 = len(eng.A0)')
s = s.replace('        node_fn = f"output/census_m{m}_s{sigma}.jsonl"',
              '        node_fn = f"out/census_m{m}_s{sigma}.jsonl"')
open('census_stage2_q6.py', 'w').write(s)
print("patched both")
