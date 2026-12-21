#!/usr/bin/env python3
# Third-host verification of the 186th host kit
#   research/experiments/n11-audit15-full-census-second-host-verification-one-hundred-eighty-sixth-host/
# (full-census second-host verification of the 176th closeout window structural
# audit 15). This is an SHV-of-SHV: the 186th kit is itself a second-host
# verification kit, so this driver re-verifies it on a third host and adds a
# fresh live re-derivation layer (the hook the 186th kit left).
#
# Layers:
#  [0] own kit layout + own MANIFEST intake + mirror layouts
#  [1] mirror pins: 186th kit (6 files) + 176th kit (6 files), sha256 + git blob sha1
#  [2] unmodified 186th driver runs: 3x rc=0 byte-identical == published capture
#  [3] third-host live re-derivation agreement: canonical digests vs the 186th
#      dataset pins (commits 59cae007..., census c4ce5a60...), field-exact
#      agreement 16/16 + 153/153, totals re-derived
#  [4] census transport integrity (bannerBlob == myBlob 153/153), status counts
#
# Offline and fail-closed. No measurement, no verdict consumption; the standard
# 11x11 empty board remains UNKNOWN.
#
# Usage: verify-audit15-full-census-shv-shv-one-hundred-ninety-ninth-host.py <mirror-186> <mirror-176>
import hashlib, json, os, subprocess, sys

FAILS = []
def gate(name, cond, detail=""):
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}")
    if not cond: FAILS.append(name)

def sha256(b): return hashlib.sha256(b).hexdigest()
def blob_sha1(b): return hashlib.sha1(b"blob %d\x00" % len(b) + b).hexdigest()

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

M186_BLOB = {
 'README.md': '8208a194edb942157d96bb043fe542984ddac8d1',
 'MANIFEST-sha256': 'd9b10a2bae14e33c0ae560740a428bb7329b88d6',
 'session-log.md': 'ba44f8e42e75c6906d6e74543e17ffc55ce02a03',
 'scripts/verify-audit15-full-census-second-host-one-hundred-eighty-sixth-host.py': 'a3ca2ae9133cb6912b31cfeb752bb45b8f5089c4',
 'output/audit15-sh-rederivation-data.json': 'a522a71723c8ec20e77419adb67dfcf8b410ae8e',
 'output/second-host-verification.txt': '86661fe41a6d59f15f24aa10644bc98489a49777',
}
M186_EXTRA_SHA = {
 'MANIFEST-sha256': 'bd425096aee9b40779cfa765d3af6833eb8fa57a6351823aa9310be8eebd32da',
 'session-log.md': 'b36aaf2da3b0b13400222c19fd9008cfab62bc4b34b3ddac351ca3b9124a9d47',
}
M176_BLOB = {
 'MANIFEST-sha256': '421df01cef6825ce97d7c227a84209489272fe7a',
 'README.md': '726afa672e6e4a286aebc81cdf8e5ec5804f3890',
 'session-log.md': 'bc31f3c8c60df1d07b944c39b041e828b8284fad',
 'scripts/closeout-window-structural-audit-15-one-hundred-seventy-sixth-host.py': 'e1b7ce3025bb37bdeaef33d9c2453938979ee4e6',
 'output/structural-audit.txt': '2af2ceecd66080ffb45f3bf50d0f8c7fa23aefc7',
 'output/window-audit-data-176.json': '6c91c37949b45e26bf3beaa6f49d4657c0569eaa',
}
M176_EXTRA_SHA = {'MANIFEST-sha256': '5856603238ba1a1f3c33dffae62fa3bddbe4c350654d7abe218aa6ffe43d87cd'}
COMMIT_DIGEST_PIN = '59cae0076258d12f065cacd84bbeef715fb7743346888921f343b36ada9ec9ea'
CENSUS_DIGEST_PIN = 'c4ce5a60da003106318e5155b6e0d807417a7f2f06862c8068cf56c1ac4b5a26'
TOTALS_PIN = {'commits': 16, 'paths': 153, 'additions': 4057, 'deletions': 10,
              'census_bytes': 269204, 'added': 150, 'modified': 3}
