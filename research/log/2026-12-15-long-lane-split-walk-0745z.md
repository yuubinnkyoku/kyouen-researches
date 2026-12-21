# 2026-12-15 long lane (split walk) 0745z セッション

## レジューム地点

- HEAD 77756d54c8（本日 0720z セッションの K2388 STAGEFRONT 出版
  直後）。K2388 次課題 (c)「NONE 側符号分割 sublist walk の設計と
  測定」が mount 不要で最優先。
- mount（bank/ledger/df-pn 環境）は scheduled task のため到達不可
  → repo 上で完結する証明基盤・会計作業のみ。

## 判断と実施内容

1. K2388 kit（stage_front.py）をモジュールとして再利用し、
   プロトタイプ（h_proto.py・非出版）で SS-NF/SS-PF の方式を
   確認: 閉鎖フラグ一致・非閉鎖ペアの最終 hi/lo 等価・term 型の
   不一致は仕様（exhausted→certified 格上げ）と判明。
2. kit 化: split_walk.py = stage_front.py verbatim + part H
   （SPLIT_MEMO・split_lists・split_walk_trace・part_h）。
   main() に part H を追加し出力は splitwalk-log.json。

## 結果（K2389 として出版）

- SPLITWALK_OK checks=4,891,187 failures=0・3 回実行
  byte-identical（run log sha256 ac465cf5…・JSON aa938465…・
  stderr 空）・~55 s/run。
- **SOUNDNESS**: 全 NONE 28,682 ペア×2 変種で解決が merged walk
  と完全一致（閉鎖フラグ・最終 hi/lo・閉鎖証明書の独立 O(1)
  blocker 検証・終端型 closed/certified のみ）。merged-exhausted
  739 ペアは全て split 側で早期証明（exhausted 消滅）。
- **BLANKET 置換は否定（正直な否定結果）**: SS-NF 2,253,473・
  SS-PF 2,281,690 vs merged 1,541,607（46-48% 悪化）。per merged
  term type（NF）: closed −11.3%・exhausted −36.8% だが
  certified +123.7% が支配的（phase-1 prefix が他側の bound を
  弱めるため certified ペアでは両側走査し切るまで証明が遅れる）。
  「probe 半減」仮説は総計では偽。
- **MENU ENTRY として改善**: split walk + budget-B cap
  （Bnf/Bpf）を a-priori メニューに追加（hindsight min は config
  から除外し oracle 専用）すると per-dm2 2,761,819 → 2,712,834・
  **per-(dm2, d²bucket) 2,618,054 → 2,561,658 = 4.96%**
  （−56,396・新最良 sound 構成）。150 ルート選択中 35 が split 系。
- **ORACLE 更新**: per-pair oracle（btest 常時）2,458,193 →
  2,406,976・early-brute 2,369,779 → 2,320,339。STAGED-NORACLE
  不変量（staged/budget 族限定）と矛盾せず、族が真に拡大。
- baseline pin: part H の baseline 計算は part F の
  per-dm2/per-(dm2,bucket)/oracle と完全一致（2,761,819・
  2,618,054・2,458,193・2,369,779）。

## エピステミック状態

- **11×11 空盤は UNKNOWN（不変）**。全測定は 229 合成局面
  （開示済み固定 seed LCG）上の証明会計であり勝敗に関する主張は
  一切含まない。verdicts 不消費。check.py/build.py 未実行
  （repo checkout なし・慣例開示）。mount 到達不可。
- 全構成は sound（未解決ペアは証明書・walk 解決・brute のいずれか
  で解決される）。per-group 戦略表は census 拟合値。

## 次回レジューム

- K2389(b): certified ペアの逆転（+123.7%）の回収（phase-1 停止点
  を per-side bound 発火点まで伸ばす / 両側 r4 同調 + 閉鎖のみ
  符号分割の hybrid）。mount 不要。
- K2389(c): 残りギャップ（per-pair oracle 2,406,976 まで
  154,682・early-brute 2,320,339 まで 241,319）の a-priori 特徴。
- K2389(a): 実 df-pn 局面での拡張表再フィット（mount 必須・
  K2388(a)/K2387(a)/K2384(a)/K2381(a)/K2378(a) と統合）。
- b31 pin-horizon kit orphan-reclaim（mount 必須・持ち越し）。
- 並走活発（push 直前 HEAD 再取得 + K 番号は最近コミット message
  でスキャン）・KNOWLEDGE.md read-modify-write 注意。
- 11×11 空盤は UNKNOWN 維持。
