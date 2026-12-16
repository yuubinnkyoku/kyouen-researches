# n11-farrow6-postnote-1605z-20261216 — farrow6 harvest claim の検証基盤と post-farrow6 X5 出生予測

長期レーン 1605z セッション（2026-12-16）。公開データのみ（mount 不使用・PC 到達不可）。
対象: farrow6 lane harvest claim `0b8c0bc7`（15:01:28Z・1330z セッション）と
farrow6 lane claim `289a1083`（14:54:39Z）。**farrow6 harvest kit は本セッション時点でまだ未出版**
（出版後に第三者 xcheck が必要・1520z セッションの最優先レジュームは継続保留）。

## 1. far row 6 行の期待値表（将来の farrow6 kit xcheck 用の事前コミット）

farrow6 claim は「dup_pin_exact 6/6 — 全 far row が同一キーの 223rd-lane partner pin を
（verdict・gate nodes・third nodes で）正確に再現する」と主張する。far row の測定 raws は
未出版のため検証不能だが、同一キー（dup）である以上、far row の測定値は partner pin と
node-exact で一致しなければならない。本 kit は出版 223rd raws から partner pin を抽出して
**事前コミット**として固定する（output/partner-pins-223rd.txt）。

| far row | partner | key (lo:hi) | legal | gate @15M | third pair @15M |
|---|---|---|---|---|---|
| r4772 | r3073 | 1152921504607445024:0 | 78 | result=2 nodes=2,846,165 | result=2 expansions=3,234,635 |
| r11063 | r3064 | 1152921504607444992:128 | 82 | result=2 nodes=2,073,229 | result=2 expansions=2,331,248 |
| r12981 | r3065 | 1152921779485351936:0 | 90 | result=2 nodes=3,180,906 | result=2 expansions=3,668,036 |
| r17433 | r3067 | 1152921504607444992:262144 | 92 | result=2 nodes=3,184,828 | result=2 expansions=3,637,048 |
| r63237 | r3093 | 1152921504607444992:4 | 92 | result=2 nodes=2,562,127 | result=2 expansions=2,889,750 |
| r18018 | r3101 | 1224979098653163520:33554433 | 92 | result=2 nodes=4,364,740 | result=2 expansions=5,048,801 |

出典・抽出方法: `research/experiments/n11-10237-lane-harvest-1420z-20261216/output/` の
raw-gate-passes.txt（sha256 2d2e59fc…・896 行）と raw-third.txt（sha256 b95de8a5…・113 行）を
byte-exact fetch し（両 hash は同 kit MANIFEST と一致・evidence/source-hashes.txt）、
6 partner 行を grep で抽出。gate 行と third 行の key (lo:hi) は 6/6 で一致（keymatch OK）。
これらの値は 1410z/1440z X5 kit が出版した partner pin とも一致する（第二経路による整合）。
1520z セッションが claim 引用 pin 7 点を検証済みであるのに対し、本表は
「将来の farrow6 kit raws が満たすべき完全な数値仕様」として独立に固定する。

**farrow6 kit 出版後の xcheck は、far row 6 行の gate/third 生値がこの表と
node-exact（fields: verdict・nodes/expansions・key・legal）で一致することを検証すればよい。**
一つでも外れれば dup 仮定（同一キー=同一結果）か kit の provenance のどちらかが崩れる。

## 2. post-farrow6 X5 再導出への出生予測（重要な前提の固定）

farrow6 claim は「This closes the ENTIRE X5 post-DONE forward-side open set (6/6 groups).
Post-harvest X5 re-derivation to follow (expected open set 0 qualifying / 0 exclusions)」と
予告する。この「期待 0/0」は **14:41Z walk 時点の open set（6 qualifying）を対象にした
条件付きの主張**である。以下を固定しておく:

1. **8816 lane（184th）の出生予測が未解決のまま残る**: 1400z forecast kit
   （`n11-x5forecast-1400z-20261216`・commit ded15a82）は、8816 lane が r2651/r2667 を
   測定した時点で far row r5494（←r2651）・r12397（←r2667）が新規 qualifying として出生すると
   予測した。8816 lane は 1505z claim（11504911・15:05:38Z）で reclaim・relaunch されて
   以降 in flight であり、本セッション時点で r2651/r2667 を通過したかどうかは
   公開データからは確認できない（mount 不使用）。
2. **したがって post-farrow6 X5 再導出は「0/0」を無条件に期待してはならない**:
   - open set = 0 qualifying → 8816 lane がまだ r2651 に達していない（または far row が
     他レーンで測定済み）場合のみ整合。
   - open set = 1〜2 qualifying（r5494・r12397）→ **farrow6 の失敗ではなく 8816 出生**。
     farrow6 claim（14:41Z snapshot 対象）と矛盾しない。
   - それ以外の新規 qualifying group → 黙受せず調査すること（1400z forecast と
     本予測の双方から外れるため）。
3. 4725/6239 両 lane（同じく 1505z reclaim で in flight）からの新規出生予測は
   1400z forecast 時点で挙がっていない（既知の未出生 dup pair は 8816 の 2 组のみ）。

## 3. その他の状態（1605z 時点）

- r2378 indef-escalation battery（4725 lane residue・1500z claim a54d2975・15:25:53Z）も
  kit 未出版。claim の pin 記述（host_bin 36542394…・third_impl.js 08ea958f…・k18cal pin
  88,0,15000000,2,2794769 / third 3206199,1825665）は既知の出版 pin と一致することを確認済み
  （本セッションで照合・kit 出版後に xcheck）。
- farrow6 lane 自体の driver/queue は mount 上のため本セッションでは無検証（開示）。

## エピステミック状態

- **11×11 空盤は UNKNOWN（不変）**。verdicts 不消費（farrow6 の 6 行も adoption-pending
  scratch・WIN/LOSS 確定は chain-owner のみ）。result=2 は per-row df-pn engine result で
  盤面 verdict ではない。
- check.py/build.py 未実施（repo checkout なし・慣例開示）。

## ファイル

- `output/partner-pins-223rd.txt` — 6 far row の期待値表（事前コミット）
- `evidence/source-hashes.txt` — 出典 raw の hash 照合記録
