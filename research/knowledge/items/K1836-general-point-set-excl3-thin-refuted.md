---
id: K1836
title: K1834定理3（全類サイズ≤3⟹count m−1⟹count m−3）の反証と薄類内反例の完全分類 — 対角二重単独極値（DC構造）⟺薄類反例（証明付き）・第4 witness P10（m=10・スペクトラム[0,m]∖{m−3}）・薄類m=10反例は18圧縮類行列=6二面体類型（完全列挙）・全m≥10で薄類反例が存在（構成定理T4）・m=11全数538・m=12全数14,424・m=13全数390,992（全検証）・m=14全数10,974,444・N(15)=323,120,692・N(16)=10,024,170,768・N(17)=328,054,694,384（DCブロック列挙+列状態DP）・follow-upでN(m)をm=30まで計数（multiset DP・多倍長・N(18),N(19)は3実装）・follow-up 2でN(31)..N(38)を計数しA(m)=N/(2^(m−2)(m−1)!)はm=32で極小の後6ステップ連続で増加（A(35),A(36)事前予測登録2/2的中・初期の減衰振動読みはT=33..36で棄却に近い・A(m)の漸近挙動はopen）・成長比ρ(m)→2m収束の観察（予想）・周辺類≤3緩和版も否定・6×6完全列挙6,200万検査で同値性違反0・follow-up 3でN(39)..N(42)を計数（A(m)はm=40で5×10⁻⁷超過・m=32極小後10ステップ連続増加・δの単調増加はm=42で初めて破れ比増分一定読みは棄却）
kind: proposition
status: proved
topics:
- geometry
aliases: [thin-class excl3 refutation, DC structure, diagonal double lone corners, K1834 theorem 3 refuted]
relations:
- type: refutes
  target: K1834
  note: K1834 定理3「全 x類・全 y類サイズ ≤ 3 ⟹ count m−1 ⟹ count m−3（矩形窓）」を反例で否定。witness P10（m=10・全類 ≤ 3・スペクトラム {0..6,8,9,10} で 7=m−3 のみ欠落）。「反例は必ずサイズ ≥ 4 の類を持つ」タイトness主張も否定（P10 の最大類は 3）。K1834 定理1・定理2（m*=10）は不影響（P10 は第4の非同型 m=10 witness として追加）
- type: related
  target: K1833
  note: 予想3の決着は K1834 のまま。本項は「正しい修正版」の境界を確定: 薄類では DC構造（対角二重単独極値+第2類=3）があるときちょうど含意が破れる
- type: related
  target: K1829
  note: 補題B'（任意窓で count m−1 ⟺ 単独極値）の両方向を明示的に使用。剥離補題C（K1834経由）が⟹方向証明の主武器
- type: related
  target: K1830
  note: lo円補題1（類サイズ 0/2・接点のみ1）はDC構造を排除する（対角2隅+第2類3が円では起これない）ため、lo円の m−1⟹m−3 は定理T3の帰結として再説明可能
- type: related
  target: K1837
  note: 2-thin系（全類 ≤2 なら反例なし）はT3+DC第2類条件からの直接送。N(m) 計数延長は後続実験 general-point-set-excl3-thin-counting-20261208
- type: related
  target: K1841
  note: 同日の follow-up 2。N(m) 計数の対象クラス（DCブロック）のスペクトラム性質（単一穴性）の全数censusは K1841。m=12 全数検証で単一穴性違反4件・m=13 全数検証 323,120,692 行列 fail 0 は K1841 の成果であり、N(m) の値には影響しない
artifacts:
- path: research/experiments/general-point-set-excl3-thin-20261208/README.md
  role: proof
  note: 定理T1（K1834定理3反証・witness P10）・定理T2（DC構造十分条件・証明）・定理T3（薄類内 反例⟺DC構造・証明）・補題L10（m=10 は r,s≤6 で全数列挙可能）・ケースA/B・第2類解析・witness・族の構造、事故記録の正本
- path: research/experiments/general-point-set-excl3-thin-20261208/scripts/thin_excl3_check.py
  role: verifier
  note: Python 主系。witness スペクトラル2方法一致・5×5 完全列挙 m=5..11（Gosper・プレフィルタ薄類∧単独極値）で m≤9 反例0 の再確認と薄類内同値性検証・thin 反例全数リスト
