# session-log — e2-partner-spectrum second-host re-exec (0530z, 2026-12-10)

- S1 (main確認): 出版直前にlist_commitsで最新mainを確認し、キットパス `research/experiments/e2-partner-spectrum-second-host-reexec-0530z-20261210/` とcompanion log の404（重複なし）を確認。
- S2 (入力取得・検証): 原本 `e2-partner-spectrum-20261209` の2入力をGitHubコネクタ経由でゼロ転写fetch。sha256ピン照合（partner_sweep.js db25325e…・branches_110.txt e9935149…、**+LF則対象**: repo bytesはLF欠如でピン=repo+LF、scriptはLF復元版でピン直接一致）+ git blob SHA-1 gate。branches_110.txtは本セッション検証済みのK1947正本同一バイトを再利用。
- S3 (実行): `node scripts/partner_sweep.js 50000000 "" output/runN.log` ×2（BOUND=5×10⁷は出版ログヘッダから復元）。run1 = run2、sha256 72014c6d0ddc065b823f9bd8bf820739c6d19fc1f2f4eed878f4b51ca3244497、TOTAL_BAD=0・S4 verified hits 17/17、exit 0 ×2、~68-69s/run。事前タイミング: BOUND=10⁶で ~1.3s（exit 1・掃引不完備は想定どおり）→ 直線外挿どおり。
- S4 (照合): run出力は原本MANIFESTの run1/run2 ピン 72014c6d… に直接一致（正規化なし・末尾LF込み=著者真バイト・scriptのwriteFileSyncが'\n'付き出力のため）。repo既存の出版ログはLF欠如で+LFがピン。再現数値（ヒット17=既知8対×両順序+族k=5・新種0・OO+OO掃引ヒット0・OO中心33個 (a₁−b₁)/8≡7・族k=0..5再発見・k=5 span 128,900,318・revQ 17/17）は原本README全主張と一致。
- S5 (fetch-back): [出版後のfetch-back記録はfixupコミットで追記する]
