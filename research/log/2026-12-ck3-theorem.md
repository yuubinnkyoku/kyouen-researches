# 2026-12-28 ck3-theorem (高速レーン, 1844z セッション)

## 概要

K3679 (bound−7 census + CK3 法則) の出版・fetch-back 検証完了直後に続き、
次課題 1 だった **CK3 の全称証明** を完了: **K3683 (kind: proposition,
status: proved)**。K3679 の CK3 (m∈[5,9], 420 セルの計算観察) を
**m≥2・k≥1・z≥0 全域**に拡張した上で全称定理化した。

## 手順

1. **閉包の特定** (probe_ck3closure.py): (m,1^k) on c=k−3 の着手は
   A 子 (m−1,1^k) 同線・B 子 (m,1^{k−1}) c=k−4=(k−1)−3 (k=1 では
   single (m) c=−3)・C 子 同線 z−1 の3種のみで、族
   V ∪ singles(c=−3) ∪ all-ones(c=n−4) ∪ empty が閉じることを確認
   (1,920 セル BAD=0)。NOTES 予測の「B 子は δ=−3 行」は実は
   **B 子は子自身の CK3 ライン c=(k−1)−3 に落ちる** (= 同族の k−1 行)
   ことが判明し、帰納が m と k の二重帰納で閉じた。
2. **境界族の完全決定**: singles c=−3 (m≥4: 1⊕(m mod 2) / z=m で 2 /
   m mod 2、m≤3 は明示行) と all-ones c=n−4 (n≥4: n mod 2、n≤3 は
   明示行)。R=0・R<0 カットオフセルを全て明示処理。
   V 族自体は R≥1 でカットオフ不発。
3. **mex ケース分析** (k≥2, m≥3): 子の sandwich 値からの有限ケース表
   (z の 5 領域 × z=0 エッジ × z*∈{0,−1,≤−2} × k=2 の B 列差)。
   全ケースで mex=主張値。
4. **独立検証** (check_ck3_algebra.py): claim のみから再構成した Vhat
   (境界行=補題公式、他=mex) が engine と m∈[2,20]×k∈[1,20]×z∈[0,30]
   の **11,780 セルで完全一致 (BAD=0)**。境界補題も BAD=0。

## 新規結果

- **CK3 全称定理 (K3683)**: k≥2: sandwich z*=m+2−2k 例外なし。
  k=1: sandwich z*=m−2、ただし z=0 (d=−2, domain 外) に厳密に3例外
  V(2,1,0)=1, V(3,1,0)=0, V(4,1,0)=2。census domain (d≥1) では
  例外ゼロ・全 m≥2 で成立。K3678 の (5,1^k) 異常は例外でなく
  sandwich どおり (m=5, z*=3, domain 内) と最終確定。
- **境界族の完全決定**: singles c=−3 と all-ones c=n−4 の全行
  (m,n≥1、カットオフセル含む)。これらは独立に閉じた再帰で、
  帰納により全称決定 (単独でも引用可能な補題)。
- **row m=2 / row k=1 の完全決定**: V(2,1,·)≡1、V(2,2,·)=[2,0,0,…]、
  V(2,k≥3,·)≡(k+2) mod 2、V(3,1,·)=[0,2,0,0,…]、V(4,1,·)=[2,0,2,1,1,…]。

## 次の課題 (優先順)

1. **BMK rider の全称化**: (B+1,1^k) on c=k−1 の z*=B+1−2k。
   本稿と同じ手法 (閉包 → 境界族 → mex ケース) で閉じる見込み。
   c=k−1 ラインでの B 子は c=k−2 = (k−1)−1 に落ちるため同じ構造。
2. **TT rider の全称化**: (B,2,1^j) on c=j の z*=B−3−2j。
   B 子が (m,1^j) に落ちる点だけ構造が違う (CK3 との接続が必要)。
3. **bound−8 census** (Σ′=7, E7 予想。E2・W6 の bound−8 消滅は
   K3679 E2neg で確認済み)。
4. **GU (K3658) w* sandwich の全称化** (Σ′ スライス全体は族が閉じない
   ため本稿より難しい)。

## 11×11

関与しない。verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS 判定は chain-owner 専権・check.py / build.py 未実行
(PC 到達不可・scheduled task)。