- path: research/experiments/general-point-set-excl3-thin-20261208/scripts/thin_excl3_indep.js
  role: verifier
  note: JS 独立実装（仕様のみ再実装）。6×6 完全列挙 m=10,11（行mask DFS・割り当てなし葉パイプライン）。m=10: 148,284,540 薄類行列・28,879,332 検査・薄類反例 128・同値性違反 0
- path: research/experiments/general-point-set-excl3-thin-20261208/output/thin_excl3_check_out.json
  role: data
  note: 主系全出力（witness・族・5×5 m=5..11 完全列挙・thin 反例リスト）
- path: research/experiments/general-point-set-excl3-thin-20261208/output/thin_excl3_indep_out.json
  role: data
  note: JS 全出力（witness・6×6 m=10,11 列挙・thin 反例リスト）
- path: research/experiments/general-point-set-excl3-thin-20261208/scripts/dc_block_enum.py
  role: verifier
  note: follow-up 検証器。DCブロック全列挙（m=10,11,12）と定理T4 レシピの m=10..60 構成検証（block_ok 不変量検査込み・51/51）
- path: research/experiments/general-point-set-excl3-thin-20261208/output/dc_block_enum_out.json
  role: data
  note: follow-up 全出力（ブロック数・行列数 N(10)=18, N(11)=538, N(12)=14,424・by_rs 内訳・T4 レシピ検証）
- path: research/experiments/general-point-set-excl3-thin-counting-20261208/README.md
  role: proof
  note: 計数延長の正本。N(13)=390,992（JS DFS 全検証 + 公表系 Py DFS 全検証の二重全検証・重複0・by_rs 完全一致）・N(14)=10,974,444（follow-up 2 で全数検証に昇格・K1841）・N(15)..N(17)（列状態DP・2言語一致）・二面体類型数 m=12:1,934・m=13:49,402・DPキャップ判定バグの事故記録・follow-up 2 セクション（N(31)..N(34)・A(m) 極小・ρ(m)−2m 減衰振動・事前予測登録と判定）
- path: research/experiments/general-point-set-excl3-thin-counting-20261208/scripts/dc_block_enum2.js
  role: verifier
  note: JS DFS 独立再実装（T=8..11 full・T=12,13 sample）。T=8,9,10 は公表値と完全一致で較正（blocks・matrices・by_rs・類型数6/22・m=11 r,s≤6=130）
- path: research/experiments/general-point-set-excl3-thin-counting-20261208/scripts/dc_dp_count.js
  role: verifier
  note: 列状態DP（列個数2ビットパック・予算枝刈り・ペア完成キャップ判定）。DFSとは独立アルゴリズムで T=8..15 を計数
- path: research/experiments/general-point-set-excl3-thin-counting-20261208/scripts/dc_dp_count.py
  role: verifier
  note: 列状態DPの Python 実装。T=8..14 で JS DP と完全一致（T=13: 161,560,346・T=14: 5,012,085,384）
- path: research/experiments/general-point-set-excl3-thin-counting-20261208/scripts/py_dfs_T11.py
  role: verifier
  note: 公表系 dc_block_enum.py の単T制限版。T=11 全行列 390,992 を全検証（fail 0・重複 0・by_rs JS と完全一致）
- path: research/experiments/general-point-set-excl3-thin-counting-20261208/scripts/dc_dp_count_ext.js
  role: verifier
  note: follow-up。packed DP に全中間計数の最大値追跡（maxIntermediate）を追加し float64 厳密性を機械認証（T=16: 6.1e11・T=17: 1.85e13 とも 2^53 未満）
- path: research/experiments/general-point-set-excl3-thin-counting-20261208/scripts/dc_dp_multiset.py
  role: verifier
  note: follow-up。multiset正準化DP（Python多倍長）。状態=列カウント多重集合・遷移多重度 C(n_j,k_j)。T=8..24 を計数（公表値・DFS byRS・packed DP・JS multiset と完全一致）
