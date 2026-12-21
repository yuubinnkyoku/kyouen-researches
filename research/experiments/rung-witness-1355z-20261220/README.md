# rung-witness-1355z-20261220 — Rung Witness Theorem kit

2026-12-20 1355z セッション (fast lane s11・K2730 セッションの第 3 タスク)。
K2736 (Rung Witness Theorem) の再現コード・証明本文・検証出力。

## 内容物

- `PROOF.md` — 定理の全称証明本文 (定理 1 drop 不変性・定理 2 象限符号則・
  系 1 窓パターン・系 2 窓境界 = k=20 t* の解決)。
- `witness.js` — 検証ツール。
  - `node witness.js --k K --A A --B B`: 1 spot の全 rung 検査
    (box5 = 2·M_r の 6 drop 検査・象限予測との突合)。
  - `node witness.js --verify --out outputs/witness-1355z.json`:
    197 spot battery (k=3..23 × {ep−, ep+, 窓外} + pinned spot)。
- `model.js` — model_points/box5/cipow/rung_coords (s12-prescan kit と
  verbatim・sha256 56eaf81d…)。
- `outputs/witness-1355z.json` — battery 出力 (allOK true・15,774 drop 検査・
  2 回実行 byte 一致)。
- `MANIFEST-sha256.txt` — 全成果物の sha256。

## 主張 (詳細は PROOF.md・K2736)

任意の k ≥ 1・整数 A, B > 0・θ = arg(A+Bi) に対し、6 点集合
S_r = {両極} ∪ rung_r の 6 個の 5 点部分集合はすべて
box5 = 2·M_r = 2·N^k(|cos 2rθ| + |sin 2rθ|) を持ち、その値は
2rθ の象限により +2g_{2r} / +2f_{2r} / −2g_{2r} / −2f_{2r} と
同定される。窓パターン (k ≥ 3):

- ep− (θ ∈ (π/(4k−3), π/(4k−4))): r ≤ k−1 → +2g_{2r}、r = k → +2f_{2k}
- ep+ (θ ∈ (π/(4k−4), π/(4k−5))): r ≤ k−2 → +2g_{2r}、r = k−1, k → +2f

これが K2735 単原子達成則の達成側の構成的全称証明であり、
k=20 ep+ の観測遷移 t* ∈ (24.177768, 24.177772) の正体は
窓境界 cot(π/76) = 24.177770864938772 そのもの。

## 実行方法

```sh
node witness.js --k 22 --A 294 --B 11            # 単 spot 検査
node witness.js --verify --out outputs/witness-1355z.json  # battery
```

要件: Node.js (BigInt・ES2019+)。依存: model.js (同梱)。

## 検証概要

- battery: 197 spot × 全 rung × 6 drop = 15,774 検査・allOK true。
  pinned spot は出版 prescan (s38/s40/s42) の実 spot・k=23 は
  事前登録予測レーン (648/23 ep−・641/23 ep+)。
- 象限別内訳: +g 1858・+f 422・−g 206・−f 143。
- 決定性: 2 回実行で outputs byte 一致。
- 証明との独立性: PROOF.md は紙の上の代数証明・witness.js は
  独立の BigInt 実装 (model.js の box5/rung_coords を直接使用) による
  実装確認。
