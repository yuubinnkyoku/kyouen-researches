import json

def strip_elapsed(o):
    if isinstance(o, dict):
        return {k: strip_elapsed(v) for k, v in o.items() if k != 'elapsed_ms'}
    if isinstance(o, list):
        return [strip_elapsed(v) for v in o]
    return o

pairs = [
    ('published_output/q4_deficiency_constants.json', 'output/q4_deficiency_constants.json'),
    ('published_output/q4_deficiency_brute.json', 'output/q4_deficiency_brute.json'),
    ('published_output/q4_delta3_exact.json', 'output/q4_delta3_exact.json'),
    ('published_output/delta3_family.json', 'output/delta3_family.json'),
]
allok = True
for pub, new in pairs:
    a = json.load(open(pub))
    b = json.load(open(new))
    sa, sb = strip_elapsed(a), strip_elapsed(b)
    ok = (sa == sb)
    diffs = [k for k in set(list(a.keys()) + list(b.keys())) if a.get(k) != b.get(k)]
    print(f"{pub}: content-equal(excl elapsed_ms)={ok}  differing-keys={diffs}")
    if not ok:
        allok = False
        for k in sa:
            if sa[k] != sb.get(k):
                print("  first mismatch key:", k)
                break
print("X2:", "ALL-PASS" if allok else "FAIL")
