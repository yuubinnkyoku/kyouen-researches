---
id: K2402
title: "K2401次課題(b)決着 SKIP-WHY: 出版 SS/HYB walk の consume-then-check 構造は D 非依存に sound——全 skip-capable 境界 87,712 を CHAIN（suffix A/B 極値との不等式）/THALES-SKIP（Thales 境界円 a4j=0・極値非正）/UNREACHABLE（bdom_fail 3,248 + last_entry 848 の consumed entry は有効配置で一度も盤内にならない）の 3 場合で被覆し、occupied skip 23,929（chain 13,435 + thales 10,494）は全て構造的に dominated。K2401 の「improving 0/23,929」は運ではなく定理で、出版 SS/HYB の潜在証明ギャップは閉鎖"
kind: computation
status: computed
topics: [n11, soundness, walk-order, certificates, measurement, pruning, proof-audit]
aliases: [SKIPWHY, SKIP-SOUNDNESS, CHAIN, THALES-SKIP, UNREACHABLE, BOUNDARY-CHAIN-CENSUS]
relations:
  - {type: extends, target: K2401, note: "次課題(b)決着: 命題1の occupied skip 23,929 が一度も improving にならない構造的理由を D 非依存全数検証で解明しギャップを閉鎖"}
  - {type: related, target: K2389, note: "符号分割 sublist walk（SS）の境界 fin 構造。本項で出版 SS/HYB 境界チェックの soundness が確定"}
  - {type: related, target: K2390, note: "phase-1-extended hybrid walk（HYB）。同上"}
  - {type: related, target: K2398, note: "walk 順序と fin 境界の会計基盤。census 生成コード（prune1・probe_list_full・split_lists）の verbatim 出所"}
