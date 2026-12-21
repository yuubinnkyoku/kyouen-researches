# 決定性スポットチェック (2026-12-17 0930z session)

tier-1 grind 完了後、3 rep を独立再実行し record 全フィールド
(leaves/closed/closedMultSum/cyclic/nodes) が元recordと完全一致するか検証した。

- rep 280502 (k=2, e=51671982): leaves=5152511 closed=59957 multSum=59957 cyclic=0 nodes=17466973: 一致
- rep 280503 (k=2, e=51671982): leaves=5472857 closed=63107 multSum=63107 cyclic=0 nodes=18457501: 一致
- rep 196198 (k=3, e=240): leaves=106 closed=1 multSum=1 cyclic=0 nodes=1361: 一致

3/3 byte-identical。canon-run65 は決定的 (0830z kit の決定性検証と整合)。
