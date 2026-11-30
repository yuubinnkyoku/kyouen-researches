# K1450 kit manifest (ag2q-external-agg-secant-uniformity-20261130)

全ファイル決定的 (乱数不使用・時刻不依存)。probe・verifier とも 2 走
byte 同一を確認済み。

| file | sha256 |
|---|---|
| PROOF.md | 34803e5854d7d5f97c336dadc1dca2439310cdb6401d37d49b3dd21063ce1ca9 |
| probe_extagg.py | 44bee696a80630ec76fdd4fc755932991b31f6808eaa2bca9d8c4c71f4c5c40f |
| verify_k1450.py | 6fef3cefb426926409dfef05b0f8534597428db24cce2d9988cdbc3aa3865208 |
| fresh_run.sh | c89be05fb54b1c5ee2a75c8925f6117d2aa11ea942d44cb7242c2a9e019c32b5 |
| out/probe_extagg.json | 979693e18494508b1d429497254b84593c55498550e44787e8c2169d5b39b100 |
| out/verify_k1450.json | c2358e7f16092b451a25bec5728b8702e8e76f88de1e9f38942cd3d00205a9ca |

probe: 57/57 PASS (C1 no-tangents / C2 σ(D) uniform / C3 λ-σ uniform +
補題L partition / C4 brute vs closed / C5 R identity / C6 chart family /
C7 all-external-lines survey / C8 published table / C9 secant R / C9b tangent R)。
verifier: 33/33 ALL_OK (逆既約多項式・比構成方向点・Fermat 逆元・グループ化 R)。

再現: `sh fresh_run.sh` (probe 約 12 秒 + verifier 1 秒未満)。
