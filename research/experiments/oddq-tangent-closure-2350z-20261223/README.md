# oddq-tangent-closure-2350z-20261223 — 接線 t 値クロージャーキット (K3109 → proved)

奇素数 q ノルム模型(W(3,q)、σ = Coxeter トーラス)の高速レーン成果キット。

## 主結果

**K3109 接線 t 値(証明つき・全称)**: 2215z セッションが conjectured
で出版した接線 t 値予想は、**出版時点で既に証明済みだった
K3052 Thm B + K3071 Lem 2.2 / Thm 2.3 / Cor 2.4 / Thm 4.1 の直接の系**
だった(2215z はこの閉包を見落としていた)。導出チェーン:

- K3071 **Lem 2.2**(接線判定): 非拡散線 L と類 i(ペア P)に対し
  D_{c(P)}(L) = 0 ⟺ t(L) = t_P。T1(profile(i)+profile(d−i)=2)より
  ペア P が L に接する(両類が接する)⟺ t(L) = t_P。
- K3052 **Thm B**: 非対称 M-対 rep 線 j の接線類対 τ_j は存在して
 ただ1つ。双璧 M-対は接線なし。
- よって **(i) t_P(τ_j) = t_j**(τ_j の両類が j に接するので
  Lem 2.2 で t(j) = t_P(τ_j))、**(ii) 一意性**(t_P はペア上単射
  = R4)、**(iii) {t_P} = 非対称 rep 線の t 集合**(K3071 Thm 4.1:
  非対称 M-対 ↔ {t_P} 全単射、t は M 不変)、**(iv) 双璧線の t 値
  = GF(q)∖{t_P} = χ=+1 側**(Thm 4.1 + K3111 線レベル二分法)。
  K3109 の4項目がすべて系として閉じる。
- 副系: **τ 全単射**(2210z キットの定理)の独立再証明。
  (i)+(ii)+Thm 4.1 から j ↦ τ_j は非対称 rep 線(=(q+1)/2 本)と
  類対(=(q+1)/2 個)の全単射。
- 副系: **K3099 Lemma TWIN の第2の独立証明**。
  K3077 Thm SZ(双璧 M-対 ⟺ χ_q(A²+BC)=−1)+ K3111
  (χ_q(t²−N(m²)) = −χ_q(A²+BC))+ K3109 (iv) ⟹
  双璧 ⟺ χ_q(t²−N(m²))=+1・{t_P} = χ=−1 側。
  K3099 の直接証明(ノルム1トーラスのトレースファイバー)とは
  独立(デッキ側 2×2 小行列式ルート)。

## 独立再導出(トレース形式判別式)

K3051 (2.3)/K3071 Lem 2.2 の K 値 D_c ルートと独立に、GF(q) トレース
形式の判別式で接線判定を再導出した(notes/tangent-closure.md §3)。
非拡散線 ℓ の正規化基底 (u,v₂)、A=Nu, B=n, C=Nv ∈ K に対し

- 交点二次形式 q_i(r,s) = Tr((Ar²+Brs+Cs²)/c_i) の判別式
  **disc_i(ℓ) = Tr(B/c_i)² − 4Tr(A/c_i)Tr(C/c_i)** について

  **(D) disc_i(ℓ)·N(c_i) = 2(t(ℓ) − t_P(i))** in GF(q)

- 証明は純展開5行: Tr(x)²=Tr(x²)+2N(x)、Tr(y)Tr(z)=Tr(yz)+Tr(yz^q)、
  c_i^{q−1} = −ζ^i、B²−4AC = m²(K3111 Lemma DISC)。
  K3051 (2.3)/K3071 Lem 2.2(φ_t(s_P)=2(t−t_P)s_P)と正規化違いで
  同値。**新定理ではなく独立別導出**として位置づける。
- 系: 接線 ⟺ disc_i=0 ⟺ t=t_P(i)(トレース形の Lem 2.2)、
  profile[i] = 2[χ(disc_i)=+1]+[disc_i=0] から K3071 Thm 2.3 の
  文字公式(ε_P = χ_q(2)s_P^{(q+1)/2} = χ_q(2)χ_K(c_i))も再導出。

## 検証(独立実装・全非拡散線軌道)

verify_disc_identity.py は **rep 線でなく全非拡散線軌道**(各 M-対
の両軌道)× 全 q+1 類で、q∈{3,5,7,11,13,17,19,23,29,31} を検証:

| チェック | 内容 | 結果 |
|---|---|---|
| D | (D) 恒等式(等式レベル・全軌道×全類) | 全 q True |
| T1 | 接線類集合 = {i : t_P(i)=t(ℓ)} = {i : profile=1} | 全 q True |
| T2 | profile[i] = 2[χ(disc)=+1]+[disc=0] | 全 q True |
| T3 | 双璧は接線なし・非対称の接線集合={i,d−i} | 全 q True |
| T4 | t の正規化基底独立性 | 全 q True |
| setEq | {t_P} = 非対称線 t 集合(Thm 4.1) | 全 q True |
| disj | 双璧 t 値と {t_P} の素性・相異なる性 | 全 q True |

K3071 キットの t_span.py V3(rep 線・q≤23)を「全軌道・q≤31・等式
レベル」に拡大したカバレッジ。q=23: 約29秒、q=29: 約40秒、
q=31: 約55秒、全素数 ALL PASS。

## 再現コマンド

```sh
# キットルートから(kit root = この README のあるディレクトリ)
python3 scripts/verify_disc_identity.py 3 5 7 11 13 17 19   # q<=19 → outputs/disc_identity_main.json
python3 scripts/verify_disc_identity.py 23 29 31           # 大きい q → outputs/disc_identity.json
```

依存(同梱): oddq_norm_model.py, oddq_norm_model_fast.py,
oddq_census_q19.py(2215z キットと byte-identical、sha256 は
MANIFEST 参照)。t_P 規約は 2215z delta_probe((q−s_m)/2, uc=i+h)
と内部 assert で交差検証済み。

## 出力

- `outputs/disc_identity_main.json`: q∈{3,5,7,11,13,17,19} の
  summary + detail(全軌道の接線類集合・tP)。
- `outputs/disc_identity.json`: q∈{23,29,31} の同じデータ。
- `outputs/disc_2331.log`: q=23,29,31 実行ログ(全 ALL PASS)。

## 証明

`notes/tangent-closure.md`(英語): §1 記法、§2 クロージャーチェーン
(K3109 の4項目の証明・τ 全単射の独立再証明・Lemma TWIN 第2証明)、
§3 (D) 恒等式の独立再導出、§4 Lemma TWIN ルート、§5 検証、§6 status。
有限計算は検証としてのみ言及(証明は K3052/K3071 の引用と純代数)。

## ステータス

- K3109: conjectured → **proved**(K3052 + K3071 の系)。新規 K 番号
  は不使用。
- K3099 Lemma TWIN: 2つの独立証明を持つ(K3099 直接 + SZ/K3111/K3109
  ルート)。
- 2210z τ 全単射定理: 独立再証明を記録。