- path: research/experiments/general-point-set-excl3-thin-counting-20261208/scripts/dc_dp_multiset.js
  role: verifier
  note: follow-up。multiset DP の JS BigInt 実装。T=8..36 を計数（Python multiset と T=16..32 で blocks・byRS 完全一致）。T=33..36 (N(35)..N(38)) は本実装のみ
- path: research/experiments/general-point-set-excl3-thin-counting-20261208/output/prediction_A_m35_36.json
  role: data
  note: follow-up 2 追記。N(35), N(36) 計算前（2026-12-08T04:24Z）に登録した事前予測（線形トレンド外挿 + 带）。判定: 2件とも带内（+0.0013% / +0.0047%）
- path: research/experiments/general-point-set-excl3-thin-counting-20261208/output/msjs_dp_T33_34.json
  role: data
  note: follow-up 2 追記。multiset JS BigInt による T=33..36 (N(35)..N(38)) の計数出力。msjs_dp_T35_36 は兄弟ファイル（バッチ形式・byRS 内訳・m/ms/N 付き）
- path: research/experiments/general-point-set-excl3-thin-counting-20261208/output/prediction_A_m31_34.json
  role: data
  note: follow-up 2。N(31)..N(34) 計算前（2026-12-08T03:03Z）に登録した事前予測（A(m) 単調減少帯・帯幅・外挿レシピ）。判定: 4件中3件が帯内、m=34 は +0.023% 超過で帯外
- path: research/experiments/general-point-set-excl3-thin-counting-20261208/output/msjs_dp_T29_32.json
  role: data
  note: follow-up 2。multiset JS BigInt による T=29..32 (N(31)..N(34)) の計数出力（バッチ形式・byRS 内訳・m/ms/N 付き）
- path: research/experiments/general-point-set-excl3-thin-counting-20261208/output/py_ms_T25_28.json
  role: data
  note: follow-up 2。Python multiset による T=25..28 の独立再計数。blocks・byRS が msjs_dp_T25_28.json と全エントリ一致（169/196/225/225）し N(27)..N(30) は2言語一致に昇格
- path: research/experiments/general-point-set-excl3-thin-counting-20261208/output/msjs_dp_T37_40.json
  role: data
  note: follow-up 3。multiset JS BigInt による T=37..40 (N(39)..N(42)) の計数出力（実行 499/598/665/718 秒・blocks=N/2 全単射・byRS 総和一致 441/462/483/460 エントリ）
- path: research/experiments/general-point-set-excl3-thin-counting-20261208/output/prediction_A_m39_42.json
  role: data
  note: follow-up 3。A(39)..A(42) の事前予測登録（2026-12-08T06:59Z・N(39) 計算前）。判定 3/4 帯内・A(42) は帯外（下側・減速の始まり）
- path: research/experiments/general-point-set-excl3-thin-counting-20261208/output/prediction_A_m43_44.json
  role: data
  note: follow-up 3。A(43), A(44) の事前予測登録（2026-12-08T07:45Z・T=41..42 起動前）。減速継続予測（δ(42)<δ(41)・A(44)>A(43)）
- path: research/experiments/general-point-set-excl3-thin-counting-20261208/output
  role: data
  note: 全出力（js_T8..T11 full・js_T12/T13 sample・js_dp_T8_15・py_dp_T8_14〔follow-upでstale版を正しい再生成版に差し替え〕・py_dfs_T11・twocorr_50k・js_dp_ext_T8_15・js_dp_ext_T16_17・ms_dp_T8_12・ms_dp_T13_20・ms_dp_T21_24・msjs_dp_T16_24・msjs_dp_T25_28・follow-up 2 分: js_T8..T13_fullverify・fv13_sub_* 25件・fv13_witnesses・fv14_min_*・fv14_row5_*・witness_T12/T13_pyverify・witness_T14_types_compact・violation_probes・prediction_A_m31_34・prediction_A_m35_36・msjs_dp_T29_32・msjs_dp_T33_34・msjs_dp_T35_36・py_ms_T25_28・py_ms_T29_32・follow-up 3 分: msjs_dp_T37_40・prediction_A_m39_42・prediction_A_m43_44）
