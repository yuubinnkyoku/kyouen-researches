---
id: K2398
title: "K2390次課題(b)/K2396次課題(d)決着 INTERLEAVE: 符号分割sublistのr4クラス交互走査（interleave-k walk）はk=1で単一順序として最良1,328,980（merged比−212,627=−13.79%）・利得はmerged-certified/exhaustedペアに集中（−153,647/−154,203・closedでは+95,223と悪化）しexhaustedゼロを達成・HYB closed過走査（+549,059）はphase-1 depthが支配（84.2%/84.5%・closedペアの79%でphase-1単独がmerged閉鎖費を超過）・per-group adaptive menuは全グループで全interleave変種を支配しext5=ext4=2,554,209不変・walk-family floor（17変種per-pair min）は1,122,179=merged比−27.2%"
kind: computation
status: computed
topics: [n11, pruning, certificates, measurement, walk-order, coordinator]
aliases: [INTERLEAVE, INTERLEAVE-K-WALK, CLOSED-OVERWALK-STRUCTURE, WALK-FAMILY-FLOOR]
relations:
  - {type: extends, target: K2396, note: "次課題(d)決着: K2390(b) closed過走査の構造。kit（exc_rule.py）parts A〜Lをverbatim再利用しpart Mを追加"}
  - {type: extends, target: K2390, note: "次課題(b)決着: 両側r4同調interleave設計の定量評価とclosed過走査のphase-1 depth分解"}
  - {type: depends_on, target: K2389, note: "符号分割sublist walk（SS-NF/SS-PF）とhybrid walk（HYB-NF/HYB-PF）の設計・会計を前提"}
  - {type: related, target: K2392, note: "walk順序適応の残留余地はwalk-family floor 1,122,179（merged比−27.2%）で定量化。dcls表の適応とは別軸"}
