# w41: t.i. 直線交叉補題（W(3,q) pencil族、|ℓ∩B| ≤ q−1）の証明と機械検証

2026-12-01。高速レーン w41。

## 主張（w41-PROOF.md が全称証明）

K1490 pencil族の任意のインスタンス B と任意の t.i. 直線 ℓ に対して **1 ≤ |ℓ∩B| ≤ q−1**
（下界は K1490 blocking、上界が本証明の新結果）。証明は3段:

1. **補題1（A/M純粋性）**: ℓ∩B は A 側のみか M 側のみ（u∈A∩ℓ, v∈M∩ℓ とすると
   u⟂r, u⟂v → u∈m_j^⊥=T_j → u∉A で矛盾）。
2. **補題2（A側）**: r∈ℓ なら ℓ⊆Π_r で除去点勘定、r∉ℓ なら ℓ∩Π_r は1点。いずれも ≤ q−1。
3. **補題3（M側）**: m_i∩ℓ ≤ 1（2点共有なら m_i=ℓ で r∈ℓ かつ T_i=ℓ∋r が矛盾）。
   r∈ℓ なら M∩ℓ=∅。よって ≤ k ≤ q−1。

系として q=2 sharp（全 t.i. 直線とちょうど1点）、q=3 では ≤2 となり
**q=3 の追加空軌道 {z,z+p}={z,z−p}（代表(1,2), size12）の空性が全称証明で導かれる**
（K1499/K1500 の未証明観察「小q追加空軌道」の解明）。
q≥4 では3点交叉が可能（q−1≥3）。q=5 では K1498 分類と合わせ
「全最小 blocking set は各 t.i. 直線と1..4点で交わる」が確定。

## 副産物: 族インスタンス計数公式と K1499 誤記訂正

per-root 一様 (q²+q)·(2^q−2)、**総数 = (q³+q²+q+1)·(q²+q)·(2^q−2)**。
実測 q=2..9（outputs/family_counts_verify.txt）。**K1499 の q=8 インスタンス数は誤記**
（根拠節「R0/R1分割2,822,400+10,694,080」・log「10,694,080」→ 正: **10,698,480**、
585 root × 18,288 一様・分割なし。q=7 の 2,822,400 は正しい）。
X・n_i 表など K1499 の主結果は影響なし
（q=7 全 n_i・X=175,175、q=8 X=612,872 を自ホスト再列挙で再現済み）。

## ファイル

- `w41-PROOF.md`: 完全証明（補題0-3・定理・系A-D・計数公式・機械検証・限界）。
- `linecheck.js`: 検証器。全 0含有 distinct 族集合 × 全 t.i. 直線で |B∩ℓ| を計数、
  上界違反を検査（Sp(4,q) の点推移性により0含有代表で全インスタンス被覆）。
  usage: `node linecheck.js <q> <keys0-file> <board-file>`（違反検査+hist分布を1パスで出力）。
- `w41_pairquery.js`: w39gf.js に QPAIR モード（G0 軌道のペア所属照会）を注入したコピー。
- `outputs/linecheck_q{2,3,4,5,7,8,9}.txt`: check 実行ログ。全て violations=0、max=q−1
  （q=4,5,7,8,9 で上界達成=sharpness。q=9 は 1.98M 集合 × 820 直線）。
  q=5 には hist も併記（1,370,250/43,500/43,500/13,050、0なし）。
- `outputs/pairquery_q3.txt`: q=3 で (1,2)={z,z+p} と (1,3)={z,z−p} が同一軌道
  （代表(1,2), size12）であることの機械確認。
- `outputs/family_counts_verify.txt`: q=2..9 インスタンス総数の独立再実測と誤記訂正の記録。
- `outputs/sha256_w41.txt`: 上記全ファイルの sha256。

## 再現手順

前提: w39 kit の w39.js / w39gf.js と同一の盤構成・blocking 検証。
linecheck.js は盤ファイルと keys0（0含有 distinct 族集合の16進bitmaskリスト、w39/w40 kit の出力）を読む独立検証器。
node linecheck.js 7 outputs/keys0_unique_q7.txt outputs/board_q7.txt → outputs/linecheck_q7.txt 相当（keys0 は w39/w40 kit の族列挙出力、board は w39gf.js の盤出力）。
実行時間の目安: q=9 check はストリーミングで数分以内（sandbox 1コア・290sチャンク分割実行）。

## 開示

- repo 全体を sandbox に clone していないため check.py / build.py は未実行
  （K1499/K1500 と同じ開示。生成領域（root README.md、research/knowledge/generated）は未編集）。
- 機械検証は0含有 distinct 族集合（X 件）に対する全称被覆であり、
  「W(3,q) 全最小 blocking set = 族」分類予想は証明・使用ともしていない（系A-D の
  blocking set への拡張は分類確定 q=2,3,5 のみに明示）。
