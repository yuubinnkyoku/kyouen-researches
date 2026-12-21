# 2026-12-10 s11 — e2-partner-spectrum 第二ホスト再実行（0530z）

K1954（`research/experiments/e2-partner-spectrum-20261209/`、quartet partner全数掃引 d₂≤5×10⁷・OO+OO型quartet不存在定理・Pell(10)族完全性）を第二ホストで完全再実行した。

- 入力2ファイル（partner_sweep.js db25325e…・branches_110.txt e9935149…）をGitHubコネクタでゼロ転写fetchし、sha256ピン照合 + git blob SHA-1 gateで検証。**本キットは+LF則対象**（repo bytesはLF欠如・ピン=repo+LF=著者真バイト）。scriptはLF復元版を使用。
- run1 = run2 = sha256 72014c6d0ddc065b823f9bd8bf820739c6d19fc1f2f4eed878f4b51ca3244497。**原本MANIFESTピンに直接一致**（著者真バイト・末尾LF込み・正規化なし）。TOTAL_BAD=0・S4 verified hits 17/17、exit 0 ×2、~68-69s/run（反復850,000,017回）。
- 再現数値は原本の全主張と一致: ヒット17（順序対）=既知8対×両順序+族k=5、新種0（S6機械カウント1は既知族k=5 neg(51965329,26995669)）、OO+OO掃引ヒット0・OO中心33個すべて (a₁−b₁)/8≡7 (mod 8)、neg(5,4)族 k=0..5 再発見（k=5 w=−118441497・span 128,900,318 はK1952/K1953 box外予測の独立検証）、revQ対称性 17/17。
- 事前タイミング計測: BOUND=10⁶ で ~1.3s → 5×10⁷ で ~69s（直線外挿どおり）。「重い可能性」評価は解消し、単発300秒以内で完全再実行可能と確定。
- 本キットはLF込みで出版するため、原本ピンに直接ハッシュ一致するrepo正本がrun1/run2・scriptともにmain上に存在する（e2-collision-census再実行キットと同じ扱い）。
- キット: `research/experiments/e2-partner-spectrum-second-host-reexec-0530z-20261210/`（README・MANIFEST・session-log・scripts/・output/run1,2）。
- 位置づけ: 再現性確認のみで新規数学主張なし。11x11空盤はUNKNOWN。verdicts不消費。WIN/LOSS裁定はchain ownerのみ。check.py/build.py未実行（repo checkoutなし）。

- 出版コミット: a45dcfa5（キット8ファイル・1コミット）。fetch-back 8/8 byte-exact。