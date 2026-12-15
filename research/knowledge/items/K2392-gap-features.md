---
id: K2392
title: "K2390次課題(c)決着 GAPFEATURES: 残りギャップ147,563（tight oracle 2,406,646まで）へのd²以外のa-prioriペア特徴の定量測定——g=gcd(|dx|,|dy|)・wk=T_hi^latの符号+大きさbucket（GEN-THIGH閉形式・btest段階の無料副産物・このcensusでは全ペアがT_hi^lat≤0でbucket 0..6）・nbd=binder数（1/2）・d2精確値・dcls=符号正規化変位クラス（probe/bcheckは(dx,dy)に対し並進不変なので最細のa-priori pair key）の7 group keyで拡張メニュー（part I ext4候補全体）を再選択するとdb 2,554,209（pin）→dbg 2,522,184→dbw 2,544,252→dbgw 2,521,029→dbd 2,517,084→full 2,515,795→**dcls 2,509,448=naiveの4.86%=新最良sound構成**（2,143グループ・median 26ペアの過適合域であることを開示）——a-priori pair特徴で回収できるのは44,761=30.3%のみで残り102,802=69.7%はD-content heterogeneity（いかなるa-priori pair特徴でも到達不能・coordinatorのランタイム証明書候補選択が観測する量）——特徴の寄与はg 32,025（支配的）・wk 9,957（弱い）・d2精確 37,125・full 38,414でg+wkはほぼ劣加法的——計測慣行の明確化: published early-brute oracle（2,320,054）はBOTHペア34,847に無課金（route one/noneのみ集計）でBOTH-inclusive下界は2,389,748（+2×34,847）・tight oracleはbtests=2×unresolvedで元々inclusive——残留分解（dcls・eb-inclusive 119,700）: one 47,512/none 72,060/both 128・budget族112,252・wk bucket 6（狭帯域）42,770・g=1 75,699に集中（closure vs certificationがD-content依存するペアそのもの）——best-candidate census: ONE 62,989ペア全てbudget変種（B=∞ 60,801・B=0 2,188）・NONEはbudget 19,638/scan16 9,025/cap 19でstaged_kはper-pair最良にならない——kit GAPFEATURES_OK checks=8573357 failures=0・3回byte-identical・~62s/run・stdlibのみ・float不使用"
kind: computation
status: computed
topics: [n11, pruning, certificates, measurement, coordinator]
aliases: [GAPFEATURES, A-PRIORI-PAIR-FEATURES, DCLS-KEY, BOTH-EXCLUSIVE-EB-ORACLE]
relations:
  - {type: extends, target: K2390, note: "次課題(c)決着: 残りギャップ147,563/234,155へのd²以外のa-prioriペア特徴（g・wk・nbd・d2精確・dcls）。回収上限44,761=30.3%・残りはD-content heterogeneity。次課題(d)もONE側budget-B capはK2387以降メニュー既存でsubsumedと確定"}
  - {type: depends_on, target: K2390, note: "kit（split_hybrid.py）のparts A〜Iをverbatim再利用（part I ext4メニュー2,554,209・oracle 2,406,646/2,320,054の出版pin再現含む）・拡張候補全体（split/hyb/cap/tight）を前提"}
  - {type: depends_on, target: K2373, note: "wk特徴はGEN-THIGH閉形式T_hi^lat（btest段階の無料副産物・per d-class memoized）"}