---

# K1834定理3の反証と薄類内反例の完全分類（DC構造定理）

## 命題

1. **定理T1（反証）**: K1834 定理3は偽。薄類（全 x類・全 y類サイズ ≤ 3）
   で count m−1 を実現し count m−3 を実現しない点集合が存在する。
   最小は m = 10:
   **P10 = {(0,0)} ∪ ({1,2,3}²∖{(2,2)}) ∪ {(4,4)}**
   （x類・y類サイズ (1,3,2,3,1)、スペクトラム {0,1,2,3,4,5,6,8,9,10}、
   7 = m−3 のみ欠落）。P10 は K1834 witness W10/W10B/W10C と
   類サイズ多重集合が異なる第4の非同型 m=10 witness。
2. **定理T2（DC構造十分条件・証明付き）**: 4端類がすべて単独で
   対角隅配置（x_min 側点 p と x_max 側点 v の y が両端で交差しない
   対角）かつ4つの第2類がすべて ≥ 3 なら、フレームサイズは
   {0,1,2} ∪ [4,m] に限られ反例（m−1 と m−2 は実現）。
   薄類を要求しない（内部類は任意）。
3. **定理T3（薄類完全分類・証明付き）**: 薄類では
   **反例 ⟺ DC構造（第2類 = 3 ちょうど）**。
   帰結: K1834 定理3の正しい修正版は「薄類かつDC構造なしなら含意は真」。
   前実験残課題②（周辺類のみ ≤ 3 への緩和）も否定: P10 の周辺類は
   すべてサイズ1。
4. **系C10（薄類 m=10 反例の完全分類・機械実測）**: 6×6 完全列挙により
   薄類 m=10 反例は圧縮類行列で **ちょうど18個・二面体同型でちょうど6類型**
   （グリッド実現 128 = 各行列が C(6,r)·C(6,s) 個の実現を持つことで整合。
   5×5 内は P10 とその鏡映の2集合のみ）。m=11 は r,s ≤ 6 の範囲で
   130 行列・22 類型（r=7 側は witness LONE7 と証明が担保）。
5. **補題L10**: 薄類 m=10 反例は x類・y類の個数 r,s ∈ {5,6}。
   ゆえに 5×5+6×6 完全列挙は薄類 m=10 反例の全数を網羅する。
6. **定理T4（全 m ≥ 10 の存在・構成的証明）**: すべての m ≥ 10 で
   薄類反例が存在する。DCブロック（(r−2)×(s−2) の 0/1 行列・端行/列和3・
   内部行/列和 ∈ [1,3]・総和 T = m−2）の明示レシピ族
   （T=8: B8・T≡0(mod3),≥9: Cyclic(T/3)・T=10: B10・T=11:
   Cyclic(4)−(1,2)・T≡1(mod3),≥13・T≡2(mod3),≥14 の削り取り版）
   が各 T で妥当なブロックを与え、定理T2により反例になる。
   K1834 定理2（m ≤ 9 反例なし）と合わせ、**薄類レーンの存在は
   m ≥ 10 でぎりぎり飽和**。Cyclic 族は m ≡ 2 (mod 3) で隅以外の
   全類サイズ3の最均一反例を与える。
7. **系C11（m=11 全数）**: 薄類 m=11 反例は圧縮類行列でちょうど
   **538 個**（DCブロック全列挙 269 ブロック×対角2選択。
   r,s ≤ 6 の 130 は 6×6 暴力列挙と完全一致・r=7/s=7 側 408 は
   T3 経由の全数確定で交叉検証）。
8. **系C12（m=12 全数）**: 薄類 m=12 反例は圧縮類行列でちょうど
   **14,424 個**（7,212 ブロック全列挙・全検証済み）。
