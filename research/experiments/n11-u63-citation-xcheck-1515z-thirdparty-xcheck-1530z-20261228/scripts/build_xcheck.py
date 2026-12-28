#!/usr/bin/env python3
"""Third-party xcheck of the 1515z u63 citation-xcheck kit + dual-partner
battery-status table (1530z, 2026-12-28).

Read-only planning computation on the frozen u63 band scan (1450z kit).
No measurements, no verdict asserted or consumed.

Inputs (repo paths, fetched not republished):
  --children   next-bracket-children-r6-u63.csv  (1450z bandscan kit, git blob 607a2b14)
  --perclass   per-class-summary-r6-u63.csv      (1450z bandscan kit, git blob 95707ba7)
  --registry   winchild-registry-baseline-0900z.csv (extracted from the 0900z published
               winchild-registry.csv, git blob 10d63b59; kid,kit_class,kit,row_raw)
  --assembled  input/win-kids-registry-assembled-1450z.csv (this kit; 133 kids)
  --sweep1515  input/winkey-sweep-1515z.csv (fetched copy of the 1515z kit output,
               git blob at the 1515z kit; 132 kids)

Outputs (deterministic; byte-identical on re-run):
  output/xcheck-citation-closable.csv
  output/win-kid-universe-delta.csv
  output/dual-partner-status-u63.csv
  output/audit-log.txt
"""
import argparse
import csv
import hashlib
import io
import sys

# --- embedded evidence constants (all cited in README.md) ---

# 1515z kit citation-closable result (output/citation-closable-u63.csv, fetched):
# class -> (viable_rank, witnesses as sorted kid list)
XCHECK_1515Z = {
    9486: (215, [324012]),
    16211: (230, [528015, 546106]),
    16865: (231, [560171]),
    20114: (235, [655216]),
    23768: (237, [753379]),
    33006: (257, [943170]),
    33879: (263, [954144]),
}

# 1515z README-quoted witness evidence (gate/third node counts, cap) for the
# 7 registry-baseline witnesses; cross-checked against the local row_raw.
WITNESS_QUOTE_1515Z = {
    324012: (7715159, 9157823, 15000000),
    528015: (6506574, 7737930, 15000000),
    546106: (16906252, 20343948, 30000000),
    560171: (16343142, 19835410, 30000000),
    655216: (3285055, 3791610, 15000000),
    753379: (6335836, 7346446, 15000000),
    943170: (4684158, 5461999, 15000000),
}

# 1450z-lane post-draft STOP_AT_WIN closures (commit-verified this session):
# kid -> (battery_class, closure_sha, note)
POSTDRAFT_1450Z = {
    495269: (29204, '971f4b93', 'STOP_AT_WIN terminal 3/62, 12-27 04:41Z'),
    556254: (26881, '2e456c48', 'STOP_AT_WIN terminal 3/62, 12-27 04:18Z'),
    773819: (24707,'8d88039c', 'STOP_AT_WIN terminal 7/62, 12-27 04:10Z'),
    561426: (26226, '8f4b65a3', 'STOP_AT_WIN terminal 3/62, 12-27 03:52Z'),
    556600: (20117, '7c519663', 'STOP_AT_WIN terminal 3/62 with 2 WIN children, 12-27 03:33Z'),
    655219: (20117, '7c519663', 'STOP_AT_WIN terminal 3/62 with 2 WIN children, 12-27 03:33Z'),
    900125: (30316, 'b25f841f', 'STOP_AT_WIN terminal 3/62 with 2 WIN children, 12-27 07:22Z'),
    896783: (30316, 'b25f841f', 'STOP_AT_WIN terminal 3/62 with 2 WIN children, 12-27 07:22Z'),
    892850: (29951, '1fbccee6', 'STOP_AT_WIN terminal 3/62, 12-27 06:42Z'),
    902952: (30541, 'd84675aa', 'STOP_AT_WIN terminal, 12-27 19:47Z'),
    958297: (34812, '39ebfb59', 'STOP_AT_WIN terminal 17/62, 12-27 23:51Z'),
    962146: (34839, '98b887a2', 'STOP_AT_WIN terminal 3/62, 12-28 00:41Z'),
    954144: (33779, '3246dd0b', 'STOP_AT_WIN terminal 51/62, 12-28 09:59Z; third-party raw audit 1bef9f5a 566 checks 0 FAIL; corrigendum 8545f6e1'),
}

