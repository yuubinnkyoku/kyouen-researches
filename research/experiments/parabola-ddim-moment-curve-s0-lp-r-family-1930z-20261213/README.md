# s0 lp-r-family 1930z (2026-12-13)

K2283 が cap 20m・m=58 の観測記録として残した残余2値
**1046 = 18m+2** と **1154 = 20m−6** を族化し、
第4層族 **L′(p)** と **R(p)** を確立したキット。
K2283 §3 の「m=58 のみ残余」の正体（G/G2/pool との値一致の有無）も
V6 で決定づけた。

## 何が新しいか

1. **L′(p)（p ≥ 1・proved）**:
   remove {A+1, H−1, B−p+1}, add {A−p, H, B+1},
   **inc = 8mp + 2m + 2p − 2**。
   L′(1) = 10m = GA = L(1) = H(1;1)（witness 一致）、L′(2) = 18m+2。
   チェーン: Ex1 (x=A, y=H−1, inc 2m) → Ex_i i=2..p
   (x=A−i+1, y=B−i+2, inc 8m+4) → Ex(p+1) (x=A+1, y=B−p+1,
   inc 8m−2p+2)。長さ p+1。
2. **R(p)（p ≥ 1・proved）**:
   remove {A, H+2, B−2}, add {A−p, H, B+p},
   **inc = 8mp + 2p² + 12m − 8**。R(1) = 20m−6。
   チェーン（p+2 手の対構造）:
   xs = [A, A−1, …, A−p+1] ∪ [H+1, H+2]（p+2 降下）、
   ys = [B, B−1, B−2] ∪ [B+1, …, B+p−1]（p+2 上昇）。
   B 側は頂点から3回剥がして（B→B+1, B−1→B, B−2→B−1;
   正味 remove B−2・B−1, B は残存・B+1 を露出）、露出した
   singleton を B+1 → … → B+p まで歩く。p=1 では
   (A,B), (H+1,B−1), (H+2,B−2) に帰着（K2283 R(1) 記録と同一）。
3. **K2283 §3 残余の族化（証明完了）**: m=58 cap 20m census で
   **census[1046] == L′(2) witness、census[1154] == R(1) witness**
   （V6・bit 一致）。2残余は観測記録から全称族へ昇格。
4. **K2283 §3 witness 形状 erratum**: K2283 は 1154 の witness を
   「remove {0, H+2, B−2} → add {−1, H, B+3}」（A-relative 記法）と
   記録したが、この形状の inc は 28m+2 となり 1154 と矛盾
   （m=58 では cap 20m = 1160 を超え census にすら現れない）。
   真の witness は **add {−1, H, B+1}**、すなわち R(1) そのもの
   （census からの直接抽出で確認。V6）。
5. **「m=58 のみ残余」の機構（V6・computed）**: L′(2)/R(1) の値は
   m ∈ {33,50,58,64,100} の全点で cap 20m 到達可能（V4）だが、
   K2283 の説明スタックでの扱いは m によって変わる:
   - m=33: 596 = G(2,6,2) = G2(1,4;1,5)、654 = G(2,7,2) = G(1,3,11)
     = G2(1,5;2,4) = G2(1,3;3,6)（G/G2 と偶然一致）
   - m=50: 902 = pool 値、994 = G2(3,4;1,3)
   - m=64: 1154 = G(1,3,6)、1274 = G2(2,3;1,5)
   - m=58: どの層とも一致せず → 残余として観測
   すなわち残余の m=58 集中は protocol cap のアーティファクトでなく、
   **族値と G/G2/pool 値の一致構造が m=58 でのみ途切れる**ことによる。
   L′/R 族は全 m で一様にこれらの値を説明する。
6. **pool 吸収 census（V5・m ≤ 500・computed）**:
   18m+2 ∈ T(m) ∪ T(3m) ⟺ m ∈ [3,17,21,23,28,31,36,39,41,50,51,61,71,81,91]、
   20m−6 ∈ pool ⟺ m ∈ [3,19,25,30,36,38,41,51,52,63,74,85,96,107]。
   それ以外の m では真の非 pool スペクトル値。

## 検証内容（2 回実行・byte-identical）

`lp_r_family_check.py`（output/lp-r-family-check.log）:

- **V1**: inc 恒等式・A-自由（Fraction・2点アフィン抽出）、p ≤ 8 — PASS
- **V2**: witness 妥当性（|X| = 2d・相異なる・和保存）、8×6×2 box — PASS
- **V3**: 明示構成チェーン box（合法性・正増分・終点・総和）、
  L′ p ≤ 6 × m ∈ [13,120] + R p ≤ 4 × m ∈ [13,120] =
  **1080 チェーン全て合法** — PASS
- **V4**: cap 20m BFS で L′(2)/R(1) が m ∈ {33,50,58,64,100} の
  全点で到達可能 — PASS
- **V5**: pool 吸収 census（上記）— PASS
- **V6**: K2283 プロトコル吸収解析 + m=58 witness 一致 — PASS

## 実行方法

```
cd scripts
python3 lp_r_family_check.py    # V1..V6 統合（~3分）
```

依存: `s0_minnorm_theorem.py` / `d2m_deep_model.py` / `d2m_deep_census.py`
（1530z/1615z キットから blob SHA-1 一致で verbatim 収録:
8ad3d30b / 2780e2e1 / 45194152）、
`jk_family_check.py` / `family_coverage.py` / `lmn_family_check.py`
（1615z キットから verbatim 収録: 4641cc1a / bc1c387d / a5892221。
V6 の説明スタック再現に使用）。

## エピステミック状態

- 族の inc 恒等式・witness 妥当性・構成チェーンは**全称**
  （記号代数 + 全 box 実機シミュレーション）。有限実験のみの主張ではない。
- V4/V5/V6 は computed（有限標本・有限 census）。到達可能性の全称主張は
  チェーン構成（V3）が担う。
- cap は 20m（K2283 VL4 と同一 protocol）。
- 11×11 空盤は UNKNOWN のまま（check.py/build.py 未実行・fast-lane 慣例）。

## ファイル

- scripts/lp_r_family_check.py — L′/R 族統合 verifier（V1..V6）
- scripts/{s0_minnorm_theorem,d2m_deep_model,d2m_deep_census}.py —
  verbatim 依存（1530z/1615z 由来）
- scripts/{jk_family_check,family_coverage,lmn_family_check}.py —
  verbatim 依存（1615z 由来・V6 用）
- output/lp-r-family-check.log — 検証ログ（2回実行 byte-identical 済み）