9. **系C13（m=13..17 全数計数・2026-12-08 追加）**: DCブロック全単射により
   **N(13) = 390,992**（195,496 ブロック。JS DFS 独立再実装と公表系 Python DFS
   の二重全検証・fail 0・重複 0・by_rs 完全一致）、
   **N(14) = 10,974,444**（5,487,222 ブロック・500番目ごと全検証）、
   **N(15) = 323,120,692**（161,560,346）、**N(16) = 10,024,170,768**、
   **N(17) = 328,054,694,384**（T=13..15 は列状態DP 2言語一致・
   T=15 は float64 仮数53ビット内で厳密）。二面体類型数（r≠sも転置込み）は
   m=12: **1,934**、m=13: **49,402**。成長比は 26.8→32.7 と増加傾向
   （N(13) の旧見積「約5万ブロック」は4倍過小だった）。
10. **系C14（follow-up・m=18..30 の計数・2026-12-08 追加）**:
   multiset正準化DP（内部列の交換可能性・状態=列カウント多重集合・
   遷移多重度 C(n_j,k_j)・Python多倍長+JS BigInt の2言語）により
   **N(18) = 11,321,833,567,884**（packed DP float64・maxIntermediate
   認証込みの3実装一致）、**N(19) = 411,592,204,432,380**（同3実装）、
   **N(20) = 15,737,607,497,490,960**、**N(21) = 631,830,068,425,060,480**、
   **N(22) = 26,588,826,243,265,798,640**、**N(23) = 1,170,818,472,291,393,937,760**、
   **N(24) = 53,857,726,452,519,539,122,560**、**N(25) = 2,583,933,241,242,100,839,257,600**、
   **N(26) = 129,101,125,408,831,951,793,509,840**（以上 multiset 2言語一致）、
   **N(27) = 6,707,641,583,878,716,493,615,739,920**、
   **N(28) = 361,918,657,277,251,587,565,972,351,040**、
   **N(29) = 20,253,357,961,279,407,297,480,441,535,360**、
   **N(30) = 1,174,095,642,485,620,251,138,387,508,250,080**
   （以上、follow-up 2 の Py multiset 再計数（T=25..28）で blocks・byRS が
   全エントリ一致し、2言語一致に昇格済み）。
   **観察（予想・未証明）**: 成長比 ρ(m) = N(m+1)/N(m) は 2m に
   収束する様相（m ≥ 23 では偏差の絶対値 ≤ 0.05・m=23 以降は
   −0.02〜−0.04 の小さな負で振動）。
   N(m) = A·2^m·(m−1)!·(1+o(1)) 型の漸近形を示唆するが、
   定数項・補正項ともに open。
11. **系C15（follow-up 2・m=31..34 の計数と A(m) の挙動・2026-12-08 追加）**:
   multiset JS BigInt（T=29..32・公表値 T=8..28 と較正済み）により
   **N(31) = 70,426,428,767,064,910,099,345,782,303,407,520**、
   **N(32) = 4,366,435,461,998,886,031,068,406,410,695,199,360**、
   **N(33) = 279,535,665,337,720,758,197,254,601,548,892,530,560**、
   **N(34) = 18,460,786,133,314,007,443,241,514,776,192,244,789,600**。
   正規化定数 **A(m) = N(m)/(2^(m−2)·(m−1)!)** は m=32 で極小
   **4.945445×10⁻⁷** を取り、以後増加に転じる（A(31)→A(34) は
   減・減・増）。**観察（予想・未証明・後に下方修正）**: ρ(m) − 2m は減衰振動し、
   周期 ≈ 11、振幅は半減（+0.082 → +0.041）、m ≈ 31.5 でゼロを
   通過して正に反転する、と観察したが、**T=33..36 の追記でこの読みは
   棄却に近いことが判明**（下記追記: δ は m=38 まで単調増加）。
   **事前予測登録**: 計算前に A(m) の継続減少予測（帯幅つき）を
   登録（prediction_A_m31_34.json・2026-12-08T03:03Z）し、判定は
   **4件中3件が帯内・m=34 は +0.023% 超過で帯外**（減少帯の
   終端が予測より1点だけ早かった）。
   **追記（同日・T=33..36）**: multiset JS で
   **N(35) = 1,256,529,176,500,791,379,238,860,083,956,216,102,412,000**、
   **N(36) = 88,070,827,256,700,800,632,057,773,653,474,565,264,182,400**、
   **N(37) = 6,351,494,671,853,461,122,147,338,919,745,401,115,220,851,200**、
   **N(38) = 470,944,357,368,983,682,139,062,747,081,570,540,567,157,094,400**
   を計数。A(35), A(36) は計算前に予測登録（prediction_A_m35_36.json・
   2026-12-08T04:24Z・線形トレンド外挿）し**2件とも帯内**
   （+0.0013% / +0.0047%）。A(m) は m=32 極小後 6 ステップ連続で増加
   （A(38) = 4.979123×10⁻⁷）し、δ(m) = ρ(m−1) − 2(m−1) は m=32→38 で
   −0.0000 → +0.0648 → +0.0906 → +0.1180 → +0.1470 と単調増加。
   **上方修正**: 上記の「減衰振動・周期 ≈ 11・振幅半減」の観察は
   m=35..38 で支持されず棄却に近い（m=34 がピークなら δ(35) は減少するはずが
   実際は増加）。比 A(m)/A(m−1) の増分は +0.000320 → +0.000348 と
   ほぼ一定（≈0.00035）に漸近し、A(m) の漸近挙動（定数収束・長周期振動・
   緩やかな増加のいずれか）は open。
   同 follow-up 2 で N(14) は全数検証に昇格（10,974,444 行列・
   違反はスペクトラム単一穴性4件のみで計数不変・詳細は K1841）、
   N(15) も全数検証（323,120,692 行列・fail 0・25 (R,S) サブジョブ）。

