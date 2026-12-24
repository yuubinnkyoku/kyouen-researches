# TAN-C0 昇格ノート (1330z fastlane, 2026-12-24)

K3181 UNIF-HALFBIT の最後の verified-only 部分である tangent C=0 半ビットを
代数証明で closed にする。1100z ノート §8 残課題 3 の解決。
証明の本体は 1 行の恒等式で、K3182 ZPCI-UNIF（1300z）の見取りから
「符号合わせの残作業」とされていた部分が実は自明に落ちることを確認した。

経緯: 1130z セッションが Lite3/fast3 スタック（q=71/73 抽出準備）を構築し
C1/C2 を PASS したが、check_q71prep.log の読み違いから「C3 q=61 rows
不一致」を疑ってデバッグ状態のまま終了、~12:10Z のサンドボックスリセットで
未出版のスタックファイル一式が喪失した。1330z セッションは (i) ログの
再解析で「不一致」が二重起動アーティファクト（v1 の tuple/list
正規化バグ + 同一ログへの並走書き込み）と確定、(ii) Lite3/fast3 を同一
仕様で再構築・再検証（check_q71prep.py C1〜C3 全 PASS）、(iii) 本ノートの
tangent C=0 昇格を実行した。詳細は research/log/log-2026-12-24-oddq-tanc0-1330z.md。

## §0 規約（1100z §0 踏襲）

- K = GF(q²)、類 c ∈ {0,…,q}、g_c = g2^c、チャート det(x,y) = x₁y₂ − x₂y₁。
- デッキ: asym rep 行、正規化 (u0, v2)（v2 = v0/s、s = m/(ττ_K) ∈ GF(q)*、
  K3182 §0 で全 rep 行で確認済み）。Nu = N(u0)、Nv = N(v2)、
  n = u0^{q²}v2 + u0v2^{q²}。
- **1100z 係数規約**: A = −det(Nu,Nv)、B = det(Nv,n)、C = det(Nu,n)。
  （K3182 の A = det(Nu,Nv) とは符号が逆。C = 0 行 = det(Nu,n) = 0 行。）
- Y-アンカー（C=0 行）: Y₁ = A·Nu、Y₂ = A·(λ²Nu − 4Nv)、ただし n = λNu
  （λ ∈ GF(q)*、class(n) = class(Nu) から従く）。
- half-bit: secant 類では δ_{a,c} = χ(y_k)（secant 点のノルム倍率）、
  tangent 類では δ_{a,c} = χ(y₀)（接線点のノルム倍率
  y₀ = N(接線点)/g_c）。

## §1 定理（tangent C=0、本ノートで proved に昇格）

**定理.** C = 0 の asym rep 行 a に対し、接線類は c₀ := cls(Nu)、
接線点は u0 であり、

    (i)  F_{c₀}(a,b) = γ_{c₀}·b²（二重根 [1:0]）、γ_{c₀} := det(Nv,g_{c₀}) ≠ 0、
    (ii) y₀ = Nu/g_{c₀} = **A/γ_{c₀}**（GF(q)* 内の厳密等式）、
    (iii) δ_{a,c₀} = χ(y₀) = χ(−1)·χ(det(Y₂, g_{c₀}))。

**証明.** c₀ = cls(Nu) とする。Nu = ν·g_{c₀}（ν ∈ GF(q)*）と書け、
y₀ = Nu/g_{c₀} = ν。

(i) A_{c₀} = det(Nu,g_{c₀}) = 0、B_{c₀} = det(n,g_{c₀}) = λ·det(Nu,g_{c₀}) = 0
（n = λNu、λ ∈ GF(q)*: class(n) = class(Nu) = c₀ なので n = μ₁g_{c₀}、
Nu = μ₂g_{c₀}、λ = μ₁/μ₂ ∈ GF(q)*）。C_{c₀} = det(Nv,g_{c₀}) = γ_{c₀}。
class(Nv) ≠ c₀（さもないと A = −det(Nu,Nv) = 0 でデッキが退化）なので
γ_{c₀} ≠ 0。よって F_{c₀} = γ_{c₀}b²、二重根 [1:0]、接線点は u0。∎

