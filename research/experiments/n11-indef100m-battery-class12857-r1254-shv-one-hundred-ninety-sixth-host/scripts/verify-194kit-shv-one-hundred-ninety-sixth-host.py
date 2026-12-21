#!/usr/bin/env python3
# Second-host verification of the 194th host kit:
#   research/experiments/n11-indef100m-battery-class12857-r1254-one-hundred-ninety-fourth-host/
# (exploratory 100M battery for r1254, the class-12857 segment's only fully-INDET row).
#
# This driver verifies the PUBLISHED KIT ONLY (mirror given as argv[1]).
# It does NOT re-run any search. It re-derives every measurement claim
# from the raw transcripts and cross-checks the upstream 12857 lane
# records (embedded pins from the 193rd host kit, live main at
# verification time).
#
# Epistemic state: measurement records only; verdicts NOT consumed; the
# row remains adoption-pending scratch; 11x11 empty board UNKNOWN.
#
# Usage: verify-194kit-shv-one-hundred-ninety-sixth-host.py <mirror-194-dir>
import hashlib, os, sys

FAILS = []
def gate(name, cond, detail=""):
    tag = "PASS" if cond else "FAIL"
    print(f"{tag} {name} {detail}")
    if not cond:
        FAILS.append(name)

def sha256(b): return hashlib.sha256(b).hexdigest()
def blob_sha1(b): return hashlib.sha1(b"blob %d\x00" % len(b) + b).hexdigest()

# ---- embedded pins: 194th kit mirror (fetched from main @ 40730291) ----
BLOB_PINS = {
 'MANIFEST-sha256': '54f57bbe6c290ad423e5411c54ef9d0929791659',
 'README.md': '09e475c1b789453c5fb31f782835985f30dc8e1b',
 'session-log.md': '295bdd092cb4ff0f17778e12752455c04bfc24b1',
 'input/k18.input.csv': '1e6565e17d35ea1642438febe8baa26c1d2f8a95',
 'input/r1254.input.csv': '50ef85124d2250490fb613f8880673f98b242f54',
 'output/battery100m.log': '8b5642579b5888442b5c0db510ac7e68294b9fe0',
 'output/lane12857-r1254-lines.txt': '0d6b51b8334812d5f16dfb4765c7ea86dfc9c62f',
 'output/results.md': '490d1520969db7f93061a3cd77109d3d4b34027f',
 'output/calibration/k18cal.pp1.out': 'de0ab257f845c0bc13221f86ccad78e20b8ae379',
 'output/calibration/k18cal.pp2.out': 'de0ab257f845c0bc13221f86ccad78e20b8ae379',
 'output/calibration/k18cal.third.txt': '7b0da28f18ae14d84c21a534a4ebdb0aa8d4785a',
 'output/gate/r1254.100000000.pp1.out': 'a6684e14b33b51aeaacdfe4b78e73dd8fe6551ae',
 'output/gate/r1254.100000000.pp2.out': 'df8630108db08b1a2afb2da39fb91fef4db9647e',
 'output/gate/r1254.100000000.pp3.out': '1572943e9d1f17473bc8902f00dc2388c5d8ce99',
 'output/gate/r1254.100000000.pp4.out': '01bd771caa271bba02ebb428a9055da5638d4ee2',
 'output/third/r1254.third.A.100000000': 'a46999566d832bd0c2a904a50fe55b710aa9bc2c',
 'output/third/r1254.third.B.100000000': '7c9899bae8f68fac06917da949c1e222a1d27489',
 'scripts/battery100m.sh': 'c02ab33de3101f0a5957e8f4fd6a0a225a7062e4',
}
MANIFEST_SELF_SHA256 = '20ae26725c48ed08a189a58bd4eb2af0ecad369dd22a13acfe32aa07107174f6'
BIN_SHA256 = '36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb'
THIRD_SHA256 = '08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998'
K18_GATE_FIELDS = '88,0,15000000,2,2794769'
K18_THIRD_PREFIX = 'third,k18cal,5,88,88,2,3206199,1825665'
GATE_FIELDS = '95,0,100000000,1,40839599'
GATE_WALLS = ['197', '181', '188', '186']
THIRD_A_WALL = '317.18'
THIRD_B_WALL = '323.87'
R1254_INPUT = 'target,0,5,1188950301626863648,0,95,0,0,0,0,0'
K18_INPUT = 'target,0,5,1152921504606848033,268435456,88,0,0,0,0,0'
# upstream 193rd host kit (class-12857 segment battery) live-main pins:
UPSTREAM_LANE_LINES = [
 '12:09:23 START r1254 key=1188950301626863648:0 legal=95',
 '12:11:31 r1254 15M 4/4 INDET -> 30M escalation',
 '12:15:55 r1254 30M 4/4 node-exact INDET (gate-indef-30m)',
 '12:18:12 r1254 third INDET at 30M',
]
UPSTREAM_CSV_ROW = '1254,1188950301626863648:0,95,30000000,0,30000000,None,None,None,None'
UPSTREAM_GATE_30M_REPLAY = 'replay,0,5,95,0,30000000,0,30000000'
UPSTREAM_THIRD_30M_PREFIX = 'third,1254,5,95,95,0,30000001'

