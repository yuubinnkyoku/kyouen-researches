# COMPLETION — ag2q-evenchar-cone-determinacy-20261129

高速レーン・publish-then-execute・単一オーナー。

- 宣言: `ce6c6b00` (HEAD pin `babe9e7302b5245e8fff2f771698e9fcef506897`)。
  宣言前 scratch (cone_keys_even.c build・q4..q9 一式・板全体列挙・
  py 独立実装) を実施済みで、宣言に事前登録値として機械抽出・開示した。
- 宣言後 fresh 実行: `sh scripts/fresh_run.sh` が全出力を再生成し
  `verify_even.py` **50 ゲート全 PASS** (出力 `out/fresh_run.log`)。
  事前登録値 (cone_size・maximal counts・positions_by_k_g・max_g=1・
  縮退群表・板全体センサス・奇数q対比違反数 7/30/4365) と完全一致。

## ゲート結果 (全PASS)

- V1 奇数 q=5,7,9 の C 出力が出版 K1407 kit (calibration/) と全 field 一致。
- V2 q=4,8 の fresh 出力が宣言事前登録値と完全一致 (V2c 縮退群表含む)。
- V3 py 独立実装が C と q=4,5,7,8,9 の全比較 field で一致。
- V4 F2 三角形 (q4 {0,2,8}・q8 {0,3,24}) cone 不変。
- V5 q=4,8 で G(S)=k mod 2 (C・py)・minM パリティ違反 0。奇数 q 違反 {5:7, 7:30, 9:4365}。
- V6 fail-closed 全出力 (brute/div/missing/parity/sechist 全 0、degen モード含む)。
- V7 縮退 (profile,nc) 群は単一 k (q4: 1群・q8: 5群・k 衝突 0)。
- V8 q=4,8 全12キー純粋・mixed_signatures 空。
- V9 板全体センサス: AG(2,4) 1793 cap・極大 {4:120,6:48}; AG(2,8) 9,136,801 cap
  (出版 K1300 センサスと正確一致=較正アンカー)・極大 {6:959616,8:20160,10:12544}。
  全極大 cap 偶数サイズ。

## 教訓・開示

1. 偶数標数拡張は出版 engine への四則 (XOR 加減・clmul) と HBITS
   ヘッドルームのみで成立し、奇数 q 出力は全 field 不変で較正された
   (構造不改変の方針が有効)。
2. 補題 F (終端全偶数サイズ ⇒ G=|S| mod 2) の5行証明が cone 内
   positions_by_k_g の完全な説明を与え、奇数 q との決定的分岐
   (極大サイズの奇数混在) を機構的に説明する。
3. 「全偶数 q で極大 cap が偶数サイズ」は q=4,8 の有限確認のみで
   一般は予想として記録 (過大主張しない)。

## verdict 規約

標準 11×11 空盤・19 central-reply roots・二石root {60,27}・第三手 {100,108}・
S2・全closure class は全時点 UNKNOWN・verdict 不消費 (本成果は bookkeeping のみ)。