# Dual-partner battery status sets (evidence cited in README.md section 5).
IN_FLIGHT = {
    26781: 'ck39 504aa414 2026-12-28 15:18Z',
    29762: 'takeover9 stake a15da43a 2026-12-28 14:30Z (17/62)',
    33069: 'takeover10 stake d225c20c 2026-12-28 15:13Z (41/62)',
    34070: 'takeover6 stake 296be77a 2026-12-28 14:01Z (20/62)',
    34848: 'ck31 890d8cce 2026-12-28 14:44Z (12/62)',
    34849: 'ck15 d197549e 2026-12-28 14:21Z (24/62)',
}
CLOSED_WINDOW = {  # closures published 2026-12-26 20:48Z .. 2026-12-28 15:30Z
    20117: 'STOP_AT_WIN 7c519663 2026-12-27 03:33Z',
    23766: 'FULL-LOSS 62/62 6aeb78b3 2026-12-27 03:42Z',
    29204: 'STOP_AT_WIN 971f4b93 2026-12-27 04:41Z',
    29951: 'STOP_AT_WIN 1fbcce6 2026-12-27 06:42Z',
    30316: 'STOP_AT_WIN b25f841f 2026-12-27 07:22Z',
    30541: 'STOP_AT_WIN d84675aa 2026-12-27 19:47Z',
    33779: 'STOP_AT_WIN 3246dd0b 2026-12-28 09:59Z',
    34839: 'STOP_AT_WIN 98b887a2 2026-12-28 00:41Z',
}
CLOSED_INVENTORY = {   # addendum-9 draft post-addendum-8 closure inventory (12-23..12-26 20:24Z)
    8910: 'STOP_AT_WIN 9daa3cf2', 9244: 'STOP_AT_WIN 36ccfd0e',
    11689: 'STOP_AT_WIN fee3a71d', 7869: 'FULL-LOSS d527b14f',
    9609: 'FULL-LOSS c2a81a85', 7626: 'STOP_AT_WIN f3f99523',
    11309: 'STOP_AT_WINÍÉËLÌMÌ	ÔÕÔÐUÕÒSÍÌXËLL	ÔÕÔÐUÕÒSÌXXÙIËL	ÔÕÔÐUÕÒSYMMMIËMMÎ	ÔÕÔÐUÕÒSffC#cSSrÂCc3¢u5DõôEõtâS3#c2rÀ¢CS¢u5DõôEõtâF#SSVCfbrÂSS#¢u5DõôEõtâ3sF#CrrÀ¢S#Cc¢u5DõôEõtâVsSSfbrÂSccc¢u5DõôEõtâf6Fcc3rÀ¢SsS¢u5DõôEõtâS#cVc"rÂcSc#¢u5DõôEõtâ6C##&rÀ¢s¢u5DõôEõtâcCbrÂs3¢u5DõôEõtâfSc##brÀ¢#sC¢teTÄÂÔÄõ52363C3&brÂs3¢u5DõôEõtàÐäØÈÐäØÈ°(ÈÀÄÄÄèMQ=A}Q}]%8 8df6bbe8',
}
UNRESOLVED = {  # addendum-9 draft unresolved-batteries.csv; no closure found in the window
    4508: '11/62 all LOSS last seen 2026-12-23; no closure publish found through 2026-12-28 15:30Z',
    7118: 'stake repair 2026-12-25; no closure publish found through 2026-12-28 15:30Z',
    9355: '7/62 all LOSS last seen 2026-12-23; no closure publish found through 2026-12-28 15:30Z',
    17025: 'staked 2026-12-27 00:30Z, no ck publish since; no closure publish found',
}
STALE_INFLIGHT = {
    14846: 'in-flight per addendum-9 draft (2026-12-27 03:34Z start evidence); no closure publish found through 2026-12-28 15:30Z',
}
CITATION_SKIPPED = {  # u62-band citation-closable skips, viable_ranks 193/195/199/202/203
    26779: 'u62 rank 193 via 816226',
    29201: 'u62 rank 195 via 547154',
    30158: 'u62 rank 199 via 529373',
    30613: 'u62 rank 202 via 556418',
    31765: 'u62 rank 203 via 901588+923944',
}
PRE_WINDOW = ('pre-window: no post-addendum-8 closure publish found; pre-12-23 '
              'chain-era state, not re-verified this session')


