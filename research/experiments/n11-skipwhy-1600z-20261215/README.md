# N11 SKIP-WHY kit (K2402, long lane 1600z, 2026-12-15)

K2401 次課題 (b) の決着キット。出版 SS/HYB walk の境界
fin/try_cert チェックの潜在 soundness ギャップ（K2401 命題 1:
consume 後評価でスキップ probe が bound 外・occupied skip
23,929 件・census 上 improving 0）の構造的理由を、D 非依存の
全数検証で閉じる。測定対象は K2401 kit と同一の 229 合成局面
（同一 LCG・568,836 ペア・126,518 未解決・NONE 28,682・
tests 1,021,162）の証明会計。census 生成（prune1・
probe_list_full・split_lists・lat_band・LCG）は出版 K2401
kit（tsm_walk.py・sha256 4d7218ae…）から verbatim、監査
walk core は K2401 hyb_gap_audit の verbatim 複製に構造
記録を追加したもの。

## 内容

1. **O0 boundary-chain census（D 非依存全数検証）**: 440
   変位 × 880 sign list × 87,712 クラス境界すべてについて、
   境界で消費される新クラス先頭 entry（consumed entry）が
   発火時に極値を改善できるかを盤面占有 D に依存しない
   形で分類。fire-capable 77,496 = chain_ok 73,880 +
   thales 368 + bdom_fail 3,248（+ fire-trivial last_entry
   848）。nofire 9,368。
   - **CHAIN（73,880 境界）**: A=(r4-d2)/4 の厳密性から、
     consumed entry j は A4_ip·|B_j| <= A4_j·sufB_ip を満た
     すとき bound-dominated（A_j/|B_j| >= A_ip/sufB_ip >=
     発火時の極値）で D 非依存に improving 不可能。
   - **THALES-SKIP（368 境界・すべて a4j=0・r4_j=d2 の
     Thales 境界円）**: fin 発火は極値の存在を含意し、
     境界より前の全 entry は r4 <= d2 ゆえ極値は非正
     （neg 側は非負）。consumed entry の f = A_j/B_j = 0
     ゆえ improving 不可能。a4j < 0 の Thales 境界は
     0 件（全数検証）。
   - **UNREACHABLE（bdom_fail 3,248 + last_entry 848）**:
     これらの境界の consumed entry は有効配置（q1, q1+d
     ともに盤内）で一度も盤内にならない（reachable=0・
     区間論理 entry_reachable と q1 全列挙 brute-force の
     2 独立実装で一致）。ゆえにどの D でも occupied に
     なり得ず improving 不可能。
   - 以上で全 skip-capable 境界が 3 場合で被覆され、
     **出版 SS/HYB walk の consume-then-check 構造は
     11×11 盤の全占有 D について sound**。K2401 の
     「improving 0/23,929」は運ではなく定理。
2. **O1 census audit（65,230 skip の構造分解・全出版 pin
   再現）**: walks 57,364 / skips 65,230（fin 53,927・cert
   11,303）/ onboard 50,739 / occupied 23,929 /
   improving_at_skip 0 / improving_final 0 / pairs_with_
   skips 55,224 / NONE 28,682 / pairs 568,836（K2401
   part N と完全一致）。分解: chain_ok 42,445（occupied
   13,435・全 margin imp_cross <= -2 で strict domination・
   tie 0 件）/ thales_enter 21,069（全 a4j=0・全極値非正・
   occupied 10,494）/ last_entry 1,692 + bdom_fail 24
   （全て盤外・UNREACHABLE 定理と整合）。occupied 23,929
   = 13,435 + 10,494 が全て構造的に dominated。by_phase:
   fin は全て phase 1、cert は全て phase 2、phase 3 は 0。

## 検証層

- 全出版 pin 再現（独立実装・~10 s）: K2401 part N の
  walk/skip/onboard/occupied/improving/pairs/NONE 全数値。
- O0 の chain 不等式は 440 変位全境界で機械検証
  （77,128 境界中 73,880 ok・3,248 fail は全て UNREACHABLE）。
- O0 の reachability は区間論理と q1 全列挙の 2 独立実装
  で一致（bdom 3,248・last 848・thales_neg 0 すべて）。
- O1 は margin 符号を imp_cross に統一（>0 = improving・
  pos/neg 両側）し "O1 margin/imp consistency" が機械検証。
- SKIPWHY_OK checks=184,285 failures=0・3 回実行
  byte-identical（run log sha256 fe0b3ee7…・JSON sha256
  1796c6d1…・stderr 空）・~10 s/run・stdlib のみ・
  float 不使用・乱数は開示済み固定 seed LCG のみ。

## grade と開示

- 命題は全て computed 完全測定（229 合成局面・開示済み
  固定 seed LCG）。O0 は 440 変位の有限全数検証で
  D 非依存（占有 D 全体にわたる定理）。
- **11×11 空盤は UNKNOWN（不変）**。本 kit は証明会計の
  soundness 修復であり、verdicts は不消費。
- check.py/build.py 未実行（repo checkout なし・慣例開示）。
  mount（bank/ledger/df-pn 環境）は scheduled task のため
  到達不可。

## ファイル

- scripts/skipwhy.py: kit 本体（O0 + O1 + main・決定論的・
  stdlib のみ・float 不使用）。
- output/skipwhy-log.json: 全出力（O0 境界 census・例・
  last_entry_sites 848・O1 分解・例）。
- output/run{1,2,3}.log / .err: 3 回実行の run log（byte-
  identical）・stderr は空。
- MANIFEST-sha256: sha256 manifest。
