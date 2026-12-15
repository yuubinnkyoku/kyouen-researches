---
id: K2381
title: "帯端点 full-board walk BANDWALK: BAND-FINAL早期打ち切り定理で非空12,209ペアの端点をbruteなしで確定（87.3%が早期証明・平均129.7 probe・W/R/brute三重一致・witness λ*全例O(|D|)検証）・GEN-THIGH O(1)端点法則を126,518ペア全例検証（binder∈D⟺equality・両binder∈D⟹空34,847/34,847）・出版l2p会計完全再現（probe hist・cost_at_k含む全pin）・コストは正直な否定結果: 残渣walk 2.21M vs brute 0.76M（|D|≤115ではbrute勝利・crossover dm2≈181）。K2378 次課題 (b)(c) 決着"
---

# 帯端点 walk と BAND-FINAL 早期打ち切り (BANDWALK)

K2378 次課題 (b)(c) の決着。level-1+L2 後の残渣（本当に非空な
12,209ペア）について、出版 pipeline の「H=4 窓全走査（平均82.7
probe）+ O(|D|) brute fallback」を、**full-board walk 1本で端点
まで確定する**実装に置き換え、GEN-THIGH（K2373）の O(1) 閉形式
との接続を全例機械検証した。測定は K2370/K2378 と同一の229合成
局面（同一LCG・同一族）。

## 命題

1. **THEOREM BAND-FINAL（手証明・機械検証）**: dクラス別
   full-board probe list（出版H=4窓リストをそのまま接頭辞に
   含む・窓外はボード到達可能オフセット全て・420-580要素）
   を (r4, ux, uy) 順に走査し、r4 ≤ R（R ≥ d²）まで処理した
   時点で、残り全オフセットは A = (r4−d²)/4 ≥ (R+4−d²)/4 > 0
   （r4 ≡ d² mod 4）なので、残り接尾辞の Bmax = max|B| に対し
   残り全 f = A/(2B) は |f| ≥ (R+4−d²)/(8·Bmax)。よって
   4·A_hi·Bmax ≤ (R+4−d²)·B_hi かつ 4·A_lo·Bmax ≤ −(R+4−d²)·B_lo
   （整数 cross-mult）で両側 running extreme が確定、未出現側は
   接尾辞にその B 符号がなければ確定。**BAND-FINAL は閉じない
   ペアにしか発動しない**（確定済み extreme は更新不能 ⟹
   以後閉鎖不能）ので空帯を隠すことはない。
2. **二重 walk 設計**: walk R（BAND-FINAL 無効・出版 l2p 走査
   の全盤拡張）が出版会計を正確に再現し（窓接頭辞が同一順序・
   閉鎖ペアで W/R が全ての probe 数・証明書で一致を機械検証）、
   非空ペアでは W の早期確定端点 = R の全走査端点 = 独立 brute
   端点の三重一致を12,209ペア全例で機械検証。
3. **帯証明書**: 非空ペアの (T_lo, T_hi) は達成点つきで O(1)
   自己整合検査（A/B 一致・B 側・D 所属）＋ midpoint witness
   λ* = (T_lo+T_hi)/2 の O(|D|) 検証（全 p∈D で
   A_p − 2λ*B_p > 0）。**端点は D 上の大域最小なので O(1) 検証
   は不可能**（空側の O(1) 証明書と対称に、コスト開示の上で
   O(|D|) 検証層を明示）。
4. **GEN-THIGH 接続（K2373・全126,518未解決ペアで機械検証）**:
   T_hi(D) ≥ T_hi^lat で equality ⟺ binder ∈ D（反射側も同様）。
   hi equality 66,516・lo equality 66,167・両 binder ∈ D は
   34,847 全例が空帯（O(1) 空証明の再導出）。非空ペアの内訳は
   hi O(1) 3,371・lo O(1) 3,155・どちらも 5,683（53.4%が最低
   1側 O(1) 端点）。binder は w + s₁·d'（v'·w = 1 拡張
   Euclid・s₁ = g/2 − w·d'/d'² の最近接整数・半整数なら2点）で
   d だけから O(1)。K2373 の簡約形（σ₁ = w·d' mod d'²）と
   非簡約形の同値を全クラスで機械検証。
5. **出版会計完全再現（part B/C pin）**: K2370 全集計に加え
   K2378 l2p 会計の全 pin を新規実装で再現:
   probes_closed 770,066・evals_closed 333,103・probes_full
   1,010,154・evals_full 322,000・shell hist・**probe hist
   （63キー・和114,309）**・closed_at_k 曲線・**cost_at_k 曲線**
   ・pipeline2p K=16 3,466,648・guarded 3,441,683。
