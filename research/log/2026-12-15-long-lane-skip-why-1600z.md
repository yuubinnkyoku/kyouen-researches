# 2026-12-15 long-lane: SKIP-WHY + TSM-INTERLEAVE (1600z)

## 経緯

前回長期レーン（K2401 TSM-WALK, 1500z）の次課題(b)「occupied
skip 23,929 件が一度も improving にならない構造的理由の解明
（定理なら出版 SS/HYB の証明ギャップは閉じる）」に対し、
出版 K2401 kit（tsm_walk.py・sha256 4d7218ae…）の census 生成
部を verbatim 再利用した新規 kit（skipwhy.py・O0 boundary-chain
census + O1 census audit）で決着した。同じセッションで
次課題(c)「TSM を interleave-k fin チェックへ適用」も決着
した（K2403・tsm_inter.py）。

## 本回の成果（K2402）

1. **SKIP-SOUNDNESS 定理（D 非依存・440 変位の有限全数検証）**:
   出版 SS/HYB walk の consume-then-check 構造の全 skip-capable
   境界 87,712（440 変位 × 880 sign list）を 3 場合で被覆:
   - **CHAIN 73,880/77,496 fire-capable 境界**: A=(r4-d2)/4 の
     厳密性から consumed entry j は A4_ip·|B_j| <= A4_j·sufB_ip
     なら A_j/|B_j| >= A_ip/sufB_ip >= 発火時極値で improving
     不可能。
   - **THALES-SKIP 368 境界**: 全て a4j=0（r4_j=d2 の Thales
     境界円・a4j<0 は 0 件）。fin 発火は極値存在を含意し
     境界前の全 entry は r4<=d2 ゆえ極値は非正（neg 側非負）・
     consumed entry の f=0 で improving 不可能。
   - **UNREACHABLE（bdom_fail 3,248 + last_entry 848）**:
     consumed entry は有効配置（q1, q1+d ともに盤内）で一度も
     盤内にならない（reachable=0・区間論理と q1 全列挙の
     2 独立実装で一致）。どの D でも occupied になり得ない。
   ゆえに出版 SS/HYB walk は 11×11 盤の全占有 D について
   sound で、K2401 の「improving 0/23,929」は運ではなく定理。
   K2401 命題 1 の潜在証明ギャップは閉鎖。
2. **O1 census 分解（全出版 pin 再現・独立実装）**: walks
   57,364 / skips 65,230（fin 53,927・cert 11,303）/ onboard
   50,739 / occupied 23,929 / improving_at_skip 0 /
   improving_final 0 / pairs_with_skips 55,224 / NONE 28,682 /
   pairs 568,836（K2401 part N と完全一致）。skip 分解:
   chain_ok 42,445（occupied 13,435・全 margin imp_cross<=-2・
   tie 0）/ thales_enter 21,069（全 a4j=0・全極値非正・
   occupied 10,494）/ last_entry 1,692 + bdom_fail 24（全て
   盤外・UNREACHABLE と整合）。occupied 23,929 = 13,435 +
   10,494 が全て構造的に dominated。by_phase: fin は全て
   phase 1、cert は全て phase 2、phase 3 は 0。

## 検証

- kit: SKIPWHY_OK checks=184,285・failures=0・3 回 byte-identical
  （run log sha256 fe0b3ee7…・JSON sha256 1796c6d1…・stderr 空・
  ~10s/run・決定論的 LCG・stdlib のみ・float 不使用）。
- O0: chain 不等式は 77,128 境界中 73,880 ok・3,248 fail は
  全て UNREACHABLE。reachability は区間論理 entry_reachable と
  q1 全列挙 brute-force の 2 独立実装で一致（bdom 3,248・
  last 848・thales_neg 0）。小変位 bdom 例（d=(-3,-1) u=(10,-9)
  等）の手動 spot-check も reachable=0 を確認。
- O1: margin 符号を imp_cross に統一（>0=improving・pos/neg
  両側）し "O1 margin/imp consistency" を機械検証。
- 11×11 空盤は UNKNOWN 維持・verdicts 不消費・check.py/build.py
  は repo checkout なし（慣例開示）・mount（bank/ledger/df-pn
  環境）は scheduled task のため到達不可。

## 本回の成果その2（K2403・TSM-INTERLEAVE）

1. **TSMI pos/1 = 917,356（新最良単一 sound 順序）**: 出版
   interleave-k walk（peek 構造・sound）の fin/try_cert 境界
   チェックに TSM exact per-side suffix bound を適用
   （interleave は各 list の内部順序を保存するため未消費
   entry は常に連続 suffix で、TSM bound が peek index で
   そのまま適用できる）。merged 1,541,607 比 −40.5%・
   出版最良単一順序 1,328,980 比 −31.0%・TSM-HYB 最良
   1,081,818 比 −15.2%。k 曲線は単調増加で k=32 は TSM-HYB
   へ収束。分解（pos/1）: closed 459,977 + certified
   229,271 + exhausted 228,108——closed で merged を 13.2%
   上回るのみで hybrid の phase-1 depth 問題を回避し、
   certified は TSM-HYB をも下回る。
2. **exhausted ゼロ維持**: merged の 739 exhausted ペアは
   全 12 TSMI 変種で certified 終端（739/739）。
3. **TSMI <= inter（0 loss・全 12 変種 × 28,682 ペア）**:
   同一 interleave 構造内での構成的優越（per-side suffix
   議論の実証）。
4. **TSMI vs TSM-HYB は per-pair 非支配**（best12 vs
   hyb-best 13,811/12,596/2,275）だが総計は全変種で
   TSM-HYB を下回る。
5. **TSMI-12 hindsight 847,223・sound15 floor 812,573**
   （出版 sound18 floor 812,448 に 3 変種少ない sound 族
   で到達）。argmin15: merged 15,374・tsmhyb_neg 5,766・
   tsmhyb_pos 3,914・tsmi 系 4,464（first-winner 規約）。

## 検証（K2403）

- kit: TSMI_OK checks=2,208,537・failures=0・3 回
  byte-identical（run log sha256 3b33c98e…・JSON sha256
  3f6afcb2…・stderr 空・~26s/run・決定論的 LCG・stdlib
  のみ・float 不使用）。
- 全出版 pin 再現（pairs/unresolved/NONE・merged・TSM-HYB
  の total と tt cost 分解・interleave neg/1・pos/1）。
- per-pair 機械検証（28,682 ペア × 27 walk）: closed 一致・
  verify_cert・極値一致・term 型有効・exhausted ゼロ・
  TSMI <= inter 0 loss。
- 11×11 空盤は UNKNOWN 維持・verdicts 不消費・check.py/
  build.py は repo checkout なし（慣例開示）・mount 不可。

## 引き継ぎ

- 次課題は K2401/K2403 item 参照（(b)(c) は決着）: (a) 実
  df-pn 探索局面への TSM/TSMI 移植（mount 必須）(d) phase-2
  の fin 待ち設計（exhausted 739 ペアは TSMI でも 228,108
  で TSM-HYB 228,328 と同水準・cert bound による早期認証が
  残る削減余地）+ K2403(c) TSMI の per-group メニューへの
  組み込み（census 内で測定可能）。
- 並走が活発（本日 K2370〜K2401・15:45Z に別レーン K2401
  INVARIANT が merge 済み）。push 前の最新 main 再取得と
  K 番号スキャンは必須。K2402・K2403 は本セッションで
  使用済み・次は K2404 以降。
