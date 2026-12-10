# 2026-12-10 s11 — e2-quartet-unitorbit 第二ホスト再実行（0510z）

K1953（`research/experiments/e2-quartet-unitorbit-20261209/`、定理A quartet構造定理・補題L1/L2・定理C単位軌道無限族・プルバックquartet・K1952独立第二実装クロスチェック）を第二ホストで完全再実行した。

- 入力2ファイル（quartet_derive.js 05009c6b…・branches_110.txt e9935149…）をGitHubコネクタでゼロ転写fetchし、sha256ピン照合 + git blob SHA-1 gateで検証。**本キットは+LF則不適用**（repo bytesがピンに直接一致・e2-quartet-masterと同じ扱い）。
- run1 = run2 = sha256 52144600a6a133dba4b801168af1a494f71de1bda5a522324c637e7fe45fed29。**原本MANIFESTピンに直接一致**（30,288B・正規化なし）。SUMMARY OK=1003 BAD=0、TOTAL_BAD=0、exit 0 ×2、即時実行。
- 再現数値は原本の全主張と一致: S0 FNV-1a64=aec548e3ef2e41a9・110分岐（49 neg）、S3の1176ペアQ走査はちょうど7組（K1952独立第二実装と一致）、Pell(10)族 k=0..6（k=5 span 128900318・k=6 span 4894817618はK1952出版予測と厳密一致）、S4c mod 9軌道証明（Q1周期2・Q2周期1）、S5プルバック neg(548,325)×neg(221425,141121) が pos-pos衝突 w=8953896 を説明、S6b min行=quartet点 20/110（Q1:4・Q2:4・退化:2・族:8・プルバックpos:2）。
- 出版ログはstdoutのみでnode起動警告行を含まない（stderrは分離捕捉・データ行は無正規化でbyte-identical）。
- キット: `research/experiments/e2-quartet-unitorbit-second-host-reexec-0510z-20261210/`（README・MANIFEST・session-log・scripts/・output/run1,2）。
- 位置づけ: 再現性確認のみで新規数学主張なし。11x11空盤はUNKNOWN。verdicts不消費。WIN/LOSS裁定はchain ownerのみ。check.py/build.py未実行（repo checkoutなし）。

- 出版コミット: afd21503（キット8ファイル・1コミット）。fetch-back 8/8 byte-exact。