# MANIFEST — K1439 kit (ag2q-hinf-unified-threshold-sharpness-20261129)

全ファイル sha256 (公式出力は 3 走 byte 一致・verifier log は 2 走 byte 一致)。

| file | sha256 | size |
|---|---|---|
| probe_k1439.js | b1b0113fb99fb3e03f5b806a441c0563a1f85edf83f26975553dba52505846e9 | 16816 |
| verify_k1439.py | f5a186ee3e879be5a05b90c814a12a17516e96e0c12056890bfb6d6546f52ab6 | 17187 |
| PROOF.md | 2edac249988973c0b7f408386d62890a0526cbbcd01bedda158b717f8994b528 | 8205 |
| README.md | 28a726aa5e384109a61ef22bd8c3b3cbffa0de61de73f0a65c5f77b3f9b3efa7 | 1342 |
| fresh_run.sh | 89e4d361b3fd3873cc67b099521108e903b0f77697e7db72e019ed357d6ecea4 | 659 |
| out/probe_k1439.json | 1a644a7dc84a26a8a6027bac0604ba9f2d877d912cc07f202b7d84772dddecaa | 21296 |
| out/fresh_probe_stdout.txt | 1c6b21eb778d4a89ee85201ee6a46b4a356e08bd4581b58b5b276b6086faed1f | 2220 |
| out/fresh_verify.log | 0a7efad71b93cec4ccb051fc7da25fc656495f365ca58bf482a6c9f8549486d1 | 4827 |

reproduce: `bash fresh_run.sh` (Node + Python 標準ライブラリのみ・約 55 秒)
verifier: `python3 verify_k1439.py` → `ALL_OK true (89/89)`
