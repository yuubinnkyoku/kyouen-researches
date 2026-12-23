# oddq-zkill-2007z-20261223 — デッキ対合による Theorem S・SZ 証明と C' 剛性検証

奇素数 q ノルム模型(W(3,q)、σ=Coxeter トーラス)の高速レーン成果キット。

## 主結果

1. **Theorem S(分割均一性)・全称証明**: クラス写像 φ_L のデッキ対合
   ι_L = (Ar+B)/(Cr−A) ∈ PGL₂(GF(q)) がノルム形式の根を常に交換する
   (Lemma SWAP: B·N_u = A·n + C·N_v、形式恒等式)ことから
   N(r)/G(r) ≡ κ' = (A²+BC)⁻¹(定数)。よって全クラスの分割文字は
   σ(L) = χ_q(A²+BC) で一定。
2. **Theorem SZ(σ 二分法)・全称証明**: σ(L)=+1 ⟺ ι 双曲型 ⟺ 接線クラス
   2 個 ⟺ 非対称 M-対、σ(L)=−1 ⟺ 楕円型 ⟺ 0 個 ⟺ 双璧 M-対。
   K3067/K3071 で未解決だった非対称側が閉じた。
3. **C' の剛性化と独立検証**: 全非対称行 σ=+1(証明済み)のもとで
   z-系は純組合せの不能性問題になり、全非空混合 S への厳密 DFS で
   q ∈ {3,5,7,11,13,17,19,23} すべて kill を確認(killed_all=True、
   census 交差検証とは独立なアルゴリズム)。
4. **C' 検証の q≤31 拡大(2115z)**: 同一ロジックのランナー
   `zkill_q29run.py` で q=29(32767 集合・451.4秒)と q=31
   (65535 集合)の C' DFS を完走し、killed_all=True を確認。
   single-row kill が 2^h−2 集合・multi-kill が S=全ペアのみ、
   という構造パターンは q=29/31 でも同一。C' の有限検証範囲は
   **q ≤ 31**(2015z 時点の「q=29,31 は構造検証のみ」から拡大)。

詳細な証明: `notes/zkill-structure.md`。

## 再現コマンド

```sh
cd scripts
python3 zkill_analysis.py 3 5 7 11 13 17 19 23   # S1-S8 + C' DFS (約10秒)
python3 deck_analysis.py 5 7 11 13 17 19 23 29 31  # D1,D2,T1-T4 (約5分)
python3 zkill_q29run.py 29 31                     # C' DFS q=29/31 (約30分)
```

- `zkill_analysis.py`: S1(双璧 Δ≡0) S2(profile) S3(分割均一) S4(結果式
  Res=X²−YZ、case B 含む) S6(単一ペア kill) S8(割線クラス文字公式
  c_P(j)=i_P ⟺ ε_Pχ_q(t_j−t_P)=+1) + C'(z-系 DFS)。
- `zkill_q29run.py`(2115z): zkill_analysis.py と同一ロジックに
  進捗 print と per-q JSON 出力(do_Cprime=True 固定)を追加した
  q=29/31 用ランナー。
- `deck_analysis.py`: D1(SWAP 恒等式) D2(κ'=(A²+BC)⁻¹) T1(N/G∈GF(q))
  T2(ψ の一定性と不動点値) T3(不動点=接線クラス、非対称2/双璧0)
  T4(σ と M-対型の一致)。全ケース SWAP。
- 依存: `oddq_norm_model.py`(GF(q⁴)・幾何) `oddq_norm_model_fast.py`
  `oddq_census_q19.py`(structure()・apply_patch)。

## 成果物

- `outputs/zkill.json`: q ∈ {3,5,7,11,13,17,19,23} の S1-S8・C' 結果
- `outputs/deck.json`: q ∈ {5,7,11,13,17,19,23,29,31} の D1,D2,T1-T4
- `outputs/zkill_q29.json`, `zkill_q31.json`: q=29,31 の完全結果
  (S1-S8 + C' DFS、2115z に完全版へ上書き)
- `outputs/zkill_q2931_run.log`: 2115z の q=29/31 C' DFS 実行ログ
- `notes/zkill-structure.md`: 証明と未解決

## 結果の位置づけ

- 全称定理(Theorem S・SZ): 証明付き。有限検証は機械確認として併記。
- C'(z-kill): q ≤ 31 の有限完全検証(DFS)・census 交差検証(K3067)。
  全称証明は未解決(δ 半ビットの閉形式が鍵)。q=29/31 の
  δ・sigma_t テーブルが閉形式探索の素材。
- 11×11 巨大探索(長期レーン)への接続: Theorem SZ により長期レーンの
  root 証明で「非対称行 σ=+1」を仮定不要にできる。
