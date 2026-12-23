# W(E6) 自然集合 10 種の分離能 census (新ゴール round 4 / 丸 322–324, 2026-12-24)

round 4 は、立方曲面に付随する自然な有限 W(E6)-集合 10 種の cycle type を全 25 類で
計算し、分離能・置換キャラクタ分解・W(E6)-同変同型を整理した。K 項目 **K3069** を追加。

## 対象と結果 (we6_set_census.py)

自然集合 (size): 27 lines, 36 double sixes (partner sixers), 45 tritangent planes,
72 sixers, 135 intersecting line pairs, 216 skew line pairs, 351 all unordered pairs,
135 line-in-plane flags, 432 sixer-line flags, 432 double-six-line flags。

### 分離能 (distinct cycle types / 25 類)

| set | size | distinct | collisions |
|---|---:|---:|---|
| 27 lines | 27 | 20 | [C10,C12,C23],[C11,C9],[C17,C3],[C19,C5] |
| 36 double sixes | 36 | 24 | [C18,C5] |
| 45 tritangent planes | 45 | 24 | [C18,C19] |
| **72 sixers** | 72 | **25** | なし |
| 135 intersecting pairs | 135 | 23 | [C10,C12],[C11,C9] |
| 216 skew pairs | 216 | 23 | [C10,C12],[C11,C9] |
| 351 all pairs | 351 | 20 | 27-line と同じ 4 衝突 |
| 135 line-in-plane flags | 135 | 23 | int pairs と同じ |
| 432 sixer-line flags | 432 | 20 | 27-line と同じ |
| 432 DS-line flags | 432 | 20 | 27-line と同じ |

- **単独で 25 類を全分離するのは 72 sixers のみ** (10 集合中; 72 roots は同じ集合 K3064)。
- 10 集合の 45 対のうち **24 対** が 2 集合の組で 25 類を分離。
- 大きい集合 (135/216/351/432) は必ずしも分離しない (cycle type は g^n の固定点数を
  読むが全固有値は読まない; K3066 の signed/line 考察と整合)。

### 置換キャラクタ分解 (row 0-based; 全成分が multiplicity-free とは限らない)

- π27 = 1 + χ6(3) + χ20(11)
- π36 = 1 + χ15'(8) + χ20(11)
- π45 = 1 + χ20(11) + χ24(13)
- π72 = 1 + χ6(3) + χ15'(8) + χ20(11) + χ30(15)
- **πint135 = 1 + χ6(3) + 2·χ20(11) + χ24(13) + χ64(20)** (degree 135)
- **πskew216 = 1 + χ6(3) + χ15'(8) + 2·χ20(11) + χ30(15) + χ60(17) + χ64(20)** (216)
- πpairs351 = 2·1 + 2χ6(3) + χ15'(8) + 4χ20(11) + χ24(13) + χ30(15) + χ60(17) + 2χ64(20) (351)
- πflags135 = πint135
- πsixerline432 = πdsline432 = 1 + 2χ6(3) + χ15(6) + χ15'(8) + 3χ20(11) + 2χ30(15) + χ60(17) + 2χ64(20) + χ81(23)

### W(E6)-同変同型 (生成元で equivariance を検証)

- **135 line-in-plane flags ≅ 135 intersecting pairs**:
  flag (line l in plane P={l,m,n}) ↦ pair {m,n}. 全単射・W-同変。
