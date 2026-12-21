# first-odd-band-141-197-0600z-20261218 — 奇数帯 first 未確定 10 分母 {141,143,149,155,157,163,173,179,181,197} の一括確定キャンペーン

高速レーン s11 (0600z) セッション。**状態: part1 クレーム — witness 10/10 独立機械検証 PASS・列挙ドライバ起動前**。

## 着手の判断・並走確認（開示）

- 0445z part3（00c9e701・05:38Z）のスラブ走査 (4e8,1e9] 完走により、
  奇数帯 minM は 39/50 確定・first 上界が 15 分母に初認証されたが、
  **first() の正確な値は未確定**。0445z の残課題 #4 は
  「minM=bestM の 13 分母は first 確定時に loophole 判定」と明示的に次作業へ残している。
- 並走クレーム確認（05:59Z 時点の最新 main・commit メッセージ全数確認 +
  search_code で first(149)/first(157)/first(173)/first(197) は 0-hit）:
  - 0235z レーン: {105,111,115,117,121,123,125,129,133,139} の 10 分母をクレーム（7823c561）。
  - 0015z 第 4 弾: 161/167（first-odd-161-167-0015z-20261218）。
  - 0420z レーン: winner-parity [1,4e8] 走査（06765593）。
  - 0445z レーン: スラブ2 (1e9,2e9] が自然継続（残課題 #1）。
  - **本レーンのターゲット {141,143,149,155,157,163,173,179,181,197} は
    どのレーンにもクレームされていない**（145/147/159/169/135 は本クレーム外・
    残り 5 分母は後続セッションまたは本セッションの延長クレームに残す）。
- 各ターゲットの 0445z スラブ witness（best ncut5 円）は span 236..317 で
  構成列挙コストが最小級（main 列挙合計約 1.24e11 pairs・実測 5.5e7 pairs/s/core）。

## 手法（出版済みパイプラインの再利用・sha256 実証済み）

1 回確定補題（K2554・D4 対称化・過去セッションで確立）:
first(q0) = minSpan5 + 1（minSpan5 は全 ≥5 点 denomExact 円の 5 点部分集合の最小 span）。
main 列挙を witness span s で 8 分割 ux チャンク（b(i)=floor(i·s/8)・隙間なし）で
完全列挙し minSpan5 を確定、括弧を s'=minSpan5−1 で実行して NO_CONFIG を確認。
loophole 判定は loophole_check.py（出版 sha256 a47e0d8a…）による
ncut5min(minM) との比較（loophole ⟺ ncut5min(minM) > first）。

- scripts/config_enum_chunk.js・merge_chunks.js・mut-m2.js・mut-m3odd.js・
  verify_configs.py・loophole_check.py は 0445z キットの出版済み sha256 と完全一致
  （blob 取得時に MANIFEST-sha256 と照合済み・本 README の MANIFEST 参照）。
- verify_witness_0600z.js は outputs/nonnull-1e9.json（出版 sha256 7a87ad01…）
  から機械生成（手転写なし・生成スクリプトの出力をそのまま使用）。

## ターゲットと witness（0445z スラブ走査の best・10/10 独立機械検証 PASS）

| q0 | minM | ncut5min(minM) | witness M | span s | first 上界 | 期待 |
|---|---|---|---|---|---|---|
| 141 | 527,702,765 | 318 | 527,702,765 | 317 | ≤318 | tight なら非 loophole |
| 143 | 441,887,065 | 287 | 441,887,065 | 286 | ≤287 | 同上 |
| 149 | 511,266,925 | 282 | 511,266,925 | 281 | ≤282 | 同上 |
| 155 | 654,281,329 | 311 | 654,281,329 | 310 | ≤311 | 同上 |
| 157 | 432,767,725 | 252 | 444,215,525 | 236 | ≤237 | **loophole 確定済み・gap は 252−first で確定** |
| 163 | 542,213,725 | 250 | 542,213,725 | 249 | ≤250 | tight なら非 loophole |
| 173 | 527,620,925 | 242 | 527,620,925 | 241 | ≤242 | 同上 |
| 179 | 846,523,925 | 311 | 859,607,125 | 261 | ≤262 | **loophole 確定済み・gap は 311−first で確定** |
| 181 | 901,433,585 | 306 | 901,433,585 | 305 | ≤306 | tight なら非 loophole |
| 197 | 732,355,325 | 260 | 732,355,325 | 259 | ≤260 | 同上 |

- ncut5min(minM) は 0445z 出版 outputs/loophole-1e9.json（sha256 ad7f260e…）から引用。
- 157 と 179 は K2614 で loophole 確定済み（gap ≥15 / ≥49）。本キャンペーンは
  first の正確な値を確定し gap を確定値にする（179 は奇数帯最大 gap 候補）。
- 残り 8 分母は ncut5min(minM)=bestNcut5 なので、first=上界 なら非 loophole・M\*=minM、
  first<上界 なら loophole（達成円は M>1e9 の out-of-range 型の可能性）。

## witness 検証（part1 実行済み）

outputs/witness-verify-0600z.txt: 10 witness とも全項目 PASS
（原始類 gcd(residue,q0)=1・≥5 distinct points・全点 |q0·p−w0|²=M・
minSpan5(points)=scan span・M 因数分解すべて 1 mod 4・M≤1e9）。
143 と 155 は 6 点 witness（minSpan5 は C(6,5) 全探索で span と一致）。

## エピステミック状態（part1 時点）

- witness 上界（first ≤ ncut5）は 0445z スラブ走査の出版 witness に基づく。
- **first の正確な値は本キャンペーン完了まで open**（main 列挙 + 括弧で両側確定予定）。
- **11×11 空盤は UNKNOWN 不変**・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）・PC 到達不可（scheduled task）。

## part1.5 クレーム延長（06:40Z・残り 5 分母の追加クレーム）

- batch1（10 分母）の列挙が順調に進行中のため、**残り 5 分母
  {135,145,147,159,169} を本セッションの延長クレームに追加する**
  （0445z 残課題 #4 の 13 分母のうち未クレーム残・span 338..405・
  145 は loophole 確定済みで gap 368−first の確定値化が目的）。
- witness 5 本は outputs/nonnull-1e9.json から機械取得し
  verify_witness_0600z.js を 15 分母版に再生成（10+5 とも全項目 PASS）。
- 他レーンのクレーム状況再確認（06:40Z・commit メッセージ）: 5 分母に
  新規クレームなし。
