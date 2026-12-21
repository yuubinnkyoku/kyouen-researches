# 2026-12-10 s11 — e2-collision-census 第二ホスト再実行（0540z）

K1955/K1956（`research/experiments/e2-collision-census-20261209/`、668点census完全same-w衝突センサス）を第二ホストで完全再実行した。

- 入力3ファイル（script a48723a8…・branches_110.txt e9935149…・census ef6249ba…）をGitHubコネクタでゼロ転写fetchし、sha256ピン照合 + git blob SHA-1 gateで検証。scriptは+LF則（K1944系）に従い末尾LF復元版を使用。
- run1 = run2 = sha256 469b48738f23af8510863d374ba5b6a0cb7e83c84fcbe06df51fd502c3db2369。TOTAL_BAD = 0、exit 0 ×2、~0.13s/run。**原本MANIFESTピンに直接一致**（著者真バイト・末尾LF込み、正規化なし）。
- 再現数値は原本の全主張と一致: 衝突28グループ = 14 |w|値 × ±鏡映、全28分岐ペアがquartet原因（14 neg-neg = K1953の7 Q=72対×両w符号、14 pos-pos = Φ像衝突 + プルバック対 {pos(257,34),pos(301729,60817)}、neg-pos衝突 0）、5点円108組すべて異分岐quartet円、twin対合で668線 = 332 twin対 + 4不動点、quartet member lines 220/668。
- +LF則の裏付け: repo既存の出版ログはLF欠如（93a25b54…）で+LFがピン。本キットはLF込みで出版するため、原本ピンに直接ハッシュ一致するrepo正本となる（e2-samefield-structureキットの1m表と同じ扱い）。
- キット: `research/experiments/e2-collision-census-second-host-reexec-0540z-20261210/`（README・MANIFEST・session-log・scripts/・output/run1,2）。
- 位置づけ: 再現性確認のみで新規数学主張なし。11x11空盤はUNKNOWN。verdicts不消費。WIN/LOSS裁定はchain ownerのみ。check.py/build.py未実行（repo checkoutなし）。

- 出版コミット: 4d764717（キット9ファイル・1コミット）。fetch-back 9/9 byte-exact。