12. **系C16（follow-up 3・m=39..42 の計数と δ の初めての減少・2026-12-08 追加）**:
   multiset JS（T=37..40・較正 T=8..10 は公表値 N(10)=18・N(11)=538・
   N(12)=14,424 と完全一致・実行 499/598/665/718 秒・blocks=N/2 全単射・
   byRS 総和一致）により
   **N(39) = 35,875,288,028,881,260,005,849,178,249,183,839,375,915,843,913,600**、
   **N(40) = 2,805,716,320,649,903,805,727,765,838,532,959,277,649,867,349,798,400**、
   **N(41) = 225,092,643,456,592,980,433,995,457,356,104,220,244,384,111,488,268,800**、
   **N(42) = 18,500,837,218,967,131,742,668,578,732,435,286,971,499,519,797,820,454,400**
   を計数。A(39)..A(42) は計算前に予測登録（prediction_A_m39_42.json・
   2026-12-08T06:59Z）し **3/4 帯内・A(42) は帯外**（比 +0.002343 < 帯下端
   0.00312）。**A(m) は m=32 極小後 10 ステップ連続で増加**
   （A(40) = 5.004018×10⁻⁷ で 5×10⁻⁷ を超過・A(42) = 5.029938×10⁻⁷）する一方、
   **δ(m) = ρ(m−1) − 2(m−1) の単調増加は m=42 で初めて破れる**
   （+0.2264 → +0.1921・増分は +0.0274 → +0.0290 → +0.0303 → +0.0302 →
   +0.0189 → −0.0343 と m=40 から減速し m=42 で負に転じる）。比
   A(m)/A(m−1) の増分も +0.000347 → +0.000327 → +0.000170 → −0.000488 と
   3ステップ連続で減少し、follow-up 2 の「増分 ≈ +0.00035 に漸近」の読みは
   棄却。A(m) の漸近挙動は open（増加継続・减速して収束・極大を経て減少の
   いずれも排除されず・A(43), A(44) の予測は prediction_A_m43_44.json に
   事前登録済み・T=41..42 の計数が最初の分岐検査）。

## 証明の骨格

⟹（反例ならDC構造）: WLOG 単独極値 p ∈ X_1。薄類+D2（b=|X_r|∉{2,3}）
より X_r = {v}。t（p の y類位置）が内部（2 ≤ t ≤ s−1）なら c=d=1 となり
剥離補題C(p,w,z)/C(p,w,v) が常に frame 3 を顕在化させ矛盾
（ケースA不可能）。よって t ∈ {1,s}。t=1 では d=1・Y_s={v}（でないと
C(p,z,v)）、c=3 は B=Y_1=3 で frame 3、c=2 は C(p,w,v) で frame 3、
よって c=1: **p, v は対角の二重単独極値**。第2類は =1 が剥離、=2 が
ストリップ和 3（λ_2, ρ_{r−1}=2+1, β_2, τ_{s−1}）でそれぞれ frame 3 を
顕在化するためすべて ≥ 3、薄類で = 3。
⟸（DC構造なら反例）: ストリップサイズは {1}∪[4,∞) に限られ、
サイズ1のストリップは X_1={p}, X_r={v}, Y_1={p}, Y_s={v} のみ。
フレームは ≥4 のストリップを含めばサイズ ≥ 4、含めなければ {p,v} の
部分集合でサイズ ≤ 2。frame 3 は存在し得ない。