artifacts:
  - {path: research/experiments/n11-skipwhy-1600z-20261215/scripts/skipwhy.py, role: measurement, note: "O0 boundary-chain census + O1 census audit・出版 K2401 kit から census 生成 verbatim・監査 walk core は hyb_gap_audit verbatim+構造記録・決定論的・stdlib のみ・float 不使用"}
  - {path: research/experiments/n11-skipwhy-1600z-20261215/output/skipwhy-log.json, role: log, note: "SKIPWHY_OK checks=184,285 failures=0・O0/O1 全出力・3 回 byte-identical・stderr 空"}
  - {path: research/experiments/n11-skipwhy-1600z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest"}
---

# Skip soundness: why occupied skips never improve (SKIPWHY)

K2401 次課題 (b) の決着。K2401 命題 1 が発見した出版
split/hybrid walk（SS/HYB）の潜在自明性ギャップ——probe を
consume した後に境界 fin/try_cert チェックを走らせるため
スキップ probe が bound 被覆から外れ、occupied skip が
23,929 件発生するのに census 上一度も improving にならない
——の構造的理由を、占有 D に依存しない全数検証で閉じた。
測定は K2401 kit と同一の 229 合成局面（同一 LCG・568,836
ペア・126,518 未解決・NONE 28,682・tests 1,021,162）。

## 命題

1. **SKIP-SOUNDNESS 定理（computed・440 変位の有限全数
   検証・D 非依存）**: 11×11 盤の全 440 変位 × 880 sign
   list の 87,712 クラス境界すべてで、境界で消費される
   新クラス先頭 entry（consumed entry）が境界発火時に
   極値を改善できるかを分類すると:
   - fire-capable 77,496 = **CHAIN 73,880**（A4_ip·|B_j|
     <= A4_j·sufB_ip、すなわち A_j/|B_j| >= A_ip/sufB_ip
     >= 発火時極値ゆえ improving 不可能。A=(r4-d2)/4 の
     厳密性による）+ **THALES-SKIP 368**（全て a4j=0・
     r4_j=d2 の Thales 境界円。fin 発火は極値の存在を
     含意し、境界前の全 entry は r4<=d2 ゆえ極値は非正
     （neg 側は非負）、consumed entry の f=A_j/B_j=0 ゆえ
     improving 不可能。a4j<0 の Thales 境界は 0 件）+
     **UNREACHABLE 3,248**（chain 不等式不成立の
     bdom_fail 境界。consumed entry は有効配置 q1
     （q1, q1+d ともに盤内）で一度も盤内にならない。
     区間論理 entry_reachable と q1 全列挙 brute-force
     の 2 独立実装で reachable=0 が一致）。
   - fire-trivial な last_entry 848 も同様に UNREACHABLE
     （reachable=0）。
   - ゆえに全 skip-capable 境界が 3 場合で被覆され、
     **出版 SS/HYB walk の consume-then-check 構造は
     11×11 盤の全占有 D について sound**。出版 merged
     （probe 前チェック）・interleave（peek）は元より
     sound。K2401 の「improving 0/23,929」は運ではなく
     定理。
2. **O1 census 分解（computed・全出版 pin 再現）**: 独立
   実装で K2401 part N の全 pin を再現（walks 57,364・
   skips 65,230（fin 53,927・cert 11,303）・onboard
   50,739・occupied 23,929・improving_at_skip 0・
   improving_final 0・pairs_with_skips 55,224・NONE
   28,682・pairs 568,836）。skip 65,230 の構造分類:
   **chain_ok 42,445（occupied 13,435・occupied margin
   imp_cross は全て <= -2 で strict domination・tie 0）**
   + **thales_enter 21,069（全 a4j=0・全極値非正・
   occupied 10,494）** + last_entry 1,692 + bdom_fail 24
   **（全て盤外で UNREACHABLE 定理と整合）**。occupied
   23,929 = 13,435 + 10,494 が全て構造的に dominated。
   by_phase: fin skip は全て phase 1、cert skip は全て
   phase 2、phase 3 は 0。

## 検証層

- O0: 440 変位全境界の chain 不等式機械検証（77,128
  境界中 73,880 ok・3,248 fail は全て UNREACHABLE）・
  reachability の 2 独立実装一致（bdom 3,248・last 848・
  thales_neg 0）・thales a4j<0 全数検証 0 件。
- O1: 全出版 pin 再現・margin 符号を imp_cross に統一
  （>0 = improving・pos/neg 両側）し "O1 margin/imp
  consistency" を機械検証・thales 構造（ext_none 0・
  ext_nonpos 21,069・x_pos 0）を機械検証。
- SKIPWHY_OK checks=184,285 failures=0・3 回実行
  byte-identical（run log sha256 fe0b3ee7…・JSON sha256
  1796c6d1…・stderr 空）・~10 s/run・stdlib のみ・
  float 不使用・乱数は開示済み固定 seed LCG のみ。

## grade と次課題

- grade: 命題 1 は 440 変位の有限全数検証による D 非依存
  定理（全占有 D にわたる soundness）。命題 2 は census
  完全測定（229 合成局面・開示済み固定 seed LCG）。
- 意義: (i) K2401 命題 1 の潜在ギャップが閉鎖され、出版
  SS/HYB walk の全測定値が証明級として利用可能になった
  （HYB-S/TSM 系を使う必要はあるが SS/HYB もこれで
  sound）。(ii) 「occupied skip は improving にならない」
  が構造定理になったため、consume-then-check 実装は
  11×11 では修正不要。(iii) UNREACHABLE 境界の consumed
  entry（bdom_fail 3,248 + last 848 サイト）は盤外
  entry のみで、reachable な consumed entry は全て
  CHAIN/THALES で dominated——境界チェックの幾何と
  盤面の到達可能性の相互作用が初めて定量された。
- 開示: **11×11 空盤は UNKNOWN（不変）**・verdicts 不消費・
  check.py/build.py 未実行（repo checkout なし・慣例開示）・
  mount（bank/ledger/df-pn 環境）は scheduled task のため
  到達不可。
- 次課題: K2401 次課題 (a)/(c)/(d) に集約（(a) 実 df-pn
  での TSM 再フィット・mount 必須、(c) TSM を interleave-k
  fin チェックへ・census 内で測定可能、(d) phase-2 の
  fin 待ち設計と exhausted 228,328/228,247 の削減）。