def main():
    mirror = sys.argv[1] if len(sys.argv) > 1 else 'mirror-194'
    def rp(f): return os.path.join(mirror, f)
    def rd(f): return open(rp(f), 'rb').read()

    # 0.x layout + MANIFEST intake
    missing = [f for f in BLOB_PINS if not os.path.isfile(rp(f))]
    gate('0.1', not missing, f'mirror files present {len(BLOB_PINS)-len(missing)}/{len(BLOB_PINS)}' + (f' missing={missing}' if missing else ''))
    man_ok, man_bad = 0, []
    for line in rd('MANIFEST-sha256').decode().splitlines():
        line = line.strip()
        if not line: continue
        h, f = line.split(None, 1); f = f.strip()
        if sha256(rd(f)) == h: man_ok += 1
        else: man_bad.append(f)
    gate('0.2', man_ok == 17 and not man_bad, f'MANIFEST sha256 {man_ok}/17' + (f' bad={man_bad}' if man_bad else ''))
    gate('0.3', sha256(rd('MANIFEST-sha256')) == MANIFEST_SELF_SHA256, 'MANIFEST self sha256 pin')

    # 1.x mirror git blob pins
    blob_ok, blob_bad = 0, []
    for f, pin in BLOB_PINS.items():
        if blob_sha1(rd(f)) == pin: blob_ok += 1
        else: blob_bad.append(f)
    gate('1.1', blob_ok == 18 and not blob_bad, f'git blob sha1 {blob_ok}/18' + (f' bad={blob_bad}' if blob_bad else ''))

    # 2.x calibration
    c1 = rd('output/calibration/k18cal.pp1.out'); c2 = rd('output/calibration/k18cal.pp2.out')
    gate('2.1', c1 == c2, 'k18cal pp1==pp2 byte-identical')
    def replay_fields(data):
        for ln in data.decode().splitlines():
            if ln.startswith('replay,'): return ln.split(',')[3:8]
        return None
    f1, f2 = replay_fields(c1), replay_fields(c2)
    gate('2.2', f1 == K18_GATE_FIELDS.split(',') and f2 == K18_GATE_FIELDS.split(','),
         f'k18cal gate fields 4-8 = {",".join(f1 or [])} / {",".join(f2 or [])} (expect {K18_GATE_FIELDS} both)')
    tcal = rd('output/calibration/k18cal.third.txt').decode().strip()
    gate('2.3', tcal[:38] == K18_THIRD_PREFIX, f'k18cal third prefix exact (38 chars)')
    k18in = rd('input/k18.input.csv').decode().strip()
    gate('2.4', k18in == K18_INPUT and tcal.split(',')[9:11] == ['1152921504606848033', '268435456'],
         'k18cal keys == k18.input.csv')

    # 3.x gate battery (4 fresh-cold passes @100M)
    passes = {}
    wf_ok = True
    for i in (1, 2, 3, 4):
        d = rd(f'output/gate/r1254.100000000.pp{i}.out').decode()
        has_replay = any(ln.startswith('replay,') for ln in d.splitlines())
        has_done = '# replay_done' in d
        if not (has_replay and has_done): wf_ok = False
        passes[i] = replay_fields(d.encode())
    gate('3.1', wf_ok, 'gate transcripts well-formed (replay + replay_done, 4 passes)')
    exact = all(passes[i] == GATE_FIELDS.split(',') for i in (1, 2, 3, 4))
    gate('3.2', exact, f'gate node-exact 4/4 fields 4-8 = {GATE_FIELDS}')
    walls = []
    for i in (1, 2, 3, 4):
        d = rd(f'output/gate/r1254.100000000.pp{i}.out').decode()
        for ln in d.splitlines():
            if ln.startswith('replay,'): walls.append(ln.split(',')[8])
    gate('3.3', walls == GATE_WALLS, f'gate wallS = {walls} (distinct, excluded from exactness)')
    rinput = rd('input/r1254.input.csv').decode().strip()
    gate('3.4', rinput == R1254_INPUT, f'r1254.input.csv == {R1254_INPUT}')
    gate('3.5', passes[1] == ['95', '0', '100000000', '1', '40839599'] and 40839599 < 100000000,
         'gate resolution: result=1 at 40,839,599 nodes < 100M budget (not runlimit)')

    # 4.x third-impl A/B pair @100M
    ta = rd('output/third/r1254.third.A.100000000').decode().strip()
    tb = rd('output/third/r1254.third.B.100000000').decode().strip()
    def cut18(s):
        p = s.split(',')
        return ','.join(p[:8] + p[9:])
    gate('4.1', cut18(ta) == cut18(tb), 'third A/B node-identical on fields 1-8,10- (wallS excluded)')
    pa, pb = ta.split(','), tb.split(',')
    gate('4.2', pa[5] == '1' and pa[6] == '48950725' and pb[5] == '1' and pb[6] == '48950725',
         f'third result=1 nodes=48950725 (A={pa[5]},{pa[6]} B={pb[5]},{pb[6]})')
    gate('4.3', pa[8] == THIRD_A_WALL and pb[8] == THIRD_B_WALL and ta != tb,
         f'third wallS A={pa[8]} B={pb[8]} (differ, excluded)')
    gate('4.4', pa[11:15] == ['clean', 'quads=95670', 'ttOverwrites=44756421', 'memoPower=22']
         and pb[11:15] == ['clean', 'quads=95670', 'ttOverwrites=44756421', 'memoPower=22'],
         'third status clean + quads/ttOverwrites/memoPower pins (both)')

    # 5.x two-implementation agreement
    gate('5.1', passes[1][3] == pa[5] == '1', 'two-impl agreement: gate result=1 == third result=1')
    gate('5.2', pa[6] != passes[1][4], f'impl node counts differ as expected (gate {passes[1][4]} vs third {pa[6]}); agreement is on result only')

    # 6.x row identity + upstream 12857 lane records
    lane = rd('output/lane12857-r1254-lines.txt').decode().splitlines()
    lane_lines = [l for l in lane if l and not l.startswith('#')]
    gate('6.1', lane_lines == UPSTREAM_LANE_LINES,
         'upstream lane-log INDET lines == 193rd kit live-main pins (4 lines)')
    gate_pp1_full = ''
    for ln in rd('output/gate/r1254.100000000.pp1.out').decode().splitlines():
        if ln.startswith('replay,'): gate_pp1_full = ln
    gk = gate_pp1_full.split(',')[9:11]
    gate('6.2', pa[9:11] == ['1188950301626863648', '0'] and gk == ['1188950301626863648', '0'],
         'row key 1188950301626863648:0 consistent (input, gate, third)')

    # 7.x battery log consistency
    blog = rd('output/battery100m.log').decode()
    blines = [l for l in blog.splitlines() if l.strip()]
    starts = [l for l in blines if 'BATTERY100M_START' in l]
    gate('7.1', len(starts) == 3 and all('bin=36542394eb3f7ab0' in l and 'third=08ea958ff59c3234' in l for l in starts),
         f'battery log: {len(starts)} START lines (env-reset incident record), bin/third sha prefixes pinned on all')
    gate('7.2', any('k18cal OK gate[88,0,15000000,2,2794769] third-pair-prefix-ok' in l for l in blines),
         'battery log: k18cal OK line matches raw calibration')
    gate('7.3', any('r1254 100M 4/4 node-exact result=1 nodes=40839599' in l for l in blines),
         'battery log: gate line matches raw transcripts (result=1 nodes=40839599)')
    gate('7.4', any('r1254 third pair node-identical cap=100000000 result=1 nodes=48950725' in l for l in blines),
         'battery log: third line matches raw transcripts (result=1 nodes=48950725)')
    gate('7.5', any('BATTERY100M_DONE r1254' in l for l in blines) and blines[-1].strip().endswith('BATTERY100M_DONE r1254'),
         'battery log: BATTERY100M_DONE terminal')

    # 8.x results.md claims == re-derived
    res = rd('output/results.md').decode()
    gate('8.1', '| r1254 | 95,0,100000000,1,40839599 |' in res and '4/4 node-exact' in res,
         'results.md gate table == re-derived raw values')
    gate('8.2', '| r1254 | 1,48950725 | 317.18 / 323.87 |' in res,
         'results.md third table == re-derived raw values')
    gate('8.3', 'result=1 @ 40,839,599 nodes; third-impl result=1 @ 48,950,725' in res,
         'results.md two-impl section == raw node counts')

    # 9.x script + README static pins
    sh = rd('scripts/battery100m.sh').decode()
    gate('9.1', all(s in sh for s in ['LO=1188950301626863648', 'HI=0', 'LEGAL=95', 'CAP=100000000',
             K18_GATE_FIELDS, K18_THIRD_PREFIX, 'r${ROW}.done', 'replay_done', 'BATTERY100M_DONE']),
         'battery100m.sh static pins: row constants, k18cal expectations, resume guards')
    rdm = rd('README.md').decode()
    gate('9.2', BIN_SHA256 in rdm and THIRD_SHA256 in rdm
         and 'gate 4/4 node-exact result=1 at 40,839,599 nodes' in rdm
         and 'node-identical result=1 at 48,950,725 nodes' in rdm,
         'README pins: bin/third sha256 + results summary == re-derived')

    # 10.x own-kit MANIFEST intake (fixed-point; kit dir = parent of scripts/)
    kit_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    own_man = os.path.join(kit_dir, 'MANIFEST-sha256')
    if os.path.isfile(own_man):
        okc, badc = 0, []
        for line in open(own_man):
            line = line.strip()
            if not line: continue
            h, f = line.split(None, 1); f = f.strip()
            fp = os.path.join(kit_dir, f)
            if os.path.isfile(fp) and sha256(open(fp, 'rb').read()) == h: okc += 1
            else: badc.append(f)
        gate('10.1', okc >= 3 and not badc, f'own-kit MANIFEST intake {okc} entries' + (f' bad={badc}' if badc else ''))
    else:
        gate('10.1', False, 'own-kit MANIFEST-sha256 missing (bootstrap stage)')

    print(f'FAILURES: {len(FAILS)}')
    sys.exit(1 if FAILS else 0)

if __name__ == '__main__':
    main()