BOUNDARY = ('fe5ae07c49e788827b1b5d8d17f3a1d2bc71c730', '19129fa5053f3bf73befabc32fe0d6b740aa9d0c')

def canon(o): return json.dumps(o, sort_keys=True, separators=(",", ":"))

def main():
    m186 = sys.argv[1] if len(sys.argv) > 1 else 'mirror-186'
    m176 = sys.argv[2] if len(sys.argv) > 2 else 'mirror-176'
    def rd(base, f): return open(os.path.join(base, f), 'rb').read()

    # 0.x own kit + mirror layouts
    own_files = ['README.md', 'MANIFEST-sha256', 'scripts/' + os.path.basename(__file__),
                 'output/third-host-rederivation-data.json']
    gate('0.1', all(os.path.isfile(os.path.join(KIT, f)) for f in own_files), 'own kit layout')
    man = os.path.join(KIT, 'MANIFEST-sha256')
    okc, badc = 0, []
    if os.path.isfile(man):
        for line in open(man):
            line = line.strip()
            if not line: continue
            h, f = line.split(None, 1); f = f.strip()
            fp = os.path.join(KIT, f)
            if os.path.isfile(fp) and sha256(open(fp, 'rb').read()) == h: okc += 1
            else: badc.append(f)
    gate('0.2', okc >= 4 and not badc, f'own MANIFEST intake {okc} entries' + (f' bad={badc}' if badc else ''))
    gate('0.3', all(os.path.isfile(os.path.join(m186, f)) for f in M186_BLOB), 'mirror-186 layout (6 files)')
    gate('0.4', all(os.path.isfile(os.path.join(m176, f)) for f in M176_BLOB), 'mirror-176 layout (6 files)')

    # 1.x mirror pins
    ok, bad = 0, []
    for line in rd(m186, 'MANIFEST-sha256').decode().splitlines():
        line = line.strip()
        if not line: continue
        h, f = line.split(None, 1); f = f.strip()
        if sha256(rd(m186, f)) == h: ok += 1
        else: bad.append(f)
    gate('1.1', ok == 4 and not bad, f'mirror-186 MANIFEST 4/4' + (f' bad={bad}' if bad else ''))
    ok2 = all(sha256(rd(m186, f)) == h for f, h in M186_EXTRA_SHA.items())
    gate('1.2', ok2, 'mirror-186 extra sha256 pins (MANIFEST self, session-log)')
    ob, bb = 0, []
    for f, p in M186_BLOB.items():
        if blob_sha1(rd(m186, f)) == p: ob += 1
        else: bb.append(f)
    gate('1.3', ob == 6 and not bb, f'mirror-186 git blob sha1 6/6' + (f' bad={bb}' if bb else ''))
    ok, bad = 0, []
    for line in rd(m176, 'MANIFEST-sha256').decode().splitlines():
        line = line.strip()
        if not line: continue
        h, f = line.split(None, 1); f = f.strip()
        if sha256(rd(m176, f)) == h: ok += 1
        else: bad.append(f)
    gate('1.4', ok == 5 and not bad, f'mirror-176 MANIFEST 5/5' + (f' bad={bad}' if bad else ''))
    gate('1.5', all(sha256(rd(m176, f)) == h for f, h in M176_EXTRA_SHA.items()), 'mirror-176 MANIFEST self sha256 pin')
    ob, bb = 0, []
    for f, p in M176_BLOB.items():
        if blob_sha1(rd(m176, f)) == p: ob += 1
        else: bb.append(f)
    gate('1.6', ob == 6 and not bb, f'mirror-176 git blob sha1 6/6' + (f' bad={bb}' if bb else ''))

    # 2.x unmodified 186th driver runs
    drv = os.path.join(m186, 'scripts', 'verify-audit15-full-census-second-host-one-hundred-eighty-sixth-host.py')
    outs, rcs = [], []
    for _ in range(3):
        r = subprocess.run([sys.executable, drv, m176], capture_output=True, text=True)
        outs.append(r.stdout); rcs.append(r.returncode)
    gate('2.1', rcs == [0, 0, 0], f'186th driver 3 runs rc=0 ({rcs})')
    gate('2.2', outs[0] == outs[1] == outs[2], '3 runs byte-identical')
    pub = rd(m186, 'output/second-host-verification.txt').decode()
    gate('2.3', outs[0] == pub, 'output == published 186th capture (byte-identical)')
    lines = outs[0].splitlines()
    gate('2.4', 'summary: ALL GATES PASS' in outs[0] and sum(1 for l in lines if '] PASS' in l) >= 37
         and 'UNKNOWN' in outs[0], f'capture shape (37 gates ALL PASS + epistemic tail)')

    # 3.x third-host live re-derivation agreement
    mine = json.load(open(os.path.join(KIT, 'output/third-host-rederivation-data.json')))
    ds = json.load(open(os.path.join(m186, 'output/audit15-sh-rederivation-data.json')))
    w = mine['window']
    gate('3.1', w['start_exclusive'] == BOUNDARY[0] and w['end'] == BOUNDARY[1]
         and len(w['live_list_commits_order']) == 16
         and w['live_list_commits_order'] == ds['window']['live_list_commits_order'],
         'window shape (16 commits, boundary pins, order == 186th dataset)')
    cd = sha256(canon(mine['commits']).encode())
    gate('3.2', cd == COMMIT_DIGEST_PIN == ds['digests']['commits_canon_sha256'],
         f'commits canonical digest == pin ({cd[:16]}...)')
    crd = sha256(canon(mine['census_refs']).encode())
    gate('3.3', crd == CENSUS_DIGEST_PIN == ds['digests']['census_refs_canon_sha256'],
         f'census canonical digest == pin ({crd[:16]}...)')
    tot = {'commits': len(mine['commits']), 'paths': len(mine['census_refs']),
           'additions': sum(c['stats']['additions'] for c in mine['commits']),
           'deletions': sum(c['stats']['deletions'] for c in mine['commits']),
           'census_bytes': sum(r['bytes'] for r in mine['census_refs']),
           'added': sum(1 for r in mine['census_refs'] if r['liveStatus'] == 'added'),
           'modified': sum(1 for r in mine['census_refs'] if r['liveStatus'] == 'modified')}
    gate('3.4', tot == TOTALS_PIN, f'totals re-derived from my records == pins ({tot})')
    cmatch = sum(1 for a, b in zip(mine['commits'], ds['commits']) if canon(a) == canon(b))
    rmatch = sum(1 for a, b in zip(mine['census_refs'], ds['census_refs']) if canon(a) == canon(b))
    gate('3.5', cmatch == 16 and rmatch == 153,
         f'field-exact agreement with 186th dataset: commits {cmatch}/16, census {rmatch}/153')
    ds_c = sha256(canon(ds['commits']).encode()); ds_r = sha256(canon(ds['census_refs']).encode())
    gate('3.6', ds_c == ds['digests']['commits_canon_sha256'] and ds_r == ds['digests']['census_refs_canon_sha256'],
         '186th dataset digest self-check (recomputed from its own records)')

    # 4.x census transport integrity + status counts
    badb = [r['filename'] for r in mine['census_refs'] if r['bannerBlob'] != r['myBlob']]
    gate('4.1', not badb, f'bannerBlob == myBlob 153/153' + (f' bad={badb[:2]}' if badb else ''))
    st = {}
    for r in mine['census_refs']: st[r['liveStatus']] = st.get(r['liveStatus'], 0) + 1
    gate('4.2', st.get('added') == 150 and st.get('modified') == 3 and len(st) == 2,
         f'status counts {st} (150 added, 3 modified, 0 removed)')

    print(f'FAILURES: {len(FAILS)}')
    print('epistemic state: standard 11x11 empty board, 19 roots, two-stone root')
    print('{60,27}, third move {100,108}, S2 and all closure classes remain')
    print('UNKNOWN at every point. Third-host verification only: no verdict')
    print('consumed, no measurement made; nodes/wall_s figures in the audited')
    print('commits are df-pn bookkeeping owned by their lanes.')
    sys.exit(1 if FAILS else 0)

if __name__ == '__main__':
    main()
