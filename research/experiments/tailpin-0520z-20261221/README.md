# tailpin 0520z — tail 中間帯の certified 完結と c_max/s_max 厳密値確定（K2759 次課題1・K2758 残件）

2026-12-21 0520z fast lane セッション。K2759（badscan-dd 0405z）の次課題1
「j = 2781506 の tail 中間帯格子検証 → s_max 厳密値確定」を解決し、あわせて
K2758 の j = 52404（唯一の中間帯 COMPUTED-grid 残件）も同一手法で格上げした。
中間帯の有限格子検証（COMPUTED-grid）を、60 桁区間演算による再帰区間被覆
+ 大 k 側の有理数 FAR-LEMMA に置き換え、tail まで含めた全帯の PROVED級認証を
達成した。

## 主結果 [PROVED級]

1. **j = 2781506（初の BAD_s 反例・K2759）**:
   - c_max(2781506) = **6096766** = cForm（BAD_c = 0）
   - s_max(2781506) = **3315261** = sForm+1 = sForm+BAD_s
   - K2758 修正式 s_max(j) = ⌊K_lo′/2⌋−j+BAD_s(j) の BAD_s 項が非自明に
     なる最初の j で、c 側・s 側とも全帯が確定。s 側形式の反例が
     「+1 超過で止まる」ことの厳密証明。
2. **j = 52404（BAD_c・K2758）の COMPUTED-grid 格上げ**:
   - c_max(52404) = **114867** = cForm+1 = cForm+BAD_c
   - s_max(52404) = **62463** = sForm（BAD_s = 0）
   - K2758 で witness + tail 3 段ブロック（中間帯は格子検証 COMPUTED-grid）
     だった j = 52404 の tail が certified に完結。これで反例3件
     （375・5013・52404）+ BAD_s1件（2781506）の c_max/s_max が
     すべて厳密値で確定（375・5013 は従来のメンバー全列挙で確定済み）。

## 証明構造（詳細は PROOF.md）

| セグメント | 内容 | 手法 |
|---|---|---|
| (A) k ≤ K_lo′ | c ≤ cForm・s ≤ sForm | 帯サイズ整数算術（位相条件不要） |
| (B) k = K_lo′ | cForm/sForm 達成メンバー存在 | T_lo > 1（h_lo 全 r 自動）+ window-cover + T_hi < 1（60桁） |
| (C) k = K_lo′+1 | c ≤ cForm+BAD_c・s ≤ sForm+BAD_s・BAD witness が +1 側を達成 | 整数算術 + BAD 両側 60桁 margin |
| (D) k ≥ K_lo′+2 | 超過（c ≥ C*・s ≥ S*）排除 | holeR/holeL 還元（K2758 LEMMA 1）+ [K_lo′+2, A] 60桁再帰区間被覆（33/27 区間）+ [A, ∞) 有理数 FAR-LEMMA |
| (E) 全域 | float 交叉検証 | tailblock.js 方式 201 log 点・独立コードパス |

- ε_lo の k 単調性（T_lo 厳密減少）は K2756 §1 PROVED の既知結果を消費。
- FAR-LEMMA は π ∈ [333/106, 355/113] のもと純有理数で認証
  （δ̂ = 4u+2Yu+(Yu)²・A(2781506) = 22768940・A(52404) = 429050・二分探索で最小化）。
- j = 52404 の FAR 条件は C*−3/4 = 114867.25 vs 2ĉ/π ≤ 114867.244378 の
  0.006 僅差で有理数決着（float では判別不能な桁を有理数で落とす）。

## ファイル

| ファイル | 役割 |
|---|---|
| PROOF.md | §0 記法・§1 主定理・§2 (A)・§3 (B)・§4 (C)・§5 (D) tail 還元・被覆・FAR-LEMMA・§6 (E)・§7 決定性・§8 エピステミック状態・§9 次課題 |
| tailpin.py | 60 桁区間演算 + 有理数 FAR-LEMMA 検証器（決定的・全セグメント FAIL で abort） |
| explore.py | float 設計スクリプト（マージン・許容区間幅・FAR 閾値の設計・添付資料） |
| outputs/tailpin-run1.txt / tailpin-run2.txt | 2 回実行（byte 一致・md5 a3cc45f14995c84622564987f10b8dc698df838191b763ba204103592a7f2700） |

## 再現

```
python3 tailpin.py 2781506 52404 > out.txt   # ~2 min
python3 tailpin.py 2781506 52404 > out2.txt  # 決定性確認（byte 一致）
python3 explore.py                           # 設計パラメータの float 再現
```

## エピステミック表

