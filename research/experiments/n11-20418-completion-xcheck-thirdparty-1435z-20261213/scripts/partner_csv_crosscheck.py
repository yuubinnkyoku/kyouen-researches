#!/usr/bin/env python3
"""partner_csv_crosscheck.py -- upgrade 3 of the 7 class-20418 backward pins
from "1100z-kit-quoted constants" to "directly re-derived from in-repo
partner lane completion CSVs".

The partner CSVs are themselves dual-assembler byte-identity-verified
artifacts (owner-side kit + 0800z/0835z/0806z third-party xcheck closures).

Usage: partner_csv_crosscheck.py <20418-kit-dir> <20423-csv> <20417-csv> <19299-csv>
"""
import csv, sys

kit = sys.argv[1]
c20418 = {int(r['row']): r for r in csv.DictReader(open(kit + '/output/results-gate-20418.csv'))}
pcsvs = {
    6952: ('20423', {int(r['row']): r for r in csv.DictReader(open(sys.argv[2]))}),
    6894: ('20417', {int(r['row']): r for r in csv.DictReader(open(sys.argv[3]))}),
    6832: ('19299', {int(r['row']): r for r in csv.DictReader(open(sys.argv[4]))}),
}
PINS = [(8252, 6952), (8248, 6894), (8232, 6832)]
FIELDS = ['key', 'legal', 'verdict', 'nodes', 'third_verdict', 'third_nodes']

allok = True
for fresh, prow in PINS:
    fr = c20418[fresh]
    plabel, pr = pcsvs[prow][0], pcsvs[prow][1][prow]
    bad = [f for f in FIELDS if fr[f] != pr[f]]
    ok = not bad
    allok &= ok
    print(f"r{fresh}=r{prow} ({plabel} completion-kit CSV): {'ALL MATCH' if ok else 'MISMATCH ' + str(bad)}")
    print(f"  20418-side: key={fr['key']} legal={fr['legal']} verdict={fr['verdict']} nodes={fr['nodes']} third={fr['third_verdict']}@{fr['third_nodes']} (gate cap={fr['cap']}, third cap={fr['third_cap']})")
    print(f"  {plabel}-side: key={pr['key']} legal={pr['legal']} verdict={pr['verdict']} nodes={pr['nodes']} third={pr['third_verdict']}@{pr['third_nodes']} (gate cap={pr['cap']}, third cap={pr['third_cap']})")
    if fr['third_cap'] != pr['third_cap']:
        print(f"  note: third caps differ ({fr['third_cap']} vs {pr['third_cap']}) -- noderatio-v3 cross-cap determinism: fresh pair at 2x gate-resolving cap; result/nodes identical either way")
print(f"\nPARTNER-CSV CROSS-CHECK: {'3/3 ALL MATCH' if allok else 'MISMATCH'}")
sys.exit(0 if allok else 1)
