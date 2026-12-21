# 2026-12-20 1355z claim (第 3 タスク): 単原子達成則の witness 構造の解明と全称証明

## Status: CLOSED (2026-12-20 1355z セッション完了・K2736)

K2735 出版後の未解決事項 (s42 log 次回レジュームに記録):
「k=20 ep+ 窓内遷移の正体 (どの subset が +2g38 を達成するか・
t* の理論値)」を解決し、単原子達成則の達成側を全称証明する。

## 事前状態 (実行前・s42 log より)

- 単原子達成則は k=6..23 有限 probe (18 連続 ladder 点・違反 0) で
  [COMPUTED]/[CONJECTURED]。k=20 ep+ のみ窓内遷移
  t* ∈ (24.177768, 24.177772) が観測され、正体不明。
- witness の特定は未着手 (singleprobe は達成形式の計数のみで
  subset の特定機能なし)。

## 実行内容と結果 (CLOSED 時点)

1. **witness 特定**: +2g38 の witness は 6 点集合 {両極 ∪ rung k−1}
   の 6 個の 5-subset すべて (k=20..23 両窓で同一パターン)。
   さらに全 rung に拡大: 各 rung r の 6 点集合 {両極 ∪ rung r} の
   6 個の 5-subset はすべて同一値 box5 = 2·M_r を達成
   (k=20/21/22 両窓全 rung で確認)。
2. **全称証明 (PROOF.md)**: rc[r] = N^k·e^{−2irθ} より
   M_r = N^k(|cos 2rθ|+|sin 2rθ|)、rung 4 点の (u,v) ペア構造
   {(Q,P),(P,Q),(−P,−Q),(−Q,−P)} より任意の 1 点 drop 後も
   一方の座標が ±M_r を残し box5 = 2·M_r (drop 不変性)。
   象限符号則: Q1 → +2g_{2r}・Q2 → +2f_{2r}・Q3 → −2g_{2r}・
   Q4 → −2f_{2r}。窓パターン (ep−: r≤k−1 g, r=k f・
   ep+: r≤k−2 g, r=k−1,k f) は区間計算で従属。
3. **k=20 t* の解決**: t* = cot(π/76) = 24.177770864938772 =
   ep−/ep+ 窓境界そのもの (観測 bracket 内・prescan38-remote.json
   ep+ tRange 上端と厳密一致)。「窓内遷移」「ep+ の G 層」は
   窓ラベルの誤り (387/16 は ep− 側 spot)。
4. **機械検証**: witness.js 197 spot × 全 rung × 6 drop = 15,774
   検査 allOK true・象限予測と BigInt 同定全一致・2 回実行 byte 一致。
   pinned spot: 出版 prescan の 387/16, 411/17, 465/19, 471/19,
   294/11, 449/17 + k=23 予測レーン 648/23, 641/23 (事前登録予測
   ep− G-pattern・ep+ F-pattern と定理から直接一致)。

## 成果物

- K2736 (定理 RUNG-WITNESS・[PROVED])
- kit research/experiments/rung-witness-1355z-20261220/
  (PROOF.md・witness.js・model.js・outputs/witness-1355z.json・
  README・MANIFEST)
- log research/log/2026-12-20-rung-witness-1355z.md
- K2735 への追記 (窓内遷移の解釈訂正・K2736 への relation)

## エピステミック状態

- 定理 1 (drop 不変性)・定理 2 (象限符号則)・系 1 (窓パターン)・
  系 2 (窓境界 = t*) は [PROVED] (全称・k ≥ 1・A,B > 0)。
- n = k の正確性・below 分類は有限列挙のまま (本 claim の範囲外)。
- 11×11 空盤 UNKNOWN (不変)。verdicts 不消費。