- **432 sixer-line flags ≅ 432 DS-line flags**:
  (sixer S, line l) ↦ (S を含む一意な double six {S,S'}, l). 全単射・W-同変。
- **351 all pairs = 135 intersecting ⊔ 216 skew**。
- 36 double sixes = 36 ±root pairs; 72 sixers = 72 signed roots (K3064)。

## 検証・数値

- **820 ゲート 0 失敗** (前回 817 + WE6CENSUS 3)、**497 テスト OK** (前回 494 + 3)、
  K3069 の knowledge validation エラー 0。
- 全 action の bijectivity、char 分解の整数性・再構成、distinct/collision、同変同型を
  script 内で check。
- **opencode 無料枠の状況**: round 4 では deepseek-v4.1-flash-free と
  muse-ember-1.1-free が **"Free usage limit reached"** で途中終了 (deepseek は
  data 読み込み途中、muse は文献検索の途中)。そのため round 4 の独立検証は
  予備の無料モデル `opencode/flint-v1.1-free` に依頼したが、時間・Windows パス問題で完全再計算は未完 (集合構成の部分確認のみ)。
  round 1–3 では deepseek/muse が動作しており、それらの検証資産は保持。
- 並行レーンの K3067/K3068 (pointside) と衝突しないことを確認 (K3069 は空き)。

## 残る問い・次の方向

1. **Gassmann 同値・分離能の理論**: どの W(E6)-集合が class を分離するか; cycle type
   の情報量; 72-sixers が最小/唯一か (10 集合中)。signed rootct が charpoly を refine
   する一般傾向 (K3066) と関連。
2. **F4/G2 の独立再計算** (round 3 は muse 計算のみ; 今 round は無料枠切れのため
   lead 未再実行)。E7/E8 の Carter 類 (60/112 類) での signed rootct 分離。
3. **zeta の整除関係**: 同変同型 (flags≅int pairs, sixerline≅DSline) から zeta 関数の
   一致; incidence map 135→45 (3-to-1), 216→72 (5-to-1), 432→72/36 などの pullback 関係。
4. **odd q の直接幾何検証** (持ち越し); 135/216/flag スキームの直接点カウント。
5. **配置点数統計の拡張**: K3065 の 10 集合版 (mean/E[X²]/covariance for 135/216/432)。
6. 旧来: twist/H¹, 他 35 クラス Aut, bounds 改善。

## 次回への注意

- opencode CLI の free 枠は共有・時間リセットの可能性; quoto 切れの際は
  `opencode/flint-v1.1-free` など代替または DSH subagent を使う。
- K 番号は並行レーンと衝突しうる; commit 前に origin を確認 (round 4 は K3069)。
- `we6_set_census.py` は e6.py の group/lines/meet と sixer/tritangent 定義を再利用;
  独立再計算は別コードで行う (round4 は flint の部分確認のみ; 完全再計算は次回)。

## ファイル

- スクリプト: `we6_set_census.py`
- 出力: `output/we6_set_census.{json,log}`, `output/run_round4_checks.log`
- K 項目: `research/knowledge/items/K3069-we6-natural-sets-separation-census.md`
- brief: `opencode_brief_round4_ds_verify_20261224.md`,
  `opencode_brief_round4_muse_20261224.md`

## 追記 (round 5, DSH subagent 検証完了 / 丸 327)

- **census-verifier** (`output/subagent_census_verify_report.md`,
  `verify_census.py`, `output/subagent_census_verify_results.json`):
  W(E6) 再列挙・独自共役類 25 類・NS action 再計算・sixers/planes の graph 再構成の上で、
  **10 集合×25 類 = 250 cycle types 全一致**; distinct/collision/pair separation
  (24 対: sixers72 を含む 9 + 含まない 15)、char 分解 10 個、flags135↔int135・
  sixerline432↔dsline432 の W-同変同型 (全 51840 元で equivariance 検証)、
  pairs351=int135⊔skew216 をすべて独立確認。**全主張 confirmed; 数値の refute なし**。
  - **caveat**: `we6_set_census.json` の zeta 文字列は 6 incidence schemes のみ
    (150/150 一致); lines27/ds36/tri45/sixers72 の zeta は companion outputs
    (`scheme_zeta_functions.json`, `root_double_six_zeta.json`) にあり 125/125 一致。
    K3069 の記述をこの位置関係に合わせて修正済み。
- **f4-g2-checker** (`output/subagent_f4g2_verify_report.md`, `verify_f4.py`,
  `verify_g2.py`, `output/subagent_f4g2_f4.json`, `subagent_f4g2_g2.json`):
  F4 (25 類, 48 roots) を 2 通りの生成法で 1152 元・25 類と再構成し
  17/18/12 を confirmed; G2 は charpoly 5, signed 5 だが **line rootct は 3**
  (muse の 5 は誤り; kernel {±I}, image S3 on 2 blocks) と訂正。
  → K3066 の G2 line を 5→3 に修正。
