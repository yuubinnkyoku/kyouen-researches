---
id: K2384
title: "O(1) binder routing BINDROUTE: LEMMA LAT-NONPOS（d²≥2でT_hi^lat≤0・g=1はd'²=2のσ₁奇数→δ₁=0とd'²≥3の1/d'²+δ₁²≤7/12<d'²/4）とTHEOREM BOTH-BINDER-EMPTY（両binder∈D⟹空・K2381の経験的34,847/34,847をO(1)空証明書に格上げ・手証明）で未解決126,518ペアをBOTH/ONE/NONEにルーティング——ONE側は符号分割sublist片側walk（per-side BAND-FINAL・閉鎖93.6%がシェル0・平均5.08単位）・残渣walk 181.2→139.4/ペア（crossover dm2≈181→139）・binder-diverted pipeline2p K16 hybrid 3,169,680=naiveの6.15%で出版最良 guarded K16（3,441,683・6.67%）を7.9%下回る新最良構成・COR-LAM0-NOBINDER（binder∈Dの非空帯にλ=0は入らない・0/6,526全例）。K2381 次課題 (b)(c) 決着【→ K2387 で hybrid「新最良」主張は訂正・撤回】"
---

# O(1) binder routing と BOTH-BINDER-EMPTY (BINDROUTE)

> **訂正（K2387・2026-12-15）**: 命題7の binder-diverted
> pipeline2p K16 hybrid 3,169,680 = naive の6.15%「新最良
> 測定構成」の主張は**撤回**。残渣項（unres_nonempty×dm2）
> は K16 窓 scan が閉鎖しない空帯非 divert ペア 5,659 件の
> brute（277,160 単位）を数えておらず不全。sound 値
> 3,446,840 は guarded K16 3,441,683 を下回らない
> （【→ K2387】 per-pair 監査・hybrid_sound 曲線は全 K で
> guarded16 不成立）。本項の定理（LAT-NONPOS・
> BOTH-BINDER-EMPTY・COR-LAM0-NOBINDER）・ルーティング
> census・routed pipeline 3,669,653・残渣 walk 139.4/ペア・
> crossover dm2 ≈ 139・その他全 pin は影響を受けない。

K2381 次課題 (b)(c) の決着。K2381 が確立した GEN-THIGH
equity law（T_hi(D) ≥ T_hi^lat・equality ⟺ binder ∈ D・反射側
も同様・126,518ペア全例機械検証済み）を、未解決ペアの
3-way ルーティングに変換し、欠けていた一片を定理として
補った。測定は K2370/K2378/K2381 と同一の229合成局面
（同一LCG・同一族・568,836ペア・126,518未解決）。

## 命題

1. **LEMMA LAT-NONPOS（手証明・機械検証）**: d² ≥ 2 ならば
   T_hi^lat ≤ 0。g ≥ 2 は K2373 BAND-EMPTY-G2（等号は
   d ∈ {±(2,0),(0,±2)} のみ）。g = 1（d'² = d² ≥ 2）は
   d'² = 2 で σ₁ = w·d' mod d'² が常に奇（v'·w = 1 の偶奇
   論法）⟹ ρ' = 1/2 ⟹ δ₁ = 0 ⟹ T_hi^lat = 0、d'² ≥ 3 では
   1/d'² + δ₁² ≤ 1/3 + 1/4 = 7/12 < d'²/4。盤面 d クラス
   436件全件で t_hi ≤ 0 を機械検証。
2. **THEOREM BOTH-BINDER-EMPTY（手証明・機械検証）**: d² ≥ 2
   で binder ∈ D かつ反射 binder ∈ D ならば帯は空。
   T_hi(D) = T_hi^lat・T_lo(D) = −T_hi^lat（equity law の
   ⟸方向は binder の格子大域極値達成から自明）なので、
   非空 ⟺ T_lo(D) < T_hi(D) ⟺ T_hi^lat > 0 が LAT-NONPOS
   と矛盾（等号 T_hi^lat = 0 の場合は 0 < 0 不成立で空）。
   **K2381 の経験的観察（34,847/34,847 空）を健全な O(1)
   空証明書に格上げ**。全34,847 BOTH ペアで brute 空と
   証明書チェーン（D 所属・B = ±g・f = ±t_hi・t_hi ≤ 0）
   を機械検証。