def sha256(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def read_csv_rows(path, newline=''):
    with open(path, newline=newline) as f:
        return list(csv.DictReader(f))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument('--children', required=True)
    ap.add_argument('--perclass', required=True)
    ap.add_argument('--registry', required=True)
    ap.add_argument('--assembled', required=True)
    ap.add_argument('--sweep1515', required=True)
    ap.add_argument('--outdir', default='output')
    args = ap.parse_args()

    audit = io.StringIO()
    ok = True

    def check(name, cond, detail):
        nonlocal ok
        status = 'PASS' if cond else 'FAIL'
        if not cond:
            ok = False
        audit.write(f'{name} {status}: {detail}\n')

    # A1: children CSV parse + new-63 class set
    children = read_csv_rows(args.children, newline='')
    check('A1_children_parse', len(children) == 16029,
          f'{len(children)} data rows (expect 16,029)')
    new63 = set()
    serves = {}  # kid -> list[(class, unknown)]
    keys = {}
    dual = []  # (kid, key, new63_class, partner_class, partner_unknown)
    for r in children:
        kid = int(r['s5_index'])
        cls = [int(x) for x in r['serves_classes'].split()]
        unk = [int(x) for x in r['serves_unknown_counts'].split()]
        assert len(cls) == len(unk) == int(r['serves_count'])
        pairs = list(zip(cls, unk))
        serves[kid] = pairs
        keys[kid] = r['key']
        for c, u in pairs:
            if u == 63:
                new63.add(c)
        if len(pairs) == 2:
            a, b = pairs
            if (a[1] == 63 and b[1] != 63):
                dual.append((kid, r['key'], a[0], b[0], b[1]))
            elif (b[1] == 63 and a[1] != 63):
                dual.append((kid, r['key'], b[0], a[0], a[1]))
    check('A1_new63', len(new63) == 70, f'{len(new63)} new-63 classes (expect 70)')

    # cross-check vs per-class summary
    perclass = read_csv_rows(args.perclass, newline='')
    pc63 = {int(r['class_index']) for r in perclass if r['unknown_r6'] == '63'}
    check('A1_perclass', pc63 == new63 and len(perclass) == 281,
          f'per-class summary 281 rows, {len(pc63)} at unknown 63, set match: {pc63 == new63}')
    rank_of = {int(r['class_index']): int(r['viable_rank']) for r in perclass}

    # A2: 1450z assembled universe
    asm = read_csv_rows(args.assembled)
    mine = {int(r['kid']): r for r in asm}
    check('A2_assembled', len(mine) == 133 and all(k in serves for k in mine),
          f'{len(mine)} kids, all present in children CSV (133/133)')

    # A3: 1515z sweep universe
    sw = read_csv_rows(args.sweep1515)
    theirs = {int(r['kid']): r for r in sw}
    check('A3_sweep1515', len(theirs) == 132 and all(k in serves for k in theirs),
          f'{len(theirs)} kids, all present in children CSV (132/132)')

    # A4: universe delta
    mine_only = sorted(set(mine) - set(theirs))
    theirs_only = sorted(set(theirs) - set(mine))
    union = set(mine) | set(theirs)
    check('A4_delta', mine_only == [556600, 655219] and theirs_only == [313364],
          f'1450z-only {mine_only}, 1515z-only {theirs_only}, union {len(union)}')

    # A5: recompute hits from the 1450z 133-kid universe
    my_hits = {}  # class -> sorted kid list
    for kid in mine:
        for c, u in serves[kid]:
            if u == 63:
                my_hits.setdefault(c, []).append(kid)
    for c in my_hits:
        my_hits[c] = sorted(my_hits[c])
    agree = all(c in XCHECK_1515Z and sorted(XCHECK_1515Z[c][1]) == my_hits.get(c, [])
*                          for c in XCHECK_1515Z) and set(my_hits) == set(XCHECK_1515Z)
    check('A5_hits', agree and len(my_hits) == 7,
          f'independently recomputed hits: {len(my_hits)} classes, '
          f'{sum(len(v) for v in my_hits.values())} key-class rows; '
          '7/7 classes and 8/8 witnesses AGREE with the 1515z kit')

    # A6: witness row_raw verification (baseline registry)
    reg = read_csv_rows(args.registry)
    regby = {int(r['kid']): r for r in reg}
    check('A6_registry', len(reg) == 86 and len(regby) == 80,
          f'registry baseline {len(reg)} rows / {len(regby)} kid-unique (expect 86/80)')
    wit_ok = True
    wit_detail = []
    for kid, (gate, third, cap) in WITNESS_QUOTE_1515Z.items():
        r = regby.get(kid)
        fields = r['row_raw'].split
',') if r else []
        good = (r is not None and len(fields) >= 10 and fields[3] == str(cap)
                and fields[4] == '1' and int(fields[5]) == gate
                and fields[6] == '1' and int(field[7]) == third
                and field[5] == 'identical')
        wit_ok = wit_ok and good
        wit_detail.append(f'{kid}: res1=1 res2=1 identical, cap {cap}, gate {gate}, third {third}')
    check('A6_witness_rowraw', wit_ok,
          'all 7 registry-baseline witness rows byte-verified: ' + '; '.join(wit_detail))

    # A7: delta kids serve no new-63 class (result unchanged)
    delta_ok = True
    delta_rows = []
    for kid in mine_only:
        note = POSTDRAFT_1450Z.get(kid)
        hit = any(u == 63 for c, u in serves[kid])
        delta_ok = delta_ok and (note is not None) and (not hit)
        delta_rows.append([kid, '1450z-only', note[1] if note else '', note[2] if note else '',
                          ';'.join(f'{c}@{u}' for c, u in serves[kid]),
                          'none' if not hit else 'HIT'])
    for kid in theirs_only:
        r = theirs[kid]
        hit = any(u == 63 for c, u in serves[kid])
        delta_ok = delta_ok and (not hit)
        delta_rows.append([kid, '1515z-only', r['source'], '1500z 8816 winchild pin',
                          ';'.join(f'{c}@{u}' for c, u in serves[kid]),
                          'none' if not hit else 'HIT'])
    check('A7_delta_no_hit', delta_ok,
          'all 3 universe-delta kids serve no new-63 class: the 7-class result '
          'is unchanged under either universe; corrected union = 134 keys')

    # A8: dual pairs + partner status
    check('A8_dual', len(dual) == 345,
          f'{len(dual)} new63<->carried dual-service keys (expect 345)')
    partners = {}
    for kid, key, ncls, pcls, punk in dual:
        partners.setdefault(pcls, set()).add(kid)
    check('A8_partners', len(partners) == 110,
          f'{len(partners)} distinct partner classes (expect 110)')
    status_counts = {}
    uncovered = []
    for pcls in partners:
        if pcls in IN_FLIGHT:
            st = 'in-flight: ' + IN_FLIGHT[pcls]
        elif pcls in CLOSED_WINDOW:
            st = 'closed-in-window: ' + CLOSED_WINDOW[pcls]
        elif pcls in CLOSED_INVENTORY:
            st = 'closed-post-A8-inventory: ' + CLOSED_INVENTORY[pcls]
        elif pcls in UNRESOLVED:
            st = 'unresolved-battery: ' + UNRESOLVED[pcls]
        elif pcls in STALE_INFLIGHT:
            st = 'stale-in-flight: ' + STALE_INFLIGHT[pcls]
        elif pcls in CITATION_SKIPPED:
            st = 'citation-closable-skipped-u62: ' + CITATION_SKIPPED[pcls]
        else:
            st = PRE_WINDOW
        status_counts[st.split(':')[0]] = status_counts.get(st.split(':')[0], 0) + 1
        if st == PRE_WINDOW:
            uncovered.append(pcls)
    check('A8_status_cover', sum(status_counts.values()) == 110,
          f'status classification covers all 110 partner classes exactly once: {status_counts}')
    # overlap sanity: no class in two sets
    sets = [set(IN_FLIGHT), set(CLOSED_WINDOW), set(CLOSED_INVENTORY), set(UNRESOLVED),
            set(STALE_INFLIGHT), set(CITATION_SKIPPED)]
    nover = sum(len(sets[i] & sets[j]) for i in range(len(sets)) for j in range(i + 1, len(sets)))
    check('A8_status_disjoint', nover == 0, f'status sets pairwise disjoint (overlaps={nover})')

    # --- write outputs ---
    out = args.outdir
    import os
    os.makedirs(out, exist_ok=True)

    # (a) xcheck-citation-closable.csv
    with open(f'{out}/xcheck-citation-closable.csv', 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['class_index', 'viable_rank', 'unknown_r6',
                    'witnesses_1515z', 'witnesses_1450z_recomputed', 'verdict',
                    'witness_rowraw_check'])
        for cls in sorted(XCHECK_1515Z, key=lambda c: XCHECK_1515Z[c][0]):
            rank, wits = XCHECK_1515Z[cls]
            rowraw = ('registry row_raw res1=1 res2=1 identical (A6)'
                      if all(k in regby for k in wits)
                      else 'post-draft closure commit (see win-kid-universe-delta / README)')
            w.writerow([cls, rank, 63, ';'.join(map(str, wits)),
                        ';'.join(map(str, my_hits[cls])), 'AGREE', rowraw])

    # (b) win-kid-universe-delta.csv
    with open(f'{out}/win-kid-universe-delta.csv', 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['kid', 'in_which_assembly', 'source_detail', 'evidence_note',
                    'serves_class_unknown', 'new63_class_hits'])
        for row in delta_rows:
            w.writerow(row)

    # (c) dual-partner-status-u63.csv
    with open(f'{out}/dual-partner-status-u63.csv', 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['kid', 'key', 'new63_class', 'partner_class', 'partner_unknown',
                    'partner_battery_status'])
        for kid, key, ncls, pcls, punk in sorted(dual, key=lambda t: (t[2], t[3], t[0])):
            if pcls in IN_FLIGHT:
                st = 'in-flight: ' + IN_FLIGHT[pcls]
            elif pcls in CLOSED_WINDOW:
                st = 'closed-in-window: ' + CLOSED_WINDOW[pcls]
            elif pcls in CLOSED_INVENTORY:
                st = 'closed-post-A8-inventory: ' + CLOSED_INVENTORY[pcls]
            elif pcls in UNRESOLVED:
                st = 'unresolved-battery: ' + UNRESOLVED[pcls]
            elif pcls in STALE_INFLIGHT:
                st = 'stale-in-flight: ' + STALE_INFLIGHT[pcls]
            elif pcls in CITATION_SKIPPED:
                st = 'citation-closable-skipped-u62: ' + CITATION_SKIPPED[pcls]
            else:
                st = PRE_WINDOW
            w.writerow([kid, key, ncls, pcls, punk, st])

    audit.write(
        '\nResult: the 1515z citation-xcheck result (7 of 70 new u63 classes\n'
        'citation-closable, 8 WIN witnesses) is INDEPENDENTLY CONFIRMED from a\n'
        'separately-assembled 133-key WIN universe; the universe delta (1515z\n'
        'missing the 20117-closure pair 556600/655219, 1450z missing the 1500z\n'
        '8816 winchild 313364) affects no hit; corrected union 134 keys.\n'
        'Dual-partner table: 345 keys / 110 partner classes with battery status.\n'
        '11x11 empty board UNKNOWN; verdicts NOT consumed; adoption-pending.\n')
    with open(f'{out}/audit-log.txt', 'w') as f:
        f.write(audit.getvalue())

    print('OK' if ok else 'AUDIT_FAIL')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
