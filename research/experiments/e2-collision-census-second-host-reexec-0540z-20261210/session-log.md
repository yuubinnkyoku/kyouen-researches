# session-log — e2-collision-census second-host re-exec (0540z, 2026-12-10)

- S1 (main確認): 最新main 2b66615b (05:01:37Z) 以降の並走コミットなし。キットパス `research/experiments/e2-collision-census-second-host-reexec-0540z-20261210/` とcompanion log は404（重複なし）。
- S2 (入力取得・検証): 原本 `e2-collision-census-20261209` の3入力をGitHubコネクタ経由でゼロ転写fetch。sha256ピン照合（a48723a8… / e9935149… / ef6249ba…、+LF則によりscriptはLF復元版でピン直接一致）+ git blob SHA-1 gate。
- S3 (実行): `node scripts/e2_collision_census.js` ×2。run1 = run2、sha256 469b48738f23af8510863d374ba5b6a0cb7e83c84fcbe06df51fd502c3db2369、TOTAL_BAD = 0、exit 0 ×2、~0.13s/run。S0 provenance行で入力ピン再表示（aec548e3… / a7d5dfebd8ca7d0f fnv1a64）。
- S4 (照合): run出力は原本MANIFESTの run1/run2 ピン 469b4873… に直接一致（正規化なし・末尾LF込み=著者真バイト）。repo既存の出版ログ（93a25b54…）はLF欠如で、+LFでピン一致。主要再現数値（衝突28グループ・14 neg-neg・14 pos-pos・neg-pos 0・5点円108・668=332 twin対+4不動点・quartet member lines 220/668）は原本README全主張と一致。
- S5 (fetch-back): 出版コミット 4d764717 (main)。9/9ファイル byte-exact 照合（README 68e91630…・MANIFEST 4594433e…・session-log 0310abd9…・scripts/e2_collision_census.js a48723a8…・scripts/branches_110.txt e9935149…・scripts/e2_w_census_span16m.log ef6249ba…・output/run1.log 469b4873…・output/run2.log 469b4873…・companion log b37c2ef6…）。GitHub転送で末尾LFは保存され、run1/run2・scriptは原本MANIFESTピンに直接一致するrepo正本として確定した（本fixupでsession-log S5を追記しMANIFESTをrepin）。