## 機械検証（2独立実装・fail-closed）

- witness・族: Python 主系と JS 独立実装が2方法ずつ（類ブロック累積和・
  整数窓直接スキャン）で完全一致。P10・DC(3,3)・RING(3)・BLOCK_EX・
  BLOCK_EX2・LONE7（r=7,s=5 の薄類 m=11 DC構造・6×6 の外側の実在例）
  はすべて薄類・反例・DC構造・欠落 {m−3}。THICK_VARIANT は陰性対照
  （対角二重単独極値だが y 側第2類 2 → 全フレーム実現・反例でない）:
  定理T2の第2類 ≥ 3 条件の必要性の実例。
- 5×5 完全列挙 m=5..11: m ≤ 9 反例 0（K1834 定理2の独立再確認）・
  薄類内同値性違反 0・m=10/11 の 5×5 内反例は P10（+中心点）とその
  鏡映の2集合ずつ。
- 6×6 完全列挙 m=10（全数網羅）: 148,284,540 薄類グリッド行列を列挙し
  28,879,332 集合をフル検査、**薄類反例 128 グリッド = 18 圧縮類行列
  = 6 二面体類型・同値性違反 0**。m=11 は r,s ≤ 6 の部分網羅で
  320 グリッド = 130 行列 = 22 類型・違反 0。
- K1834 witness W10/W10B/W10C と P10 の類サイズ多重集合は
  すべて異なる（非同型性）。
- DCブロック直接列挙（定理T3経由・交叉検証）: ブロック×対角2選択 ⟷
  完全行列の全単射を用い T = 8..10 を全列挙。**m=10: 9ブロック→18行列**
  （6×6 暴力列挙と完全一致・T3の強い交叉検証）、**m=11: 269ブロック→
  538行列**（r,s ≤ 6 の 130 は暴力列挙と完全一致・r=7/s=7 側 408 を
  全数確定）、**m=12: 7,212ブロック→14,424行列**（全検証済み）。
  定理T4 のレシピは m = 10..60 の 51 ケースを block_ok 不変量検査込みで
  機械検証（51/51・両対角形で CE 検証）。
- **計数延長 follow-up（同日・multiset DP）**: 内部列の交換可能性に基づく
  multiset正準化DP（状態 = 列カウントの多重集合 (c0,cL,n0..n3)・
  遷移多重度 C(n0,k0)C(n1,k1)C(n2,k2)）を Python（ネイティブ多倍長）と
  JS（BigInt）で実装。較正: T=8..15 は公表値（DFS・packed DP 一致済み）
  と完全一致、T=11/T=12 の byRS は DFS 全列挙/sample と完全一致、
  T=16..20 は2言語で blocks・byRS とも完全一致、T=16,17 は packed DP
  （dc_dp_count_ext.js・全中間計数の最大値 maxIntermediate を追跡し
  2^53 未満を機械認証）とも一致。**N(18), N(19) は3実装一致**。
  状態数が高々 16·C(S+1,3)（~1.5万）で packed DP の 4^S と桁違いに
  小さく、多倍長により 2^53 障壁を完全回避。
- **計数延長（2026-12-08・4実装2アルゴリズム）**: JS DFS 独立再実装
  （T=8..10 は公表値完全一致で較正）が **T=11 を全列挙・全検証
  （390,992 行列・fail 0・全単射確認）**。公表系 Python DFS の単T版が
  同じ全検証で完全一致。さらに列状態DP（DFSとは独立の計数アルゴリズム）
  を JS/Python の2言語で実装し、**T=8..14 の全てで DFS と完全一致**
  （T=12 の初回照合で DP のキャップ判定 ALL/ANY バグによる 185,486 個の
  不一致を検出・修正後一致。事故記録は実験README）。
  T=15 は JS DP 単独（N(17) = 328,054,694,384 < 2^53 で float64 厳密）。
