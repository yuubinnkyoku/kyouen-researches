# 2026-12-03 w124 続行 — 全モード回帰スイープ（43 モード 0 違反）・f-collapse 新規 2 実例（50≡10・54≡18）・K1622 flag 証明記述の修正・dead_f 完全表

## 実行内容

w124 push・fetch-back 42/42 byte-exact の後、同一実行内で継続作業として
(1) w124.js による全 CFG モード回帰スイープ、(2) 新規 f-collapse の
構造検証、(3) K1622 の flag 証明記述の修正、(4) dead_f 完全表の
機械可読化、を実施。

## 1. 全モード回帰スイープ

43 モード（f=10..57 から 12/21/22/23/24/28 を除く）× 4 チャンクを
w124.js で再実行。**全モード 0 違反**・公表値 15 件（w114–w123）
すべて再現・dead4 = 4,714 が全モードで一致・d11 較正 byte-identical。
CFG 外の 6 f 値は公表出力から再集計（dead₁₂ = 6,527・dead₂₁ = 1,507・
dead₂₂ = 5,658・dead₂₃ = 36・dead₂₄ = 6,587・dead₂₈ = 6,252）。
**f=10..57 の 48 値の dead_f がすべて確定**
（results/dead_f_series_k57.csv に反映）。

## 2. f-collapse 新規 2 実例

- **f=50 ≡ f=10（dead 5,898）**: k 行別 108/108・killer source
  （s2 1,306・b3 1,177・b11 243・s5 72A+21B）・C(5) = 517 まで完全一致。
- **f=54 ≡ f=18（dead 6,199）**: k 行別 108/108・killer source
  （s2 1,270・b3 1,443・b7 346・b19 60）・C(5)/C(13)/C(37) まで完全一致。

積型不変性（f→f·p）の条件を w120 の miss-window 補題 MW の一般化
として定式化: (i) 増深円筒の k-窓が [4,57] で空、(ii) 新衝突候補が
合成数または空窓。正実例 5→25・9→27・16→32・10→50・18→54、
対照（非不変の実例）15→45・24→48・22→44。詳細は K1623。

## 3. K1622 の訂正（flag v₂-のみ依存の証明記述）

K1622 当初版の「flag_f は 2^{v₂(f)+1} | d の固定合同条件」は
不正確で、エンジン forcingFlag の直接確認により正しくは
「pin 位置の d が 4|d（npgl）／2|d（gsplit）を持つか、
2 以外の素因数 p を持ち p ≢ 1 (mod 2^{v₂(f)+1})」。
f 依存が m = 2^{v₂+1} のみである点は不変のため、v₂-のみ従属の
結論・数値表はそのまま成立。K1622 を修正済み。
w124 proof.md §10 は実験時の一次資料として原状維持
（AGENTS.md: experiment は現在の status に合わせて書き換えない）。

## 反映

- knowledge/items/K1622-f48-f57-death-structure.md（flag 記述修正）
- knowledge/items/K1623-f-collapse-extension-sweep.md（新規）
- results/dead_f_series_k57.csv（新規・f=10..57 の 48 値）
- 並走との重複: K1623・results CSV の空きを push 時点で確認。