(ii) A = −det(Nu,Nv) = −ν·det(g_{c₀},Nv) = −ν·(−γ_{c₀}) = ν·γ_{c₀}。
ゆえに y₀ = ν = A/γ_{c₀}（厳密、± なし）。∎

(iii) 消滅錨は Y₁: det(Y₁,g_{c₀}) = A·det(Nu,g_{c₀}) = 0。
非消滅錨 Y₂:
det(Y₂,g_{c₀}) = A·(λ²·det(Nu,g_{c₀}) − 4·det(Nv,g_{c₀})) = −4Aγ_{c₀}。
そこで
χ(−1)·χ(det(Y₂,g_{c₀})) = χ(4Aγ_{c₀}) = χ(Aγ_{c₀})
= χ(A/γ_{c₀})·χ(γ_{c₀}²) = χ(A/γ_{c₀}) = χ(y₀)。∎
（χ(−1)χ(−4) = χ(4) = 1、χ(γ²) = 1 を使用。）

**モデル橋（本ケースは proved）.** 接線点の保存代表 p は行上で
p = a·u0（a ∈ GF(q)*、(i) の b=0 から）と書け、
z_stored(p) = N(p)/g_{c₀} = a²·y₀。ゆえに
χ(モデル half-bit) = χ(z_stored(p)) = χ(a²)·χ(y₀) = χ(y₀)。
K3182 §3 の z_stored = a²·z̃ 同一視（870/870 検証済み）と同じ平方倍議論で、
他の proved ケースで共有していた μ² 不変性の実証的前提を本ケースでは
必要としない。

**K3182 系（交叉確認）.** (ii) から直ちに
y₀²·γ_{c₀}² = A² = A²+BC（C=0 行）で、K3182 ZPCI-UNIF の
tangent case 1（κ = C_{c₀} = γ_{c₀}）が C=0 行の接線類で
値レベルで成立する（T6 検査）。

## §2 UNIF-HALFBIT の status

以上により UNIF-HALFBIT の 4 ケース
(secant C≠0 = K3176、secant C=0 = K3176 系C0、tangent C≠0 = 1100z §1、
tangent C=0 = 本ノート) は**全て proved**。
tangent C=0 は 1100z では q ≤ 23 で bad=0 のみだった。
ANCHOR-SWAP（証明未解決）は本項目の影響を受けない。

## §3 検証 (verify_tan_c0.py)

q ∈ {5,7,11,13,17,19,23,29}、全 asym rep 行中の C=0 行 13 本
（q=5:1, 7:1, 11:1, 13:3, 17:2, 19:1, 23:2, 29:2）:

| 検査 | 内容 | 結果 |
|---|---|---|
| T0 | C=0 検出・λ ∈ GF(q)*・A ≠ 0 | ALL PASS |
| T1 | c₀ = cls(Nu) 一意・類 c₀ の点は行上ちょうど 1 個 | ALL PASS |
| T2 | **厳密等式 y₀ = A/γ_{c₀}**（値レベル） | 13/13 |
| T3 | χ(y₀) = χ(−1)χ(det(Y₂,g_{c₀})) | ALL PASS |
| T4 | 錨構造 det(Y₁,g_{c₀})=0 ≠ det(Y₂,g_{c₀}) | ALL PASS |
| T5 | モデル橋 χ(z_stored(p)) = χ(y₀) | ALL PASS |
| T6 | K3182 交叉 y₀²γ² = A² | ALL PASS |

（outputs/verify_tan_c0.json。検証は独立実装による照合であり
証明の一部ではない。1100z キットの q ≤ 23 検証を q=29 に拡大し、
値レベル厳密等式 T2 と K3182 交叉 T6 が新しい。）

## §4 帰着と残課題

- K3181 の UNIF-HALFBIT は完全 proved 化。RHO-TRANSFER の原料のうち
  UNIF-HALFBIT 脚は proved が揃い、残る未証明原料は ANCHOR-SWAP と
  チャート rank-1 恒等式（1100z §8 の 1, 4）。
- y₀ = A/γ_{c₀} は「tangent C=0 では half-bit がデッキ係数だけで
  有理計算できる」ことを意味する（secant C=0 の δ = χ(−A/α_c)
  （K3176 系C0）と対称。行の平方根 s すら不要）。
