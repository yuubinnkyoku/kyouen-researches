# K1441 kit: external chart の max_u(t) — 予想 B と平行四辺形構造

- 目的: K1440 で未解決とした external chart (hinf=0) の max_u(t) の
  構造解明。主内容:
  - L1 [PROVEN]: t=4 で決定方向数 3 ⟺ チャート平行四辺形 (max_u(4)=q−2)。
  - 予想 B [CONJECTURED]: 平行四辺形を含まない regular external では
    max_u(t) = max(0, min(q+1, q+4−2t))。q=4/16 regular・monomial8 の
    全数列挙で全セル一致。
  - 予想 D [CONJECTURED]: 平行四辺形存在 ⟺ h 奇数 (h=1,3,5: あり、
    h=2,4: なし)。
  - [EXHAUSTIVE] 表: q=4,8,16 regular / q=16 monomial8, LS / q=32 t ≤ 8。
    q=32 は t=7,8 でも 2t−3 則から追加逸脱 (決定方向 9, 11)。
  - 観察: LS の external line は複数軌道で max_u 表が異なる。
- 再現: `sh fresh_run.sh` (要 node, python3, curl)。
  probe 約 3 秒・verifier 約 8 秒・決定性 (2 走 byte 比較)。
- 開示: 宣言 log の通り公式出力は宣言前取得 (決定的・SEED=73005 未使用)。
  バグ 2 件 (32 ビットラップ・チャート軌道) は PROOF.md 開示。

| file | role |
|---|---|
| probe_k1441.js | 決定的 probe (全列挙 + q=32 t≤8 + 平行四辺形 census) |
| verify_k1441.py | 独立 Python 検証器 (16 checks ALL_OK) |
| PROOF.md | L1 証明・予想 B/B′/D・観察・限界・バグ開示 |
| out/probe_k1441.json | 公式 probe 出力 (2 走 byte 一致) |
| out/verify_k1441.json | verifier 出力 (ALL_OK true, 16/16) |
| fresh_run.sh | 全再現スクリプト |
| MANIFEST.md | sha256 表 |
