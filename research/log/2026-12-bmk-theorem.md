# 2026-12-28 bmk-theorem (高速レーン, 1847z セッション)

## 概要

K3683 (CK3 全称定理) の直後に続き、次課題だった **BMK rider の全称化** を
完了: **K3684 (kind: proposition, status: proved)**。
K3661/K3679 の BMK rider 観察 ((B+1,1^k) on bound−B, z*=B+1−2k) を
**m≥2・k≥1・z≥0 全域・例外ゼロ**で全称定理化した。

## 手順

1. **閉包の特定** (probe_bmkclosure.py): (m,1^k) on c=k−1 の着手は
   A 子 (m−1,1^k) 同線・B 子 (m,1^{k−1}) c=k−2=(k−1)−1 (k=1 では
   single (m) c=−1)・C 子 同線 z−1 のみで族が閉じる (1,920 セル BAD=0)。
   **BMK は CK3 と違い k=2 特別ケース不要** (B 行 (m,1) の z*_B=m−2=z*+2 が
   k≥2 全般の公式と同一)。
2. **境界族の完全決定**: singles c=−1 は **全 m≥1 で同一法則**
   (1⊕(m mod 2) / z=m で 2 / m mod 2、R=0 セル (1,0) も法則値に一致)、
   all-ones c=n−2 は **n mod 2 自明** (スパイクなし)。CK3 の c=−3/c=n−4
   境界より綺麗。
3. **mex ケース分析** (k≥2, m≥3): K3683 MX と同一のケース表。
   z=0 エッジ・z*≤0 エッジも全ケース成立。
4. **独立検証** (check_bmk_algebra.py): claim のみの再帰 What が engine と
   m∈[2,20]×k∈[1,20]×z∈[0,30] の **11,780 セルで完全一致 (BAD=0)**。
   境界補題 S1/A2 も BAD=0。

## 新規結果

- **BMK 全称定理 (K3684)**: W(m,k,z)=sandwich(z; m−2k, (m+k) mod 2)、
  例外ゼロ (domain 外低 z 帯含む)。BMK8 (K3679) は m=8 インスタンス。
- **境界族の完全決定**: singles c=−1 (全 m≥1) と all-ones c=n−2 (n≥2)。
  c=−3/c=n−4 (K3683) との対比で、ラインが 2 本上がると境界の乱れ
  (m=1,2,3 行の例外構造) が消えることを確認。
- **構造的観察**: k=1 行のスパイク z*=m−2 は c=−2 (CK3) と c=0 (BMK) で
  同一位置。CK3 k≥2 の +2 オフセット (z*=m+2−2k) の「理由」は
  両定理が独立に閉じたため未解明のまま (次課題)。

## 次の課題 (優先順)

1. **TT rider の全称化**: (B,2,1^j) on c=j の z*=B−3−2j。B 子が (m,1^j) に
   落ちるため CK3/BMK 両定理 (今回の成果) を子の値として使える見込み。
2. **GU (K3658) w* sandwich の全称化** (Σ′ スライスは族が閉じない)。
3. **bound−8 census** (Σ′=7, E7 予想。E2・W6 の bound−8 消滅は K3679
   E2neg で確認済み)。

## 11×11

関与しない。verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS 判定は chain-owner 専権・check.py / build.py 未実行
(PC 到達不可・scheduled task)。
