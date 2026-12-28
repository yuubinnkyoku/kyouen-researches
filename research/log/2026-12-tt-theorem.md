# 2026-12-28 tt-theorem (高速レーン, 1850z セッション)

## 概要

K3684 (BMK 全称定理) の直後に続き、**TT rider の全称化** を完了:
**K3685 (kind: proposition, status: proved)**。
K3677 §7・K3679 TT7 の TT 観察 ((B,2,1^j) on bound−B, z*=B−3−2j) を
**m≥2・j≥0・z≥0 全域・例外ゼロ**で全称定理化した。
本定理は **K3684 (BMK) を子の値として利用**する (2→1 子が BMK ライン
c=k−1 に落ちるため、TT 族は自分自身 + BMK のみで閉じ、新しい境界族が
一切出ない)。

## 手順

1. **閉包の特定**: (m,2,1^j) on c=j の着手は A (m−1 行)・D (2→1 で
   (m,1^{j+1}) on c=j = BMK ライン → W(m,j+1,z))・B (j−1 行)・C (同行) の
   4種。m=2 の A 子も (2,1^{j+1}) on c=j = BMK row m=2。
2. **基底行の決定**: row m=2 は純 j mod 2 (z*=−1−2j<0)、row j=0 は
   sandwich z*=m−3 (m=3 は W(3,1,·)=[1,2,0,…] から直接)。
3. **mex ケース分析** (m≥3, j≥1): 4 子のケース表。K3683/K3684 と同一の
   パターン (D・B は z*+1/z*+2 にスパイク)。
4. **独立検証** (check_tt_algebra.py): probe 2,288 セル例外ゼロ、
   claim のみの再帰 TtHat が engine と **12,369 セルで完全一致 (BAD=0)**。

## 新規結果

- **TT 全称定理 (K3685)**: T(m,j,z)=sandwich(z; m−3−2j, (m+j+2) mod 2)、
  例外ゼロ。TT7 (K3679) は m=7 インスタンス。
- **rider パターンの全称化が BMK・TT で完了**。K3679 log の次課題 3 が
  部分解決 (GU rider は残課題)。
- **3 定理の構造表** (NOTES §5): CK3 (c=k−3, 3例外, 境界族 2つ) /
  BMK (c=k−1, 例外ゼロ, 境界族 2つ) / TT (c=j, 例外ゼロ, 境界族なし・
  BMK に依存)。族が「1 本下」に下がるほど境界が綺麗になる構造。

## 次の課題 (優先順)

1. **GU (K3658) w* sandwich の全称化**: Σ′ スライス全体は族が閉じない
   ため本稿系より難しい。ただし GU rider (B,1^k) on bound−B は
   c=k−2 ラインで (m,1^k) on c=k−2 として CK3/BMK と同じ手法で
   攻略可能な見込み (スパイク z* は probe で特定が必要)。
2. **(m,2,1^j) の他ライン** (c=j−1 等) や (m,3,1^j) 系への拡張。
3. **bound−8 census** (Σ′=7, E7 予想。E2・W6 の bound−8 消滅は K3679
   E2neg で確認済み)。

## 11×11

関与しない。verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS 判定は chain-owner 専権・check.py / build.py 未実行
(PC 到達不可・scheduled task)。
