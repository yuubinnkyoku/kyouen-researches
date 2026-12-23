# oddq-bridge-2215z-20261223 — ブリッジ恒等式・接線 t 値予想キット

奇素数 q ノルム模型(W(3,q)、σ = Coxeter トーラス)の高速レーン成果キット。

## 主結果

1. **K3111 ブリッジ恒等式(証明つき・全称)**: 任意の非拡散線 ℓ の
   正規化基底 (u,v₂) に対し
   **t(ℓ)² − N(m²) = 4D²(A²+BC)**
   (t = Tr_K(nn^q−4Nu·Nv^q)/2 は線 t 値、A,B,C は K3077 デッキ係数、
   m² = τ²τ_K²、D = g2−g2^q)。χ_q(D²) = −1 より
   **χ_q(t²−N(m²)) = −χ_q(A²+BC)**。
   K3077 Thm SZ と合わせて線レベル二分法
   「双璧 ⟺ χ_q(t²−N(m²)) = +1」が従い、**K3099 の watch item
   (A²+BC と t²−N(m²) の平方類の正確な関係)を閉じる**。
   証明は純代数(判別式補題 DISC・K 上の展開・D 因子分解)で
   有限計算に依存しない。M-対 rep 線に限定されず任意の非拡散線で成立。
2. **K3109 接線 t 値予想(未証明・q≤31 検証済み)**: 非対称 M-対
   rep 線 j の接線類対 τ_j は t_P(τ_j) = t_j を満たす唯一の類対。
   τ 全単射(2210z キットで証明済み)と R4 から、t 値マッチングの
   一意性・{t_P} = 非対称線 t 集合・双璧線 t = χ=+1 側も従う。
   K3111 と合わせると K3077 Thm SZ から K3099 Lemma TWIN を導く
   条件的別証明路線になる。

## 副産物(ネガティブ結果・独立検証)

- **δ 積の文字公式は不成立** (prodhunt.py): δ_{P,j}·δ_{Q,j} は
  (α,β) = (c_P(j), c_Q(j)) の関数でも χ_q(t_j−t_P), χ_q(t_j−t_Q) の
  関数でもない(q=5,7,11,13 で反例)。半ビットのキャリー構造は
  積でも残る。
- **2210z Theorem SK の独立検証** (parity_check.py / parity_check_fast.py):
  行 j 単独の不能性法則「不能 ⟺ τ_j ∉ S かつ |S| 奇数」(P1)・
  偶数 |S| は単一行 kill なし(P3)・τ 全単射(P4)を別アルゴリズム
  (記号全列挙 / サブセットマスク DP)で q≤19(全 S 全列挙)・
  q=23,29,31(全 S、DP)にわたり再確認。2210z キットの DFS とは
  独立の実装。P2(C' 本体)は K3078 で検証済みのため本キットでは
  再実行していない。

## 再現コマンド

```sh
# キットルートから(kit root = この README のあるディレクトリ)
python3 scripts/delta_probe.py 5 7 11 13 17 19        # bridge + tangent データ q≤19
python3 scripts/delta_probe.py 23 29 31              # 大きい q(出力先注意・下記)
python3 scripts/bridge_all_lines.py                  # 全非拡散 rep 線での一般形 q≤17
python3 scripts/parity_check.py 5 7 11 13 17 19      # P1-P4 全 S 全列挙
python3 scripts/parity_check_fast.py 23 29 31        # P1/P3/P4 マスク DP
python3 scripts/prodhunt.py 5 7 11 13                # δ 積反例データ
```

注意: `delta_probe.py` は常に `outputs/delta_probe_main.json` に書く。
q=23,29,31 を流すと既存の q≤19 出力を上書きするため、公開時は
出力を `outputs/delta_probe.json` に移して分離した(今回の教訓:
`outputs/probe_2331.log` 参照)。再現時は q≤19 を先に流してから
q≥23 を別ファイルに退避すること。

依存(同梱): oddq_norm_model.py, oddq_norm_model_fast.py,
oddq_census_q19.py(2015z キットと byte-identical、sha256 は MANIFEST 参照)。

## 出力

- `outputs/delta_probe_main.json`: q∈{5,7,11,13,17,19} の
  bridge(bridge_ok, A, B, C, Lam, chi)・tP・epsP・tang・sec データ。
- `outputs/delta_probe.json`: q∈{23,29,31} の同じデータ。
- `outputs/probe_2331.log`: q=23,29,31 実行ログ(全 PASS)。
- `outputs/parity_check.json`: P1-P4(q≤19、全 S 全列挙、全 True)。
- `outputs/parity_check_fast.json`: P1/P3/P4(q=23,29,31、全 True)。
- `outputs/prodhunt.json`, `outputs/prows_q*.json`: δ 積反例データ。

## 証明

`notes/bridge-proof.md`(英語): 補題 DISC・展開恒等式・D 因子分解・
χ_q(D²)=−1・系(二分法の融合)まで。有限計算は検証としてのみ言及。
