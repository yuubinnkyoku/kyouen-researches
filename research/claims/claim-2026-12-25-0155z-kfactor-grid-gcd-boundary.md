---
claim_id: claim-2026-12-25-0155z-kfactor-grid-gcd-boundary
session: 2026-12-25 0155z fastlane
status: CLOSE
created: 2026-12-25
items: [K3236]
---

# claim: K3236 k因子gridのgcd≠1境界の全称定理（奇数・多重度≤2）

## 出版内容

K3236「k因子gridのgcd≠1境界の全称定理（奇数・多重度≤2）」:
- 主張1: n_1,…,n_k がすべて奇数≥3・k≥2・どの値も3回以上現れないとき、
  grid_k(E_{n_1},…,E_{n_k}) がcyclic同値 ⟺ n_r がpairwise coprime
  （証明つき・Lemma 1-7）。
- 主張2: n_r がすべて互いに異なるとき Aut(grid_k) = Π_r S_{n_r}。
- K3233がconjectureとして残したk≥3方向の解決（多重度≥3の残余は
  4タプルで計算完備・全称はopenと正直に記録）。
- 付随: 双対補題の修正（G_k^⊥ = Z_k⊕span{J} は全k≥2で成立・
  Z_k = ker ∂ = ハイパーグラフサイクル空間・K3233ログの線和混同の
  診断修正）、ペアカウント公式 c(x,y) = 2^{d−1}Π_{等軸}n_s − 1、
  スライス排除引数、混合軸置換排除の独立証明、次元ルート2タプル・
  重量分布ルート8タプル（Aut定理不使用の独立ルート）、混合σ全列挙
  census 3タプル。
- U1-U8 ALL PASS・決定的（再実行でJSON byte-identical）・~5秒・
  exit 0・stdlibのみ。

## 検証手順

1. research/experiments/kfactor-grid-gcd-boundary-0155z-20261225/ の kit を
   クローンして cd outputs && python3
   ../scripts/kfactor_noncyclicity_verify.py を実行。期待: RESULT: ALL
   PASS・exit 0・~5秒。
2. outputs/kfactor_noncyclicity_verify.json が MANIFEST-sha256 の値と
   一致するか確認。
3. 証明（kit README・Lemma 1-7）を独立に読んで検証。特に:
   - Lemma 1: 双曲平面和がk部ハイパーグラフの頂点関数であること
     （∂w の (r,i)係数 = h_{r,i}(w)）と rank = Σn_r − k + 1。
   - Lemma 4: ペアカウントの数え上げ（x'の範囲・重複計上・除外）。
   - Lemma 5: ≡_r = D_s閉包の言明と π(≡_r) = ≡_{σ(r)}。
   - Lemma 6: スライス軌道引数（L = F・m = ν²の強制）とK3233黒箱の
     適用条件（ν≥3・ν²奇）。
4. U3bの(3,5,7)復元チェック: cのみから復元したequiv_rが真の座標同値
   と一致することのロジック確認。

## CLOSE 条件

- kit再実行がALL PASSで、JSON sha256がMANIFESTと一致し、証明
  Lemma 1-7にギャップがないこと。

## 備考

- 同一セッション（0155z）の第2成果（K3233に続く）。K3233のconjecture
  を直接解決。
- 11×11の状態はUNKNOWNのまま（verdictsは消費していない）。
- openとして残る: 多重度≥3の全称、繰り返しサイズでのAut決定、
  偶数を含む一般分類。
- 番号について: 0245z並走セッションが仮番号K3234（偶数系2因子全称）・
  K3235（k=3定理化）をclaim OPEN済みのため、本項はK3236として出版。
  彼らのK3235とk=3特殊化が重複する点はK項目のrelationsに明記済み。