3. **COR-LAM0-NOBINDER（手証明・機械検証）**: binder ∈ D
   （どちらか片側でも）の非空帯に λ = 0 は入らない。
   λ=0 帯内 ⟺ T_lo < 0 < T_hi だが、既知側端点は
   ±t_hi ≤ 0（または ≥ 0）で一方の不等号が必ず不成立。
   機械 census: hi-only 0/3,371・lo-only 0/3,155・
   λ=0 帯内 3,144 ペアは全て NONE ルート。
4. **ルーティング（K2381(b) の coordinator 組込み）**:
   未解決ペアは btest 2単位（側毎の O(1) 所属判定・オフ
   セットは d クラス毎 memo）で BOTH（34,847・全空・
   O(1) 空証明書・走査ゼロ）/ ONE（62,989・既知側端点が
   O(1) 確定・未知側のみを符号分割 sublist で walk）/
   NONE（28,682・K2381 の両側 full walk）に振り分けられる。
   ONE 側の健全性: 既知側極値は D 極値と一致（binder が
   格子大域極値を D 内で達成）・running 未知側極値は単調
   なので known 値との最初の交叉が有効な閉鎖・未知側
   達成点は per-side BAND-FINAL が発動する前に必ず probe
   される（確定極値は更新不能）ので閉鎖ペアを取り逃がさ
   ない。routed 閉鎖 probes ≤ 複製 walk R probes を
   56,463 全例で機械検証。
5. **per-side BAND-FINAL（K2381 定理の片側適用・機械検証）**:
   符号分割 sublist 上でも同じ定理が成立（残り接尾辞の
   A ≥ a4min/4 は r4 単調性から不変・sublist Bmax ≤
   full Bmax は bound を強化するのみ）。d² ≤ 8 クラスで
   （境界 × 候補極値）324,924 ケースの直接 brute で
   十分性を検証。ONE 側 walk は既知側符号の probe を
   全てスキップ（probe 約半減）。
6. **測定（part C・全 pin 一致）**: ルート census
   BOTH 34,847 / hi-only 31,669 / lo-only 31,320 / NONE
   28,682（K2381 binder 統計から導出値と一致）。ONE 側
   閉鎖 56,463 のうち 52,876（93.6%）がシェル 0 で閉鎖
   （既知側 T_hi^lat ≤ 0 を最初の未知側 D 点がほぼ確実に
   交差）・平均 5.08 単位 vs 同ペアの K16 scan 11.01 単位。
   非空帯: routed 6,526 ペア平均 86.9 単位（K2381 full
   walk 181.2 の48%）・NONE 側 5,683 ペア平均 199.8・
   合計残渣 1,702,382 = 139.4/ペア（出版 2,212,059 =
   181.2/ペアから23%削減）。
