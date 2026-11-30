# MANIFEST — ag2q-veronese-discriminant-square-20261130 (K1458)

All sha256 are of the exact published bytes. Both scripts are deterministic
(byte-identical JSON on rerun; no timestamps, fixed LCG).

| file | sha256 |
| --- | --- |
| probe_k1458.py | fadf0c39801b093ce69af005944aedafebf6626ab9281160610e05a2afd46f27 |
| verify_k1458.py | d1011bbda1d805bdfd02d7ffdc1be642afbe3639a77c9bc666acd2e29cc21e84 |
| PROOF.md | 06e8b66ffd29204cf8e71c47ac6c45d4db3b1225900f4c7b1e9b0319ae10f583 |
| fresh_run.sh | 092307055a6ff94d5e10b4d0d201bd4fce55f9cad25f2c2d7cbce259aedceb97 |
| out/probe_k1458.json | 5becf9a1c3b31902fc9143af57134de5f4bf2241a5c5c84d790b4fe1427b4cfe |
| out/verify_k1458.json | b6db0768fd600d1cafeaf479dc88926c71b72a9d7f0ae237e6791cb0489d1777 |

probe_k1458.py: 14/14 PASS (~25 s). verify_k1458.py: 6/6 ALL_OK (~22 s).
fresh_run.sh: both regenerate in ~48 s total.
Moduli — probe (first set): h=3 x³+x+1, h=4 x⁴+x+1, h=5 x⁵+x²+1,
h=6 x⁶+x⁴+x³+x+1, h=7 x⁷+x+1; verify (independent second set):
h=3 x³+x²+1, h=4 x⁴+x³+1, h=5 x⁵+x³+1, h=6 x⁶+x³+1, h=7 x⁷+x³+1.
Both scripts assert irreducibility at startup.