- **計数延長 follow-up 2（2026-12-08・N(31)..N(34)・A(m)）**: multiset JS
  BigInt を T=29..32 に延長（各 .done マーカー付き・blocks は
  N(m)/2 と一致で全単射確認）。A(m) = N(m)/(2^(m−2)·(m−1)!) の
  m=31..34 値と帯予測の判定は事前登録 JSON に対して実施
  （3/4 帯内・m=34 は +0.023% 帯外）。A(m) の極小・ρ(m)−2m の
  減衰振動は観察であり証明ではない。
  同 follow-up 2 の全数検証（dc_block_fullverify.js・K1841）により
  N(14) は全行列検証、N(15) は 25 サブジョブ全検証に昇格
  （T=13 sample の検証失敗1件は K1841 の m=15 違反100件のうちの1件
  と特定済み）。

- **計数延長 follow-up 3（2026-12-08・N(39)..N(42)）**: multiset JS を
  T=37..40 に延長。較正: T=8..10 は公表値（N(10)=18・N(11)=538・
  N(12)=14,424）と完全一致。構造検査: blocks = N/2（全単射）・byRS 総和 =
  blocks（441/462/483/460 エントリ）すべて PASS。A(39)..A(42) は計算前
  予測登録 (06:59Z) に対して判定し 3/4 帯内・A(42) 帯外（系C16）。
  N(39)..N(42) は multiset JS 単独（Py 照合は今後課題）。

## 限界

- 一般（非薄類）反例の完全分類は open（b ≥ 4 型・W10B 型 c,d ≥ 4 分岐）。
- m=11 の 6×6 暴力列挙は未実施だが、系C11 が DCブロック列挙経由で
  全数 538 を確定済み（7×7 グリッド列挙による独立再確認は今後課題）。
- **N(m) は m = 42 まで確定（系C13+C14+C15+系C16）**。m ≥ 43 は open。
  内訳: N(18), N(19) は3実装（packed+multiset 2言語）、
  N(20)..N(34) は multiset 2言語（T=25..32 は follow-up 2 で Py 再計数が
  blocks・byRS 全一致）、N(35)..N(42) は multiset JS 単独
  （Py 照合は今後課題）。packed DP は T=17 まで（T=18 は状態配列
  4^14×8B×2 ≈ 4.3GB で本環境のメモリ超過。multiset DP はこの制約なし）。
  ρ(m) → 2m は有限計算に基づく経験則（証明なし）・漸近形の定数と
  補正項は open。A(m) の極小位置 m=32 は有限観察。初期に観察した
  ρ(m)−2m の減衰振動（周期 ≈ 11・振幅半減）は T=33..36 の追記で
  棄却に近い（δ は m=41 まで単調増加）が **m=42 で初めて減少**
  （+0.2264 → +0.1921・follow-up 2 の「比増分 ≈ +0.00035 一定」読みも
  3ステップ連続減少で棄却）・A(m) の漸近挙動は open（A(m) 自体は
  m=42 まで10ステップ連続増加・A(43), A(44) の予測は
  prediction_A_m43_44.json に登録済み）。
  N(16)..N(42) は DP 計数のみで DFS 全列挙未実施
  （N(10)..N(15) は DFS 全数検証済み: m=10..13 は元実験・m=14,15 は
  follow-up 2 の全数検証に昇格。DP 側は T2 とブロック不変量で CE 性を担保）。
- 系C10〜C13の「類型」は圧縮類行列の二面体同型（行反転・列反転・転置）による
  分類であり、点集合としての完全同型判定（類の非一様な再配列込み）は
  別概念であることに注意。
- 標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・
  全 closure class は全時点 UNKNOWN・verdict 不消費・check.py/build.py
  未実行（repo全体未取得・慣例開示）・パソコン到達不可（scheduled task 実行）。
