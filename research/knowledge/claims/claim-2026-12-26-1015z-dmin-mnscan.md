---
claim_id: claim-2026-12-26-1015z-dmin-mnscan
session: 2026-12-26 fastlane 高速レーン（単独セッション）
status: CLOSED
created: 2026-12-26
items: [K3432]
---

# claim: (m,n) 系帰着による KERNEL-DMIN-EQ の h∈{25..120} 構成的解決と K3422 補完（K3432）

## 目標

K3419 予想 KERNEL-DMIN-EQ のうち K3422 が OPEN として残した
h ≥ 25 を、短時間で厳密な witness ベースで埋める。あわせて
固定幅・q点版の整数論構造（判別式・(m,n) 系・k-パラメータ化）を
確立する。

## 主張

1. **MN-REDUCE（証明済み・全称）**: (−h,h,0) 原始三点点組の整数 y3
   条件が (m,n) 系 m+n=(t+h)(b+h), mn=2h²·tb と同値。
   判別式は disc=[(t+h)(b+h)]²−8h²·tb に因数分解される。
2. **CASEA-WINDOW（証明済み・全称）**: 各 1 ≤ m < 2h² に対して
   admissible な t が明示的有限窓 (t₋,t₊) に入り、各帯の探索が
   M 上限なしで終止する。
3. **KERNEL-DMIN-EQ-W25-120（有限計算・witnessed）**: h∈{25..120}
   全 96 帯に k=3・D=h witness（合計 1831・各件明示的証明書）。
   K3422 と合わせ evidenced 範囲 {4..120}。
4. **K3422-BIGM-15（有限計算）**: K3422 リスト外の追加 k=3 witness
   15 個（h∈{12..24}・M>4.4e15）。minMK3 表は不変・k3 計数は
   8 帯で過少だったことが判明。
5. **K-PARAM（予想）**: 全 1831 witness で m | tb（k は 12 〜
   6.46e13）。全称は OPEN。

## 検証

- 恒等式: 全候補で BigInt 機械検証（円方程式・master identity・
  形状・クラス合同）。
- k=3 厳密性: ガウス素因数分解（Pollard rho・Miller-Rabin・Z[i]）
  による表現完全列挙。M ≤ 1e13 の 189 件は因数分解非依存の
  総当たり o-走査でも一致。
- 独立 crosscheck（別実装・因数分解ゼロ）: 1831/1831 PASS。
- K3422 相互検証: 同 kit の 72 k3 witness 全再発見・minM 21/21 帯
  一致・追加 15 件。代表 1 件は総当たり独立確認。
- 決定性: hits 2 回一致（壁時計フィールドは出力から除去）。

## エピステミック状態

MN-REDUCE・CASEA-WINDOW は全称定理（手証明+機械検証）。
h∈{25..120} は witness 存在の有限主張（完全分類ではない）。
K3422-BIGM-15 は機械証明書つき有限計算（nUnknown 対応は推定）。
K-PARAM は予想。全 h≥4 の全称存在は OPEN。Case B（m>h(t+h)）は
未探索で、既知 k=3 witness はすべて Case A。

## 慣例開示

11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py は
repo checkout なしのため未実施。K3422 との比較は同 kit 公開出力
（sweep-13-24.json・README witness 表）に基づく。
