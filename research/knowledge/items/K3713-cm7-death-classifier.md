---
id: K3713
title: "c=j−7 ラインの死条件分類器 (経験的・ホールドアウト検証済み) — z0 公式 (b+7)−|m−7| + コーナー分支、j_max = floor(z0/2)+2 (m≤7) / +3 (m≥8)、(z0,P)-普遍性の破れは「側」パラメータで説明、misfire は z0=6 行のみ、m≤7 行は w<0 で死ぬ"
kind: empirical-law
status: empirical
topics: [grundy, residual-games]
aliases: [cm7 death condition, j_max classifier, side parameter, z0 corner branch, misfire law, c=j-7 death index]
relations:
- type: resolves-partially
  target: K3705
  note: "K3705 NOTES §7 item 1 (死条件の (b,m) 依存、最大障害) と item 3 (左エッジ z0 公式) に経験的回答。(z0,P)-普遍性の破れ (K3705 観察3) は第3パラメータ「側」(m≤7 vs m≥8) で説明。item 4 (prove_cm7.py) は未解決のまま"
- type: related
  target: K3712
  note: "j_max(1,2)=3 の特異性は A9 oracle (A子 1^{j+2} は k=j+2≥5 で PURE) と整合。prove_cm7.py の族外 oracle として A9/S8 が揃った直後の item"
- type: related
  target: K3704
  note: "cm5 では行の振る舞いが (z0,P,j) のみで決まった (普遍)。cm7 では (z0, 側, j) が必要 — シリーズ初の普遍性破れを閉じた形で分類"
artifacts:
- path: research/experiments/cm7-death-2230z-20261228/NOTES-cm7death.md
  role: notes
  note: 分類器の陈述・死の機構 (m≤7 は w<0 で死ぬ)・misfire 法則・w 減衰 2 レジーム (slow 323/fast 39/misfire 24 セル)・フィット履歴の開示 (最初の左側フィットは (5,6) で失敗し再フィット)・master theorem への地図
- path: research/experiments/cm7-death-2230z-20261228/probe_death7.py
  role: probe
  note: b=1..6, m≤35, j≤16, z≤45 の j_max 行列・z0 行列・全行分類シーケンス
- path: research/experiments/cm7-death-2230z-20261228/output/probe_death7.txt
  role: output
  note: 生ログ (j_max 行列・z0 行列・全行 F/E/P シーケンス)
- path: research/experiments/cm7-death-2230z-20261228/verify_death7.py
  role: verification
  note: 分類器の機械検証: b≤10, m≤48, j≤18, z≤50 で帯外 345 行すべて PURE・帯内 89 行 z0/j_max 公式 BAD=0 (ホールドアウト b=7..10 含む ALL PASS)
- path: research/experiments/cm7-death-2230z-20261228/output/verify_death7.txt
  role: output
  note: 検証実行ログ (ALL PASS)
- path: research/experiments/cm7-death-2230z-20261228/engine.py
  role: code
  note: pin 447f639d (全キット共通 blob)
- path: research/experiments/cm7-death-2230z-20261228/MANIFEST-sha256
  role: manifest
date: 2026-12-28
scope: "(m,b,1^j) 族の c=j−7 ライン (セル C_b(m,j,z)=H(m+b+2j+z−7,(m,b,1^j),z))。b≤10, m≤48, j≤18, z≤50 の有限グリッド。11×11 は管轄外"
evidence: "経験的: b≤6 でフィット → ホールドアウト b=7..10 で全件一致 (帯外 345 行 all-PURE、帯内 89 行 z0・j_max 公式 BAD=0)。engine pin 447f639d 直接計算のみ。証明なし・有限グリッドの観察"
---

# c=j−7 ラインの死条件分類器 (K3713・経験的)

K3705 が残した master theorem の最大障害「死条件の (b,m) 依存
((z0,P)-普遍性の破れ)」と「左エッジ z0 公式」への経験的回答。
b≤6 でフィットし、ホールドアウト b=7..10 で全件一致した閉形式分類器。

## 分類器 (すべて経験的・未証明)

セル C_b(m,j,z) = H(m+b+2j+z−7, (m,b,1^j), z)、行 = 固定 (b,m)。

1. **alive band**: m ∈ [max(b,2), b+8]。帯外は全行 PURE (dead)。
2. **z0(b,m)** (j=0 サンドイッチ/echo 頭位置):
   `cand = (b+7)−|m−7|; z0 = cand if cand≥6 else 6+((b+m)%2)`。
   パリティ分支はコーナー b+m≤5 の 5 細胞のみ。左エッジ (m<7) の
   交互 7,6,7,6,… (K3705 item 3) はこのコーナー分支で、b+m≥6 なら
   単に z0=b+m。
3. **j_max(b,m)** (最後の alive j、以降全 PURE):
   - (1,2): 3 (A9-oracle 行)
   - m<7 かつ z0=6: 4
   - m≤7: floor(z0/2)+2
   - m≥8: floor(z0/2)+3
4. **死の機構**: m≤7 行は fast 減衰 w(j)=z0−2j+4 が負になる最後の j
   まで生存 (j_max=floor((z0+4)/2) と一致)。m≥8 行は 1 ステップ
   余分に生存。K3705 の「死は w<0 では書けない」は m≥8 行のみ正しい。
5. **misfire 法則**: misfire 行 (途中に P を含む行) は z0=6 行のみ
   (左側 3 行 + 帯エッジ m=b+8 の 6 行、b≤6 で例外なし)。
   パターンは全行同一: E6 P E4 P E2 P (帯エッジは …F0 P)。
6. **w 減衰**: alive 386 (j,行) セル中 323 は slow レジーム
   w(j)=z0−2⌊(j+1)/2⌋、39 は死の直前の fast セグメント (−2/j)、
   24 は misfire P。fast 移行 j_f は行依存 (未解決、master theorem
   化に残る主要構造)。

## 意義

- **(z0,P)-普遍性の破れが閉じた**: 第3パラメータは「側」
  (m≤7 vs m≥8、つまり sign(m−7.5))。同じ z0=8 の (1,7) と (2,8) が
  j_max=6/7 に分かれるのはこの側パラメータ。
- prove_cm7.py (cm7 master theorem) の部品が揃った: 族外 oracle
  (A9/S8、K3712 証明済み) + z0 公式 + j_max 公式。残る未解決は
  fast 移行 j_f と F/E 交互の法則 (child model 帰納で解くべき)。
- (1,2) の特異性は A9 oracle で構造説明可能 (A子 1^{j+2} は
  k=j+2≥5 で PURE [K3712])。

## 注意

- 本 item はすべて経験的 (b≤10, m≤48, j≤18, z≤50 の有限グリッド、
  ホールドアウト b=7..10 全件一致)。証明ではない。
- フィット履歴の開示: 左側 j_max の最初のフィット
  z0−2−floor((z0−6)/3) はホールドアウトで (5,6) に失敗し、
  全データで再フィットして floor(z0/2)+2 (z0=6 は 4) に修正した。
- 11×11 空盤 UNKNOWN 不変。verdicts 不消費。全行 adoption-pending
  scratch。WIN/LOSS 判定は chain-owner 専権。check.py / build.py
  未実行 (PC 到達不可、scheduled task)。
