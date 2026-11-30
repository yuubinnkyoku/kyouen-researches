# K1451 kit manifest (ag2q-delta-line-histogram-20261130)

全ファイル決定的 (乱数不使用・時刻不依存)。probe・verifier とも 2 走
byte 同一を確認済み。

| file | sha256 |
|---|---|
| PROOF.md | 3663c28bb44c9ab26a292b37ba5c724870b80019d6fecebb2d425403dcce64fa |
| probe_delta.py | 2bae8736d38ea9b6775830b403b49689c884cce6e3410d07b946d64f82c990d4 |
| verify_delta.py | b99185419becf2b336889f7dbb8d83cd8b25d2dbee4c6c75ac956043320c335a |
| fresh_run.sh | b718b9cd847c9c771649e9ae387df03cabb82b95852a17bf45cb5e57ef07711e |
| out/probe_delta.json | 402d17e8d4133605e68dbb79ba38175b6b119fd427b090554eefcf37210f65ea |
| out/verify_delta.json | 275b104f21587dfd4d8af46a00848a063718cdac47d75baba73d1759c8f7a744 |

probe: 66/66 PASS (D1 補題V / D2 par2 公式 / D3 par2 像クラス+単射 /
D4 カテゴリ像クラス (縮退込み) / D5 1直線閉形式 / D6 クラス総計一様 /
D7 総和恒等式)。verifier: 25/25 ALL_OK (逆既約多項式・原始元探索 log 表
・独立 δ 正規化経路、q≤32)。

再現: `sh fresh_run.sh` (probe 約 11 秒 + verifier 1 秒未満)。
