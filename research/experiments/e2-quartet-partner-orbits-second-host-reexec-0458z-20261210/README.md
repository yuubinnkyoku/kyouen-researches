# e2-quartet-partner-orbits-second-host-reexec-0458z-20261210

K1957キット `e2-quartet-partner-orbits-20261209` の第二ホスト再実行。普遍partner軌道定理
（quartet参加全分岐の無限原始partner族・ε^{m_L}議論・neg(5,4)完全分類・pair-2側の明示的
次partner・24新quartet・マスター恒等式普遍系）を、原キットと別ホスト・別プロセスで再現した。

## 再実行対象と手順

- 対象スクリプト: `quartet_partner_orbits.js`（原キット正本、sha256=f7898aee…、改変なし）
- 入力: `branches_110.txt`（sha256=e9935149…、K1947正本と同一bytes、S0でFNV-1a64=aec548e3ef2e41a9を内部再検証）
- 実行: `node quartet_partner_orbits.js` を2回（同一ホスト・別プロセス）。各回 約4分18秒。
  pass1はbit上限400k bits、pass2はステップ上限3×10⁶（4中心のCF超過は正記録）。

## 結果（すべて原出版と一致）

- run1 == run2 == 原キット出版ログ `output/quartet_partner_orbits.log`（72,618 bytes・361行）:
  **byte-exact**（timing-free出力のため正規化不要）。
  sha256 = 69acc224abbcba4c57de214cc413d2ed447029915f271d08bf91665217ce5a83（原MANIFEST pinと直接一致）。
- TOTAL_OK=1259・TOTAL_BAD=0・RESULT: PASS を両回で再現。
- 内容: S0 provenance（FNV一致）→ 12中心のCF単位・k=1..3 partner検証（24新quartet）→
  K1953出版単位U1/U2・Q1/Q2軌道span桁数アンカーのbyte-exact再生成 → 種quartet10組再検証 →
  neg(5,4)完全分類（4軌道・メンバー0..15） → ウォークbad集合空（8中心）→ 超過4中心の正記録。
- node stderr警告行（UNDICI-EHPA実験的警告）は出版ログに含まれず、比較対象外（原キットと同じ扱い）。

## 独立検証可能性

- 本キットの `output/run1/`・`output/run2/` は生のstdout そのまま。原キットのスクリプト・入力・
  MANIFEST pinを変更せずに再取得し、第三者も同一手順で再現できる。
- 検証記録: `verify/determinism-check.txt`（3者比較のcmp結果）、`verify/staging-pins.txt`（入力・出版のpin検証）。

## エピステミック状態

- 11×11空盤の勝敗は **UNKNOWN**（本キットはquartet構造の再現確認であり、勝敗判定を消費しない）。
- verdictsは不消費。WIN/LOSS判定は連鎖所有者の専権。
- check.py/build.py未実行（repo checkoutなし・慣例開示）。
- パソコン到達不可（scheduled task実行）。
