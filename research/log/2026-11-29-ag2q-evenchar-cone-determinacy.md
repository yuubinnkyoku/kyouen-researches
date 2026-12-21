# 2026-11-29 ag2q-evenchar-cone-determinacy (高速レーン)

- 種別: 高速レーン・publish-then-execute・単一オーナー・main 直接反映。
- 宣言: `research/experiments/ag2q-evenchar-cone-determinacy-20261129/DECLARATION.md`
  (commit `ce6c6b00`・HEAD pin `babe9e73`)。
- kit 反映: commit `d0084cf9` (36 files: README・COMPLETION・MANIFEST-sha256・
  scripts 6・out 19・calibration 6・DECLARATION 再含)。
- 知識 item: `research/knowledge/items/K1408-ag2q-evenchar-cone-parity-collapse.md`。

## 内容

K1404-K1407 の決定性キー族プログラムを偶数標数 (GF(4), GF(8)) に拡張。

- q=4: 錐 16 位置・q=8: 錐 5,564 位置 (F={0,1,q})。錐内極大 cap は全て偶数サイズ。
- **パリティ崩壊**: 全錐位置で G(S)=|S| mod 2 (max_g=1)。全称補題
  「終端全偶数サイズ ⇒ G=|S| mod 2」を証明し、有限前提 (終端全偶数) と
  合わせて q=4,8 で確定。奇数 q との決定的分岐: minM パリティ則違反は
  q4/q8 で 0、q5/7/9 で 7/30/4365。
- 全12キー純粋・mixed_signatures 空。K3 は q=4,8 でも純粋 → K3 崩壊は
  q=13 (奇数標数) 固有が強化。縮退配置 k 衝突 0 (q4 1群・q8 5群)。
- 板全体 cap 完全列挙: AG(2,4) 1,793 cap・極大 {4:120,6:48};
  AG(2,8) 9,136,801 cap (出版 K1300 と正確一致)・極大 {6:959616,8:20160,10:12544}。
  全極大 cap 偶数サイズ (有限確認・一般は予想)。
- sechist 閉公式 hist[2]=C(k,2)・hist[1]=k(q+1)−2C(k,2) が q=4..9 で
  直線掃引と完全一致 (全称証明つき・K1407 強化形の全標数拡張)。

## 検証

- 宣言後 fresh 実行 `sh scripts/fresh_run.sh` → `verify_even.py` **50 ゲート全 PASS**
  (`out/fresh_run.log`)。事前登録値と完全一致。
- C engine は出版 K1407 `cone_keys13.c` (MANIFEST sha `976b348f`) に
  偶数体四則 (add/sub=XOR, mul=clmul mod x²+x+1 / x³+x+1) と HBITS q8
  ヘッドルームのみ追加。奇数 q=5,7,9 出力は出版 kit と全 field 一致で較正。
- py 独立第2実装 (profile は割り算漸化式でなく直接部分集合計数) が
  q=4,5,7,8,9 で C と全 field 一致。F2 三角形 (q4 {0,2,8}・q8 {0,3,24}) で
  錐不変。fail-closed 全出力 (brute/div/missing/parity/sechist 全 0)。

## 運用メモ

- 最新 main 取得時に別レーンの宣言 (n11 k06 canonical adoption, `babe9e73`)
  が先行していたため、宣言の HEAD pin を宣言直前の値に更新してから出版した。
  K1408 番号は search_code で空きを再確認 (K1407 が最大)。
- push_files の content は sandbox 内 `tools.file_system.read_file` で
  ローカルファイルから直接転写 (手転写なし・sha は MANIFEST 参照)。

## verdict 規約

標準 11×11 空盤・19 central-reply roots・二石root {60,27}・第三手 {100,108}・
S2・全closure class は全時点 UNKNOWN・verdict 不消費 (本成果は bookkeeping のみ)。
