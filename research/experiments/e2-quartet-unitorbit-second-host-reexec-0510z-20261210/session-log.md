# session-log — e2-quartet-unitorbit second-host re-exec (0510z, 2026-12-10)

- S1 (main確認): 最新main 1f0e3ddb (05:06:06Z・自ホストcollision-census fixup) 以降の並走コミットなし。キットパス `research/experiments/e2-quartet-unitorbit-second-host-reexec-0510z-20261210/` とcompanion log は404（重複なし）。
- S2 (入力取得・検証): 原本 `e2-quartet-unitorbit-20261209` の2入力をGitHubコネクタ経由でゼロ転写fetch。sha256ピン照合（quartet_derive.js 05009c6b…・branches_110.txt e9935149…、**+LF則不適用・repo bytesがピンに直接一致**）+ git blob SHA-1 gate（7efff4da…・9c024e34…）。branches_110.txtは本セッション検証済みのK1947正本同一バイトを再利用。
- S3 (実行): `node scripts/quartet_derive.js` ×2（stdout分離capture）。run1 = run2、sha256 52144600a6a133dba4b801168af1a494f71de1bda5a522324c637e7fe45fed29、SUMMARY OK=1003 BAD=0・TOTAL_BAD=0、exit 0 ×2、即時。stderrのnode起動警告行はログ本体に含まれず（出版ログもstdoutのみで警告行なし）。
- S4 (照合): run出力は原本MANIFESTの `output/quartet_derive.log` ピン 52144600… に直接一致（正規化なし・30,288B）。再現数値（FNV aec548e3…・1176ペアちょうど7組・Pell(10)族k=0..6・k=5/6予測一致・mod 9軌道 Q1周期2/Q2周期1・プルバック neg(548,325)×neg(221425,141121)・min行=quartet点 20/110）は原本README全主張と一致。
- S5 (fetch-back): 出版コミット afd21503 (main)。8/8ファイル byte-exact 照合（README 18d00e7e…・MANIFEST 1e161431…・session-log f73c87a3…・scripts/quartet_derive.js 05009c6b…・scripts/branches_110.txt e9935149…・output/run1.log 52144600…・output/run2.log 52144600…・companion log a19bad11…）。run1/run2はGitHub転送でもbyte-exactで原本ピン直接一致が確定（本fixupでsession-log S5を追記しMANIFESTをrepin）。
