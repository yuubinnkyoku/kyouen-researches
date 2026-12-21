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
