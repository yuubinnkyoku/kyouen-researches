# MANIFEST — K1440 kit (ag2q-regular-secant-maxu-closed-form-20261130)

sha256 (sha256sum), 取得は raw URL (commit pin) 推奨。

| file | sha256 |
|---|---|
| probe_k1440.js | c5aab2d621b4b6779f0ed44cd49d9468f7dacbdc96635edca7fb9bcd25f60a52 |
| verify_k1440.py | 60e77067a8f5260e088760901d410a93ece496f5cda4cd4eaf651d461ce6f85c |
| PROOF.md | 13ba51be2a24f2c4d45d463f0c43aa0de7d95ef2b1e6859f33941cad92d0913c |
| README.md | b907e0ad324246774aea7b0fbbab8569208069a978cda3b8b0c3340375aa1e29 |
| fresh_run.sh | 908fb05c8759caa3e093394aed03aa6096c74fe3a7a0cfca09d41f00bfe66141 |
| out/probe_k1440.json | 6a694ca3184a7bdac43f05e6457b1a2b993036543f1f72174c89dc170b5ea738 |
| out/verify_k1440.json | b2f5b33025444e0b72b99fadfc2400029ee6f92850cec74b7c5672ea05409c8b |

- 決定性: probe 2 走 byte 一致 (sha 上表)、verifier 2 走 byte 一致。
- fresh_run.sh: FRESH-RUN OK (probe 約 6.5 秒・verifier 約 10 秒・V7 較正
  入力は main pin f3c034ef から取得し sha 検証)。
- 開発バグ 2 件 (probe 正規形検査・verifier リスト重複) は PROOF.md 開示済み。