| 主張 | 状態 |
|---|---|
| c_max(2781506) = 6096766・s_max(2781506) = 3315261 | PROVED級（(A)〜(E) 全セグメント 60桁 certified・決定性 2 回 byte 一致） |
| c_max(52404) = 114867・s_max(52404) = 62463 | PROVED級（同上・K2758 の COMPUTED-grid 中間帯を解消） |
| 反例3件+BAD_s1件の c_max/s_max 全確定 | PROVED級（375・5013 は K2758 メンバー全列挙・52404・2781506 は本キット） |
| tail 中間帯の g(k)/holeL 単調減少（一般 j） | 未証明（本キットは単調性を使わない区間被覆で回避・K2758 次課題1は一般則として残る） |
| 11×11 空盤 | UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示） |

## 追試: badpin census（汎用版 tailpin2.py・同セッション）

tailpin2.py は (C) を BAD 非発火 j に一般化する（+1 候補の一意性と
blocked 認証・PROOF.md §10）。K2758/K2759 の全「極値・グレージング j」
18件を一括で PROVED級ピン留めした（outputs/badpin-run{1,2}.txt・
決定性 2 回 byte 一致・md5 1827dd9d80eeef376872786828f8c59c）:

- **回帰 4件**（375・5013・52404・2781506）は既知の厳密値
  （K2758 メンバー全列挙・tailpin.py）と完全一致。
- **新規 14件**はすべて c_max = cForm・s_max = sForm（BAD 非発火・
  全帯 certified）: s グレージング 1156027・958766・DD near-miss
  4406985/9218503/12404542/17216060・window-cover min 19997561/1999974・
  birth-cover min 19181152・cover min 554・K_lo′ graze 1091108・
  K_hi graze 1560559・step-block min 982/995。gap ∈ {0,1} の両方で成立。
- **最接近非発火の更新**: j=12404542 の block margin
  **+2.5506683788e-16**（s 側・60桁）が従来の最接近 j=1156027
  （+7.9162054407e-15）を下回る。c 側でも j=9218503（+9.2375e-16）・
  j=17216060（+6.2264e-16）が 1e-15 未満。
- sgraze 公表値との独立交叉検証: j=1156027 block +7.9162054407e-15・
  j=1091108 の T_lo(K_lo′)−1 = 2.380931e-14 が K2758 の 40 桁値と一致。

| j | K_lo′ | gap | parity | c_max | s_max | 役割 |
|---|---|---|---|---|---|---|
| 375 | 1650 | 0 | 偶 | 825 = cForm+1 | 450 = sForm | 回帰（K2758 全列挙） |
| 5013 | 21982 | 0 | 偶 | 10991 = cForm+1 | 5978 = sForm | 回帰 |
| 52404 | 229734 | 0 | 偶 | 114867 = cForm+1 | 62463 = sForm | 回帰（tailpin.py） |
| 2781506 | 12193533 | 0 | 奇 | 6096766 = cForm | 3315261 = sForm+1 | 回帰 |
| 1156027 | 5067781 | 0 | 奇 | 2533890 = cForm | 1377863 = sForm | s グレージング |
| 958766 | 4203031 | 0 | 奇 | 2101515 = cForm | 1142749 = sForm | sLo min@1e6 |
| 4406985 | 19319285 | 0 | 奇 | 9659642 = cForm | 5252657 = sForm | DD near-miss |
| 9218503 | 40411950 | 0 | 偶 | 20205974 = cForm | 10987472 = sForm | DD near-miss |
| 12404542 | 54378863 | 0 | 奇 | 27189431 = cForm | 14784889 = sForm | DD near-miss（最接近非発火） |
| 17216060 | 75471528 | 0 | 偶 | 37735763 = cForm | 20519704 = sForm | DD near-miss |
| 19997561 | 87665033 | 0 | 奇 | 43832516 = cForm | 23834955 = sForm | window-cover min@2e7 |
| 1999974 | 8767464 | 0 | 偶 | 4383731 = cForm | 2383758 = sForm | window-cover min@2e6 |
| 19181152 | 84086071 | 1 | 奇 | 42043035 = cForm | 22861883 = sForm | birth-cover min@2e7 |
| 554 | 2435 | 1 | 奇 | 1217 = cForm | 663 = sForm | cover min@j≤1000 |
| 1091108 | 4783191 | 1 | 奇 | 2391595 = cForm | 1300487 = sForm | K_lo′ グレージング |
| 1560559 | 6841163 | 1 | 奇 | 3420581 = cForm | 1860022 = sForm | K_hi グレージング |
| 982 | 4311 | 0 | 奇 | 2155 = cForm | 1173 = sForm | step-block min c-odd |
| 995 | 4368 | 0 | 偶 | 2183 = cForm | 1189 = sForm | step-block min s-even |