artifacts:
  - {path: research/experiments/n11-interleave-1145z-20261215/scripts/interleave.py, role: measurement, note: "K2396 kit verbatim + part M（M1 re-pin/M2 interleave-k walk掃引/M3 closed構造/M4 family floor/M5 ext5メニュー・決定論的・stdlibのみ・float不使用）"}
  - {path: research/experiments/n11-interleave-1145z-20261215/output/interleave-log.json, role: log, note: "INTERLEAVE_OK checks=16426253 failures=0・part M全出力・3回byte-identical・stderr空"}
  - {path: research/experiments/n11-interleave-1145z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest"}
---

# Interleaved sign-split walk (INTERLEAVE)

K2390 次課題 (b) / K2396 次課題 (d) の決着。測定は
K2370/K2378/K2381/K2384/K2387/K2388/K2389/K2390/K2392/
K2394/K2396 と同一の 229 合成局面（同一 LCG・568,836
ペア・126,518 未解決・BOTH 34,847/ONE 62,989/
NONE 28,682・tests 1,021,162）。K2396 kit の parts A〜L
を verbatim 再利用し、part M を追加した。part M は
part I と同一の census loop を再実行して 5 walk
（merged/SS-NF/SS-PF/HYB-NF/HYB-PF）の全集計を
part I に pin する。

## 設計

interleave-k walk は符号分割 sublist を k r4 クラス毎に
neg/pos 交互に走査する（最初のチャンク側 = first）。
per-side suffix fin bound・クラス境界の bcheck は 1 回
のみ課金（切替時の二重課金なし）・極値更新後 1 bcheck・
両側 final で certified・走査極値の交叉で closed・final
側は再走査しない。健全性は per pair 機械検証: closed は
merged と一致（同一 closed 集合）・closed ペアは
verify_cert・非 closed ペアは極値一致・term 型は
{closed, certified} のみ。

## 命題

1. **INTERLEAVE-K 曲線（computed・M2）**: k について
   単調増加。最良は first=pos, k=1 の **1,328,980
   （merged 1,541,607 比 −212,627 = −13.79%）**。
   neg/1 1,329,521・k=2 約 1.343M・k=4 約 1.443M・
   k=8 約 1.661M・k=16 約 1.845M・k=32 約 1.900M
   （HYB-NF 1,869,703 へ収束）。細粒度交互が良好域で、
   粗粒度は順次 hybrid walk に退化する。
2. **利得の所在（computed・M2・機械検証済分解）**:
   −212,627 は merged-certified ペア −153,647
   （579,449 vs 733,096）+ merged-exhausted ペア
   −154,203（248,053 vs 402,256）− merged-closed
   ペアでの悪化 +95,223（501,478 vs 406,255）に厳密
   分解される。interleave は **exhausted ゼロ**: merged
   が exhaust する 739 ペアを含む 5,683 ペアを全て
   certified で終端し、closed は merged と同一の
   22,999 ペア。k=1 は「closed では merged 的・
   certified/exhausted では hybrid 的」に振る舞う単一
   順序である。
3. **CLOSED 過走査の構造（computed・M3・K2390(b) の
   決着）**: HYB closed 過走査（best-side 955,314 vs
   merged 406,255・+549,059/22,999 closed ペア）は
   **phase-1 depth が支配**: phase-1 単独コストは
   885,876（nf）/ 890,605（pf）で、片側 hybrid closed
   費（1,051,558/1,054,139）の 84.2%/84.5%、merged
   閉鎖費全体の 2.18 倍。closed ペアの 18,159（nf）/
   18,194（pf）/22,999 = 79.0%/79.1% で phase-1 単独が
   既に merged 閉鎖費を超過。final 側再走査は残り
   約 16% に過ぎない。phase-1 会計は hybrid walk 会計の
   正確な鏡写しで prefix 性を機械検証（fin 理由なら
   ph1 ≤ u_hyb・term 理由なら ph1 = u_hyb）。
4. **EXT5 メニュー（computed・M5・否定的決着）**:
   12 interleave 候補を part-I の per-dm2 /
   per-(dm2,d2bucket) メニューに追加しても **flip 0 件・
   両粒度で ext5 = ext4 = 2,554,209 / 2,712,834 不変**。
   全グループで既存の選択候補が全 interleave 変種の
   グループ和を上回る（flips=0 は dn_cost ≤ inter_min
   の per-group 不等式を含意し、メニューの none-cost
   成分は最良単一 interleave 1,328,980 以下）。interleave
   の大域利得は per-group 選択（closed-heavy グループは
   merged・certified/exhausted-heavy グループは hybrid）
   で既に回収済み。出版 sound 構成は不変。
5. **WALK-FAMILY FLOOR（computed・M4）**: 17 変種
   （5 出版 + 12 interleave）の per-pair min = 
   **1,122,179**（merged 比 −27.2%・最良単一順序
   1,328,980 比 −15.6%）。interleave 単独の hindsight は
   1,248,120（−19.0%）。これは 17 変種族内の walk 順序
   適応の hindsight 上界で、per-group メニューが実現する
   のはその一部（per-pair 選択が必要な残りを定量化）。

## 検証層

- parts A〜L verbatim で全出版 pin 再現（part-I walk
  totals・term-type costs・part-J features・part-K
  lattice・fold-back・例外曲線・L4 CV）。
- part M pins: NONE 計数・5 walk totals・merged/hyb
  の term-type 別 costs/counts（part I 同一 run）。
- interleave per-pair: closed 一致・verify_cert・極値
  一致・term 型有効（全 28,682 ペア × 12 変種）。
- phase-1 mirror: prefix 性（fin/term 別・全ペア）。
- M5: ext2==ext3==ext4 totals の機械検証（両粒度）を
  前提に extended2 表を ext4 base として使用（part I は
  ext4 の per-group 表を格納せず total のみ・開示）。
- INTERLEAVE_OK checks=16,426,253 failures=0・3 回実行
  byte-identical（run log sha256 adf5e217…・JSON
  119ab99d…・stderr 空）・~290 s/run・stdlib のみ・
  float 不使用・乱数は開示済み固定 seed LCG のみ。

## grade と次課題

- grade: 命題1〜5 は computed 完全測定（229 合成局面・
  開示済み固定 seed LCG）。walk 順序族は census への
  測定であり普遍定数ではない。
- 意義: K2390(b)/K2396(d) への完全定量回答。
  (i) 両側 r4 同調 interleave は単一順序として merged を
  13.79% 下回り K2390(b) の予想（cap 掃引単調性から
  中間点の存在は疑わしい）を上回る結果——ただし
  (ii) per-group adaptive menu はそれを全グループで支配
  するため構成としての価値はゼロ（ext4 不変）、
  (iii) HYB closed 過走査の正体は phase-1 depth
  （79% の closed ペアで phase-1 単独 > merged 閉鎖費）
  で、final 側の再走査ではない——cap/tight の失敗機構
  と整合し、per-side 早期 fin 化の設計余地は phase-1
  の走査深度にあり、(iv) 族内適応の理論上限は
  floor 1,122,179（−27.2%）で、per-group 選択を超える
  残りは per-pair 選択の領分。
- 開示: **11×11 空盤は UNKNOWN（不変）**・verdicts 不消費・
  check.py/build.py 未実行（repo checkout なし・慣例開示）・
  mount（bank/ledger/df-pn 環境）は scheduled task のため
  到達不可。開発中バグ 2 件（誤 PASS なし・いずれも実行時
  即検出: inter_best/fam_floor の nonlocal 忘れで
  UnboundLocalError・M5 の非格納 extended4 per-group 表への
  KeyError。後者は extended2 表を ext4 等価として使用し
  totals 一致を機械検証する設計に修正）。番号: 並走
  EXC-KCURVE セッション（1115z・K2397）との同窓レースに
  より、本 kit は 0330z 先例に従い K2397 から K2398 へ
  改番（(1/2) コミット message はレース前の K2397 の
  まま・出版物に K 番号は含まれず・script docstring の
  provisional 表記は無変更で検証済み run と byte-identical）。
- 次課題:
  (a) 実 df-pn 探索局面での拡張表再フィットとメニュー実効
      確認（mount 必須・K2378(a)〜K2396(a) と統合）。
  (b) phase-1 depth の構造的削減: closed ペアの phase-1
      走査深度を下げる per-side bound の強化（per-side
      suffix fin bound の tighter 化・r4 クラス境界の
      情報伝播）。floor までの残り 419,428 のうち
      walk 順序側で回収可能な分の見極め（census 内で
      測定可能・mount 不要だが今回未実施）。
      【→ K2401 で決着: TSM fin bound（per-side suffix
      A/B min/max）で phase-1 depth は 885,876→468,016
      （-47.2%）・walk 順序側は (dm2,d2bucket) per-group
      選択で gap の 93.0% が回収可能（per-pair 残差
      53,393）】。
  (c) 残留 102,802（tight）のランタイム側: 早期放棄規則
      （coordinator 証明書候補選択）の実装検証
      （mount 必須・K2392(c)/K2394(b)/K2396(b) と同一課題）。
