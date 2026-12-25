# 2026-12-25 1825z fastlane task 4: gcdnoncyc — gcd>1 積符号の非 cyclic 全称定理（K3276・K3263 主 open の解決）

## レーン選定

task 3（K3275 HNFULL）の CLOSE 後、残る最大 open を走査したところ、
非正方 Aut 分類が task 1-2 で完成した結果、K3263 の主 open
「m,n ≥ 3 ∧ gcd(m,n) > 1 ⟹ 非 cyclic」の全称予想が純アセンブリで
証明可能になっていることに気づいた: (i) 正方は K3255 SQ-NOCYC・
(ii) min=4 偶は K3273 COR-NO4N・(iii) その他は K3258/K3274 で
Aut = S_m×S_n ⟹ K3253 GRID-CLASS。全構成要素が全称証明済みであり、
组合せの検証だけで主 conjecture が閉じるため、情報価値が最も高いと
判断。1725z 並走（emxen-dim25-heavy）とは無衝突。

## 実行内容

1. **THM-GCD-NONCYC（全称・アセンブリ証明）**: 場合分け (i)-(iii)
   （上記）で gcd>1 ⟹ 非 cyclic。K3265 の 36 ケース計算証拠が全称定理
   に昇格。
2. **COR-CYC-CLASS**: K3225 と合わせ cyclic ⟺ gcd=1。
3. **COR-SINGLE-UNIV**: gcd=1 ⟹ 単一共役類・#full = |Aut|/(mn)
   （K3260 COR-GRID + K3275 + APP-LEAK + 転置双対）。K3258 の観測
   「全 cyclic ケースで #full = |Aut|/N」が一般則として確定。
4. **検証器**: verify_gcdnoncyc.py（stdlib のみ・約 8.6 秒・決定的）
   7 checks ALL PASS。目玉は (a) K3265 掃引領域（dim ≤ 20・gcd>1）の
   36 ケースの独立再現と全ケース非 cyclic 判定、(b) K3255 の m=5
   位数ヒストグラム（28800 元全列挙）の出版値との完全一致、
   (c) K3254 AGL(4,2) 322560 元全列挙の独立再計算（16-cycle 0）。
   決定性: /tmp copy・別 cwd 再実行で log byte-identical・JSON は
   meta.elapsed_sec 以外完全一致。

## 判定

- **K3263 主 open 解決**: 全称予想が全称証明に昇格（36 ケース計算
  証拠 → 全称定理）。dim ≥ 21 の掃引は不要に。
- **K3254/K3255/K3253/K3258 の移管 open 解決**: 反例探索完了
  （Aut ≠ S_m×S_n ⟺ 正方 or min=4）・観測の一般則確定。
- **E_m×E_n (m,n ≥ 3) の full-cycle 構造が完全決定**:
  gcd=1 は単一類・#full = |Aut|/N・gcd>1 は #full = 0。
- K3265 との整合: 36 ケース全てがアセンブリ判定と一致。

## 出版

- キット: research/experiments/gcdnoncyc-1825z-20261225/
  （README・scripts/verify_gcdnoncyc.py・outputs 2・MANIFEST-sha256）
- K 項目: K3276（新規・定理パッケージ）+ K3263（主 open 閉鎖・body/
  epistemic 更新・relation）+ K3254/K3255/K3253/K3258（open 閉鎖・
  relation）
- commit: 本コミット（claim CLOSE コミットで SHA を記録）

## エピステミック状態

本定理はアセンブリ証明（引用構成要素はすべて全称証明済み）。
機械検証は有限アンカー（回帰・被覆表）であって定理の本体ではない。
11×11 空盤の勝敗 UNKNOWN は不変・verdicts は不消費・check.py/
build.py は repo checkout なし運用の慣例開示。

## 次課題

1. CYC-OBS/DIM-OBS の独立 Aut-free ルートとしての一般化（分類には
   不要になったが独立証明の価値）。
2. 非 cyclic 性の 11×11 枝刈りへの接続（重量枚挙子妨害と同型の情報）。
3. K3274 の v-t0 語 J(n,t0) 構造の長期レーン接続（task 3 log から継続）。
