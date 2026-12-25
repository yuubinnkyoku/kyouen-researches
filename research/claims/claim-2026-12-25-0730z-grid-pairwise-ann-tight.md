---
claim_id: claim-2026-12-25-0730z-grid-pairwise-ann-tight
session: 2026-12-25 0730z fastlane
status: CLOSED
created: 2026-12-25
items: [K3244]
---

# claim: ペアワイズ零化イデアル定理（ann = lcm ペアgcd）・位数恒等式・tight条件の完全特徴づけ・加群決定性（K3244）

## 目標

K3243 open_questions[0]「ord(τ|_K) = Gがtightになる条件の普遍特徴づけ」
を解決する。またK3243 C1の証明が片側しか使っていなかった
ann | lcm_{r<s} gcd(cof_r, cof_s) を等式に強化し、位数・半単純性・
τ=id境界をペアワイズに読み直す。さらにペアワイズgcdが加群K全体を
決定するか（annより強い問い）を検証する。

## 主張（仮番号 K3244・全称・任意k≥2・任意gcd・任意パリティ）

1. **PAT**: ann(K) = lcm_{r<s} gcd(cof_r, cof_s)。
   補題L1（second-max = max_{r<s} min）とK3239の分類から。
   3ルート照合: 閉形式値・純多項式・直接核の最小多項式。
2. **POI**: ord(τ|_K) = lcm_{r<s} ord(x mod gcd(cof_r, cof_s))。
   行列位数+約数最小性で直接照合。
3. **TIGHT**: ord = G ⟺ Gの各素数pにwitness
   （奇素数p: p^{E_p} | d_φなるφがどこかのペアgcdを割る。
   p=2: ⌈log₂ v_φ(gcd)⌉ = Aなるφとペア）。
   per-primeでv_p(ord)の精確値も予測・全ケース一致。
4. **FULL**: g_r = 1なら常にtight（3649タプルセンサスで確認）。
5. **C4**: ペアワイズgcdの多重集合がKの不変因子分解全体を決定
   （三角形数再構成・annは決定しないのでPATより真に強い）。
6. **系**: 半単純 ⟺ 全ペアgcd無平方・τ = id ⟺ 全ペアgcd ∈ {1, x+1}。

## 検証

- core 3728ケース（K3243キットと同一ケース空間・行列アンカー付き:
  H(T) = 0・per-φフラグジャンプ・T^ord = I+約数最小性・dim回帰）
  + EXT 2072ケース（追加タプル）+ FULL 3649タプル。
- C4再構成17704 per-φチェック全一致。
- K3243センサス再現: tight 1900/3728が完全一致（ordをペアワイズ
  ルートで計算した独立な整合アンカー）。
- 決定的（byte-identical再実行）・stdlibのみ・約0.4秒・exit 0。

## エピステミック開示

- 分類はK3239の定理。PATはK3239+L1の係で、等式化・POI・TIGHT・
  FULL・C4が新規。
- 不変因子の多重度はペアワイズ式としては与えられない（C4の再構成
  経由のみ）。census統計（素数2の脆さ・218/1件等）は有限データ。
- K3239の残open（軌道構造・生成元・τ不変補空間）には不触。
- 11×11空盤のUNKNOWN不変・verdictsの消費なし。
- repo checkoutなしのため check.py / build.py は未実施（慣例開示）。
- セッション中のサンドボックスリセット（07:31Z）で最初のビルドが
  消滅。検証器をゼロから再構築し、全数値はリセット後のクリーン実行。
- q点版・固定幅盤・r人対戦・d次元版には未到達（open_questionsに記録）。


## CLOSE (2026-12-25 0730z)

- 出版完了: commit 45b9b51b（main・単一コミット9ファイル）。
- fetch-back照合: 9/9 byte-exact一致（README 11860・verify.py 34007・
  verify.json 40818・verify.log 153・MANIFEST-sha256 403・
  MANIFEST-dependencies 442・K3244 item 9367・claim 1685・log 3014文字）。
- K item: research/knowledge/items/K3244-grid-pairwise-ann-tight.md
  （status: proved・resolves-open K3243 open[0]・extends K3239/K3243・
  related K3238/K3241）。
- 検証: core 3728（K3243同一ケース空間・tight 1900再現）+EXT 2072+
  FULL 3649タプル ALL PASS・C4再構成17704・決定的・約0.4秒・
  stdlibのみ・exit 0。
- 新規主張: PAT（等式化）・POI・TIGHT（K3243 open[0]解決）・FULL・
  C4（ペアワイズgcdによる加群決定・annより真に強い）。
  分類はK3239帰属のまま。
- 環境開示: セッション中のサンドボックスリセット（0731Z）で
  最初のビルドが消滅・検証器はリセット後にゼロから再構築し
  全数値はリセット後のクリーン実行による（README/logに開示済み）。