6. **BAND-FINAL 実測（part C）**: 10,665/12,209 = 87.3% が
   リスト終端前に確定（窓内 7,310・exhaust 1,544）。確定シェル
   分布 {1:12, 2:632, 3:1838, 4:4828, 5:1254, 6:1076, 7:289,
   8:90, 9:174, 10:104, 11:61, 12:28, 13:63, 14:216}。平均
   129.7 probe + 27.4 eval + 24.1 bcheck = 181.2 単位/ペアで
   全走査（420-580）の約30%に削減。
7. **pipeline 会計と正直な否定結果（part D・コスト単位開示:
   probe/eval/bcheck 各1・bcheckは新単位でwalk Wのみ）**:
   bandwalk pipeline（brute fallback 完全撤去）4,498,263 =
   naive の8.7%（level-1のみ19.6%の2.25分の1）だが、**出版
   pipeline2p K=16（6.7%）には届かず**。残渣12,209ペアに限れば
   walk 2,212,059 vs brute 761,075 と **2.9倍高コスト**（合成
   局面の |D| ≤ 115・平均 dm2 62.3 では brute が安い）。walk の
   per-pair コストは |D| 非依存（181.2）なので **coordinator
   交叉点は dm2 ≈ 181**: 実証明の大領域（dm2 > ~181 または
   D パスのメモリトラフィックが支配的）では walk が brute を
   置換し、それ未満では guarded K=16 + brute が最良測定構成の
   まま。K2378(c) は「盲目的勝利」でなく交叉点つきの定量的
   回答で決着。
8. **帯構造統計（part C・初測定）**: width < 1 が 7,884/12,209
   （64.6%）・λ=0 が帯内 3,144・片側帯 770+892・hi 達成点が
   Thales 円盤内 4,289。coordinator の certificate 候補選別
   （狭帯・円盤内達成点）への入力。

## gradeと次課題

- grade: 命題1-4は手証明（恒等式・符号事実は機械検証・float
  不使用）。命題5-8はcomputed完全列挙（合成局面族は開示済み:
  K2370/K2378 と同一の固定seed 64-bit LCG と3決定的構造化順序）。
  BANDWALK_OK checks=3,765,845 failures=0・3回実行 byte-identical
  （log と JSON の sha256 一致・stderr 空）・~18s/run。
  **11×11空盤は UNKNOWN（不変）**・verdicts 不消費・check.py/
  build.py 未実行（repo checkout なし・慣例開示）。
- kit: research/experiments/n11-band-endpoint-walk-0445z-20261215/
  （MANIFEST-sha256付き、scripts/band_endpoint_walk.py +
  output/bandwalk-log.json + run{1,2,3}.{log,err} + README.md）。
- 開発中バグ4件を開示・出版前修正（誤PASSなし）:
  ①ext_gcd_solve が負入力で a·x+b·y = −1 を返す場合（−6..6
  互いに素格子で48件・符号正規化で修正・lat_band の恒等式
  check が失敗したはずの箇所）②probe list 初版が [−10,10]² に
  クリップし出版窓 box（|u|>10 の全 q1 で盤外オフセット含む）
  と不一致 → probes_full が 2,064 短い（出版 box を verbatim +
  窓外ボード到達域で修正）③K-budget 会計が閉鎖ペア分支内のみで
  band ペアの窓 snapshot が cost_at_k に全く加算されず（差が
  窓 snapshot 和に一致）→ 全未解決ペアで実行するよう修正
  ④A3 bound-law 検証がクラス毎 O(n²) で遅すぎ → 境界3点検査
  + d² ≤ 2 クラスは全件（法則は r4 単調性と接尾辞 max 定義から
  自明・検査は保険）。
- 番号注記: K2381 は開発中の仮定で、push 直前の HEAD 再取得で
  最新 item が K2380（04:15:11Z）であることを確認し番号維持。
- 次課題:
  (a) 実 df-pn 探索局面での測定（mount 必須・K2378(a) と統合）:
      大領域での dm2 > 181 交叉点の実効検証・s5 verdict cache
      との相互作用。【→ K2384 で crossover は dm2 ≈ 139 に前進
      （実局面測定は K2384(a) として継続）】
  (b) coordinator 候補選別への帯構造統計（width < 1・円盤内
      達成点・λ=0 帯内）の組込みと、53.4% の O(1) 端点
      （binder ∈ D）の優先ルート化。【→ K2384 で決着】
  (c) BAND-FINAL の bcheck コスト削減（確定シェル分布の
      裾野 5-6 を刈る接尾辞側ボックス制限）と、両側 binder
      テストによる窓内早期確定の前倒し。【→ K2384 で決着:
      BOTH-BINDER-EMPTY の定理化（O(1) 空証明書）と符号分割
      sublist 片側 walk で残渣 139.4/ペア・crossover dm2 ≈ 139】