7. **pipeline 会計（part D・正直な交叉点報告）**:
   - binder-routed pipeline（brute 撤去）: 3,669,653 =
     naive の7.11%（btest 253,036 + routed 853,848 +
     full walk 1,541,607 + level-1 1,021,162）。guarded16
     3,414,784 は guarded K16 3,441,683 を僅かに下回る。
   - **binder-diverted pipeline2p K16 hybrid（level-1 +
     btest + 非 divert ペアの K16 scan + 残渣 brute）:
     3,169,680 = naive の6.15%・出版最良 guarded K16
     （3,441,683・6.67%）を7.9%下回る新最良測定構成**。
     BOTH ルートは K16 scan 241,144 単位（平均6.92/ペア）
     を2 btest で置換。
     **【→ K2387 で訂正・撤回】**: この会計は不全（残渣項が
     非空帯12,209ペアのみで、K16 scan 未閉鎖の空帯非
     divert ペア5,659件の brute 277,160 単位が欠落）。
     sound 値は 3,446,840 で guarded K16 を下回らない。
   - 残渣 walk は |D| 非依存のまま 139.4/ペアに下がるので
     **walk-vs-brute crossover は dm2 ≈ 181 → 139 に前進**。
     本 census（|D| ≤ 115・平均 dm2 62.3）では残渣は依然
     brute 勝利（761,075）で、pure routed pipeline より
     hybrid が最良という結果は K2381 と同様の正直な
     定量結果。実証明の大領域（dm2 > 139）では routed
     pipeline が brute を置換。
8. **検証層**: 全ルートの端点・閉鎖・帯 witness λ* を
   独立 brute（ground truth）と全ペアで照合。K2370/
   K2378 の level-1・brute・l2p scan・K-budget 全 pin と
   K2381 の binder 統計・帯統計（width・λ=0・hi_none/
   lo_none）全 pin を再現。

## gradeと次課題

- grade: 命題1-5は手証明（恒等式・符号事実は機械検証・
  float不使用）。命題6-8はcomputed完全列挙（合成局面族は
  開示済み: K2370/K2378/K2381 と同一の固定seed 64-bit LCG
  と3決定的構造化順序）。BINDROUTE_OK checks=4,352,311
  failures=0・3回実行 byte-identical（log と JSON の
  sha256 一致・stderr 空）・~19s/run。
  **11×11空盤は UNKNOWN（不変）**・verdicts 不消費・
  check.py/build.py 未実行（repo checkout なし・慣例開示）。
- kit: research/experiments/n11-binder-routing-0550z-20261215/
  （MANIFEST-sha256付き、scripts/binder_routing.py +
  output/bindroute-log.json + run{1,2,3}.{log,err} +
  README.md。level-1/brute/probe list/band walk/GEN-THIGH
  節は出版 K2381 kit から verbatim）。
- 開示: hi_in_disk/lo_in_disk は brute 達成点基準で計算
  （K2381 は walk 達成点基準・tie で点が違い得るため
  pin なし）。bandwalk pipeline 4,498,263 は出版定数として
  参照（ONE ルートペアの full walk を再実行しないため
  再導出せず・kit README に開示）。
- 次課題:
  (a) 実 df-pn 探索局面での測定（mount 必須・K2381(a)/
      K2378(a) と統合）: dm2 > 139 交叉点の実効検証・
      ルーティングと s5 verdict cache の相互作用。
  (b) BOTH-BINDER-EMPTY の level-1 前段統合: binder テスト
      を prune1 に組み込み REJECT_BOTH を返す interface
      （midrow/blocker と同じ O(1) 判定列に並べる）・
      reject 率の再測定。
      【→ K2387 で決着: REJECT_BOTH verdict 列は btest 段階
      がそのまま統合で追加コストゼロ・binder 前倒し
      （blocker 前 1,744,266 / midrow 前 1,653,850 vs 現行
      1,274,198）は逆効果と測定】
  (c) ONE 側閉鎖のシェル0集中（93.6%）を利用した窓内
      前倒し: binder テスト陽性ペアは窓 scan をスキップ
      して直接 sublist walk を起動する構成の実装と会計。
      【→ K2387 で決着: front(16) = 3,026,101 = naive の
      5.86%・guarded K16 を12.1%下回る。さらに (G, B)
      適応sweep・early-brute G0=24 で 2,848,753 = 5.52%】
  (d) COR-LAM0-NOBINDER の coordinator 側活用: λ=0 帯内
      （Thales witness・3,144 ペア）は NONE ルートに全て
      集中するので、Thales 候補の優先順位付けは binder
      テスト陰性ペアに絞ってよい。
