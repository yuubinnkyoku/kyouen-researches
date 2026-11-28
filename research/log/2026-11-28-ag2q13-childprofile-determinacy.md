# 2026-11-28 高速レーン — AG(2,q) 子profile決定性の q=13 境界 (K1407 仮採番)

- 実験: `research/experiments/ag2q13-childprofile-determinacy-20261128/`
- 流れ: 宣言 `d9e51f97` (HEAD pin `f0d60c57`・publish-then-execute・単一オーナー・
  宣言前scratchは単一実装Cの全q実行として開示) → kit+K1407 `0435ef4f`
  (fresh 2連続実行が全q全出力 byte-identical・scratchとも一致) →
  fetch-back 24/24 byte-identical。本logが完了記録。

## 結果 (有限全計算・錐 F={0,1,q}・一般qへの外挿なし)

1. **K3 (子profile多重集合のみ) は q=13 で決定性が崩壊**:
   5,126クラス中 混合2クラス・計 904,344 位置 (G∈{0,1})。
   K1405 addendum「子profile多重集合のみで決定 (q=5,7,9,11 混合0)」の
   q=13 有限反例。
2. **混合の機構 (完全説明)**: 両クラスとも全子の profile が同一 {10:1}
   の縮退ケース。(k=8, M={10}) の G=0 群と (k=9, M={10}) の G=1 群が
   同じ子profile多重集合を持つ。G は単一Mパリティ (K1298) G=(10−k)%2。
   K1=(k,·) 混合0・K2=(M,·) 混合2 のまま → 分岐の本質は k。
   この2クラスは kM では純粋クラス (8|10=G0のみ・9|10=G1のみ) 間の衝突。
3. **I=(k,M,子profile多重集合)・K4=(k,M,子profile集合) は q=13 でも混合0**
   (5,134・4,908クラス)。多重数すら不要。q≤11 の「子profileのみ」から
   q=13 の「(k,M)+子profile」への決定性担い手の交代。
4. **K1405 補題の強化形**: キャップ位置の sechist は k 単独の関数
   (hist[2]=C(k,2), hist[1]=k(q+1)−2C(k,2))。q≤11 全位置で直線掃引と
   機械一致。q=13 では E==kM (93/33/1,589,600)。
5. **手法: profile の割り算漸化式**
   Σ_{p∈add(S)} profile(S+p)[t] = (t−k)·profile(S)[t] を導入し、
   出版サブマスク全列挙法 (139,215,232 lookups) の in-place 減算で
   q13 錐 10,845,290 位置を全数検証 (0違反・非整除0・fail-closed)。
   以後の大錐 (q=17等) のキー計算に再利用可能。

## 較正・検証

- q=5,7,9,11: 出版 K1405 kit shallow (py) + node_q11 (node) の12キー全項目完全一致・
  スペクトラム kit cone JSON と基礎統計一致。
- q=13: 出版 q13 kit node2 と cone_size/max_g/cone_maximal_counts/
  positions_by_k_g/signature_g (93クラス完全一致)/mixed_signatures (33)/
  parity 0 完全一致。事前登録値 (宣言) と fresh が完全一致。
- zig cc 0.13.0 tarball sha256 pin `d45312e6…` 一致。

## レジューム (着手前に必ず最新main再取得・hourly並走注意)

- 高速レーン次候補:
  (a) K3 崩壊の一般化: 縮退「全子同一profile」クラスの q=17 での増殖予測
      (割り算漸化式で q17 錐が計算可能かは要評価・KM メモリが律速)。
  (b) K1405 レジュームの「子profile集合がGを決めるメカニズムの一般証明」は
      K3 崩壊により (k,M) 併用版に修正が必要 (q=13 反例の構造
      = 単一Mパリティ衝突 が手がかり)。
  (c) maxG 系列 (1,1,2,2,3,3,5) の q=17 (別実装・長期寄与)。
- K1407 は仮採番 (統合時に衝突解消)。
- 作業tree `/
home/user/work/kfast13/` は環境リセットで消滅し得る
  (kit は main `0435ef4f`・MANIFEST sha で再取得可能・
  cone_keys13.c から約2分+各q数秒で全出力再生成)。
- 標準11×11空盤・19 central-reply roots・二石root {60,27}・第三手 {100,108}・
  S2・全closure class は全時点 UNKNOWN・verdict 不消費 (本成果は bookkeeping のみ)。

## Addendum (同日追記)

- アドオン宣言 `DECLARATION-addendum.md` (`9bf66fb5`) → kit追記 + K1407更新 +
  本追記。縮退「全子同一profile」掃引: q≤11 は 2/2/9/15 群
  (7/240/4,471/107,457 位置) で **k 衝突 0**、q=13 は 31 群
  (1,829,283 位置) 中 **ちょうど 2 群が初めて k 衝突** (子 profile {10:1}・
  (k=8,G=0)/(k=9,G=1)・904,344 位置 = K3 混合 2 クラスの全体)。
  K3 崩壊の機構が「縮退配置内の初めての k 衝突」として完成。
  fresh 2連続実行 byte-identical・verify_addendum.py 全ゲート PASS
  (宣言の事前登録値と完全一致)。