artifacts:
  - {path: research/experiments/n11-gap-features-0830z-20261215/scripts/gap_features.py, role: measurement, note: "K2390 kit verbatim + part J（7 group key・per-pair cost vector・gap分解・best-census）・stdlibのみ・float不使用・決定論的"}
  - {path: research/experiments/n11-gap-features-0830z-20261215/output/gapfeatures-log.json, role: log, note: "GAPFEATURES_OK checks=8573357 failures=0・parts a〜j・7キーのmenu/group/median/strategy_hist・gaps（tight/eb/eb-incl）・残留分解・best-census・feature census・3回byte-identical・stderr空"}
  - {path: research/experiments/n11-gap-features-0830z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest"}
---

# a-priori pair features beyond d2 (GAPFEATURES)

K2390 次課題 (c) の決着。測定は K2370/K2378/K2381/K2384/
K2387/K2388/K2389/K2390 と同一の 229 合成局面（同一 LCG・
568,836 ペア・126,518 未解決・BOTH 34,847/ONE 62,989/
NONE 28,682）。K2390 kit の parts A〜I を verbatim で再利用
（全出版 pin 再現・part I ext4 メニューと oracle を含む）し、
part J を追加した。

## 設計

part J は part I の census loop を再実行し（同一 walk・同一
健全性検査・J 接頭辞ラベル）、pair の a-priori 特徴で group
key を細分化した拡張メニュー（候補集合は part I ext4 と完全
同一: brute/scan16/staged-k/budget-B/full walk/split/hyb/
cap/tight）を選択し直す。特徴はすべて (dx, dy) のみの純 O(1)
関数（per d-class memoized・btest 段階の無料副産物・brute-all
グループでは memoized lookup として 0 単位計上・開示）:
g = gcd・wk = T_hi^lat の符号+大きさ bucket（W_THRESH
グリッド・この census では全ペア T_hi^lat ≤ 0 で bucket
0..6）・nbd = binder 数（1/2）・d2 精確値・dcls = 符号正規化
変位クラス。**probe と bcheck は (dx, dy) に対し並進不変**
（probe は盤外も含め全 list entry で計上・eval のみ D を参照）
なので、dcls は取り得る最細の a-priori pair key であり、dcls
の per-pair oracle との残りは D-content heterogeneity その
もの（いかなる a-priori pair 特徴でも到達不能）。

## 命題

1. **MENUS（computed）**: db 2,554,209（pin・K2390 出版値）
   → dbg 2,522,184 / dbw 2,544,252 / dbgw 2,521,029 /
   dbd 2,517,084 / full 2,515,795 / **dcls 2,509,448 =
   naive の 4.86% = 新最良 sound 構成**（グループ数
   77/300/205/377/590/637/2,143・median size
   1,265/68/212/65/81/77/26）。全候補が全ペアで sound なので
   per-group 選択は常に sound。dcls は 2,143 グループ・
   median 26 ペアの過適合域（開示・実 df-pn 局面では fit が
   シフトする方向のみ既知）。
2. **GAP RECOVERY（computed）**: tight oracle 2,406,646 まで
   の残りは db 147,563 → dcls 102,802。**a-priori pair 特徴
   の回収上限は 44,761 = 30.3%** で、残り 102,802 = 69.7%
   は D-content heterogeneity。特徴の寄与: g 単独 32,025
   （支配的・btest で既に計算済みの値）・wk 単独 9,957
   （弱い）・d2 精確 37,125・full 署名 38,414。g と wk は
   ほぼ劣加法的（dbgw 33,180）。
3. **BOTH-EXCLUSIVE EB ORACLE（計測慣行の明確化）**: 出版
   early-brute oracle（part F 由来・2,320,054）は BOTH ペア
   に一切課金しない（sum_oracle_eb は route one/none のみ
   集計）。BOTH-inclusive 下界は各 BOTH ペア min(dm2, 2) = 2
   （btest + O(1) BOTH-BINDER-EMPTY 証明書）を課して
   **2,389,748**。tight oracle は btests = 2×unresolved で
   元々 inclusive。gaps は両規約で報告（to_eb 出版慣行 /
   to_eb_incl inclusive）し、per-pair 分解の総和は inclusive
   規約で pin。
4. **RESIDUAL DECOMPOSITION（computed）**: dcls の残留
   （eb-inclusive 119,700・per-pair ≥ 0 を機械検証・総和は
   route_total − (eb_incl − tests) に pin）は one 47,512 /
   none 72,060 / both 128 に分解され、選択戦略族では
   budget 112,252 に集中、wk bucket 6（最狭帯域
   −1/4 < T_hi ≤ 0）が 42,770、g=1 が 75,699 を担う。
   **残留は closure vs certification が D-content に依存する
   ペアそのものに集中**する（= ランタイムでしか観測できない
   情報・coordinator の証明書候補選択の役割の定量裏付け）。
5. **BEST-CANDIDATE CENSUS（computed）**: per-pair argmin
   （ext4 候補全体）は ONE 62,989 ペア全て budget 変種
   （B=∞ 片側 full walk 60,801・B=0 brute 2,188）、NONE は
   budget 19,638（Bnf=∞ 11,937）・scan16 9,025・cap 19。
   staged_k は per-pair 最良にならない（K2387 の否定結果と
   整合）。

## 検証層

- parts A〜I verbatim で全出版 pin 再現（part F 4,719,084
  checks・part I 6,410,614 checks 含む）。
- part J pins: route 計数 34,847/62,989/28,682・per-pair ext4
  oracle の独立再導出（tight 2,406,646・eb 2,320,054）・
  db メニュー == part I ext4（2,554,209）・全細化キー ≤ db・
  full ≤ dbd・dcls ≤ full・per-pair eb gap ≥ 0・分解総和 pin
  （db/full/dcls）。
- part J 健全性: 全 split/hybrid/capped/tight walk が merged
  walk と解決一致・非閉鎖ペアの最終極値一致・全閉鎖に独立
  O(1) blocker 証明書・tight ≤ merged（ペア毎）。
- GAPFEATURES_OK checks=8,573,357 failures=0・3 回実行
  byte-identical（run log sha256 c4069dd6…・JSON c8a55f8f…・
  stderr 空）・~62 s/run・stdlib のみ・float 不使用・乱数は
  開示済み固定 seed LCG のみ。

## grade と次課題

- grade: 命題1〜5 は computed 完全測定（229 合成局面・開示済み
  固定 seed LCG）。**per-group 戦略表は census への拟合値で
  普遍定数ではない**（dcls は特に過適合域・README/item に
  開示）。構造的結論（g の支配性・30.3% 回収上限・残留の
  D-content 依存・wk bucket 6 への集中）が coordinator 実装
  への持ち出し可能な知見。
- 開示: **11×11 空盤は UNKNOWN（不変）**・verdicts 不消費・
  check.py/build.py 未実行（repo checkout なし・慣例開示）・
  mount（bank/ledger/df-pn 環境）は scheduled task のため
  到達不可。開発中バグ 2 件（gap 分解の第一実装が group 合計
  を per-pair コストとして誤用→per-pair cost vector で修正・
  分解総和と published eb oracle の BOTH 無課金慣行の不一致
  →両規約明示と inclusive pin で解決）はいずれも総和 pin の
  不一致として検出し修正。誤 PASS なし。
- 意義: K2390(c)「残りギャップの d² 以外の a-priori ペア特徴」
  への完全定量回答（回収上限 30.3%・g が支配的・wk は微弱）、
  **新最良 sound 構成 dcls 2,509,448 = 4.86%**、eb oracle の
  BOTH 無課金慣行の明確化（inclusive 2,389,748）、残留の
  場所特定（budget 族・狭帯域・g=1・ONE 47,512 を含む）と
  「残りはランタイム観測の領分」という構造事実。
- 次課題:
  (a) 実 df-pn 探索局面での拡張表の再フィット（mount 必須・
      K2378(a)〜K2390(a) と統合）。
  (b) dcls 表の実用化: 2,143 グループの (dm2, dcls) → 戦略
      写像の圧縮（g/wk/d2bucket への fold-back・デフォルト
      戦略への fallback）と、実装時の表サイズ vs 効果の
      トレードオフ測定（db との差 44,761 のうち fold-back
      で何を残せるか）。【→ K2394 で決着】
  (c) 残留 102,802（tight）のランタイム側: budget-B の
      per-pair 最適 B は hindsight であり事前には決まらない
      （B=0 で brute・B=∞ で walk の間の放棄点選択がまさに
      残留の正体）ので、早期放棄規則のランタイム設計
      （coordinator の証明書候補選択）が唯一の回収路である
      ことの実装検証（mount 必須の実局面測定と統合）。
  (d) K2390(b) closed 過走査の構造（低優先・cap 掃引の
      単調性から中間点の存在は疑わしいまま）。
