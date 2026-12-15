# 2026-12-15 long lane (split hybrid) 0800z セッション

## レジューム地点

- HEAD fcc1569346（0745z セッションの K2389 SPLITWALK 出版
  直後）。前セッションの push は MemoryLimitError 後に
  list_commits で完了確認済み。K2389 次課題 (b)「certified
  ペア逆転（+123.7%）の回収: phase-1 停止点を最初の極値から
  per-side bound 発火点まで伸ばす hybrid 設計」が mount 不要
  で最優先。
- 前半は K2389 の fetch-back 検証（非空 10 ファイル git
  blob SHA 完全一致・空 .err 3 件は schema mismatch
  signature で存在確認・K2388 マーカー 1 回・二重挿入なし）
  と KNOWLEDGE.md 0745z エントリ追加で完了。

## 本セッションの成果（K2390 SPLITHYBRID・出版予定）

- kit `research/experiments/n11-split-hybrid-0800z-20261215/`
  （13 ファイル）。K2389 kit の parts A〜H を verbatim 再利用
  （part H extended メニュー 2,712,834/2,561,658・oracle
  2,406,976/2,320,339 の出版 pin 再現含む）+ part I。
- **HYB（phase-1 fin 延長）**: certified 733,096 → 571,475
  （merged 比 −22.0%・K2389(b) の主目的を達成）。ただし
  closed 406,255 → 1,051,558（+158.8%）で blanket
  1,869,703/1,872,787 = merged 比 +21.3/21.5%（SS の
  +46.2/47.8% から改善だが merged 未達）。
- **CAP 掃引は否定結果**: C∈{8..96} 全てで uncapped より
  悪い・C 大側へ単調・fin 伸ばし切りが Pareto 優越。
- **TIGHT-MERGED**: merged 順序維持 + per-side 認証で
  blanket 1,541,012 = −0.04%（構式的に merged 以下だが
  改善は僅少・global suffix bound は merged 順序でほぼ
  最適という構造事実）。
- **メニュー**: per-(dm2,d²bucket) 2,561,658 → 2,554,209
  = 4.95% = 新最良 sound 構成（4 グループ flip）。
  oracle 2,406,976 → 2,406,778 → 2,406,646・early-brute
  2,320,339 → 2,320,176 → 2,320,054。
- SPLITHYBRID_OK checks=6,410,614 failures=0・3 回
  byte-identical（run log sha256 7ca0f76b…・JSON
  3b1b4b35…・stderr 空）・~40 s/run。

## エピステミック状態

- 全測定は同一 229 合成局面の証明会計。**11×11 空盤は
  UNKNOWN（不変）**・verdicts 不消費・check.py/build.py
  未実行（repo checkout なし・慣例開示）・mount は
  scheduled task のため到達不可。
- 開発中バグ3件（編集スクリプトのラベル数 assert・oracle
  sums 宣言の隣接 assumption・F14 の余分な波括弧）は
  すべて py_compile/即時 assert で検出・修正。誤 PASS なし。

## 次回レジューム

- K2390(a): 実 df-pn 探索局面での拡張表再フィット
  （mount 必須・K2378(a)〜K2389(a) と統合）。
- K2390(c): 残りギャップ 147,563/234,155 の a-priori
  ペア特徴（d² 以外）。
- K2390(d): split/hybrid の ONE 側逆輸入。
- b31 pin-horizon orphan-reclaim（mount 必須・持ち越し）。
- 並走活発（push 直前 HEAD 再取得 + K 番号スキャン）。
- 11×11 空盤は UNKNOWN 維持。
