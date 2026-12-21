import hashlib
manifest = """ea44b2925b13ec83d5d061c379f0874cb6476af35a196ed4ff229fd84d959c06  README.md
d205ff407396b65e5e0c589d7da13d62520289ac146316e054a40b35ce21373a  input/lane-output-gather-7791.txt
387e2d122b0b4a2af22a0aba9e1819bc298c70b09d3c89ef0860423dbc5af90b  output/build.log
c1c5cb156b5ead9be4120a742d32f6ebe72ea1bc964bf3e32a8b556fbf53532e  output/lane7791.log
50c50d800618164c4cfcdcdbab12244348efb573cb29566123cabc6a201398e9  output/raw-gate-passes.txt
2c322018b1f4fd9ba7b3e979cbc336540f60213d6876b6896b7f1db15bd1b135  output/raw-k18cal.txt
aec7cab375e6434d6e49c27e9b0a8f2ce142b033c5ae05e5a8dbb98d9cd9b5e9  output/raw-third.txt
e7788b30668e8bfc67e9bdf4bcd266167cac0699efb731ac86eec2b8d31309b1  output/results-gate-7791.csv
89921d9456573d9fc7077ba55e124165e3d02db75278ea9d3d5847cafd100c18  output/verify-report-7791.txt
7381b49db751239351f6e3c4c9e8befac003559a251ee7e2a8db2719cfa9c8c3  scripts/assemble_lane7791.py
5a42acee2ffc2e1f055b79fd221e4453d1714e2721fa4e842e5b836bdd25e4e0  scripts/build_gather_7791.sh
b10b0af8dd360ded9c7b9f617a86cd4d102f38656a012040d537f12fb68d39f9  scripts/consolidate_lane7791.py
0b321235479462aca55f7b8c37783ce72e337c725830e3b29074274b24d3dfb6  scripts/gen_manifest.py
4f967dbe64adae676b7b208b45ac59448f6b7c621b9aef8e9f57ecf9a948f50e  scripts/lane7791.sh
3c7849aa96c29a171cb66499ef419e29fb60a632c54627f7d33e6fcc984f2f6c  scripts/pincheck_7791_completion.sh
21a66c50fb424eab939bddc9dcf31b9bbf43d59b32a7e60eed9b1dc5737b1d75  scripts/verify_gather_parse_exact.py
"""
import os
ok = bad = 0
for ln in manifest.strip('\n').split('\n'):
    sha, rel = ln.split('  ')
    if rel == 'input/lane-output-gather-7791.txt':
        p = '/home/user/x7791/gather-rebuilt.txt'
    else:
        p = '/home/user/x7791/kit/' + rel
    d = open(p, 'rb').read()
    got = hashlib.sha256(d).hexdigest()
    m = got == sha
    print(('PASS' if m else 'FAIL'), rel, got[:16])
    ok += m; bad += (not m)
print('manifest_ok=%d bad=%d / 16' % (ok, bad))
