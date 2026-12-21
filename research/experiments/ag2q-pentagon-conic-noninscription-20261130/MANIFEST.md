# MANIFEST — ag2q-pentagon-conic-noninscription-20261130 (K1457)

All sha256 are of the exact published bytes. Both scripts are deterministic
(byte-identical JSON on rerun; no timestamps, fixed LCG).

| file | sha256 |
| --- | --- |
| probe_k1457.py | 065f31e912301ff8c8046a3dd7619ebfc65f52840546ee8fc406a04b014ff0fd |
| verify_k1457.py | d188f286d6172979d3181e82b06fb3ebddf02dafb32bfc6bdfbcf8eb9afcb049 |
| PROOF.md | c8bc5d243a496fb424a8fec045b7267862f591525448105ca39b4684ffd53ff5 |
| fresh_run.sh | b50900e61997de7a2fbc0eb1efba721fa5a3c0b98e09f05d961c08d35341e03d |
| out/probe_k1457.json | 091f975b82367710cbc157bc72c4b5fd374e459962b899da205a53f42da8ced6 |
| out/verify_k1457.json | c646f8f7a97c2601094f4edc9603a5c19dc9cbec61f57cfe85f22c642a3d6869 |

probe_k1457.py: 21/21 PASS (~18 s). verify_k1457.py: 8/8 ALL_OK (~27 s).
Moduli — probe: h=2 x²+x+1, h=3 x³+x+1, h=4 x⁴+x+1, h=5 x⁵+x²+1, h=6
x⁶+x⁴+x³+x+1; verify (independent): h=3 x³+x²+1, h=4 x⁴+x³+1, h=5 x⁵+x³+1,
h=6 x⁶+x³+1. Both scripts assert irreducibility and primitivity at startup.
