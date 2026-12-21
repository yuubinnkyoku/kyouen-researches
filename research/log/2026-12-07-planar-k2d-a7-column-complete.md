# 2026-12-07 planar K_2D a=7 列完結: (7,12)=18・(7,11)=17（k=19 2P/S 16ラン・k=18 3P/PS/E 48ラン完全列挙）

高速レーン（07:41Z セッションが計画・実行開始、08:19Z セッションが完走・出版）。
前セッション（K1793・第3波）が (7,12) k=19 を 12/16 ラン、(7,11) k=18 を
10/48 ランまで実行し checkpoint を残した状態を引き継ぎ、
2つのセッションにまたがって完走した。

## 結果

- **K_2D(7,12) = 18**: k=19 (=3a−2) 完全列挙 16ラン
  （2P 12: c1<c2, c1+c2≤6 / S 4: c=0..3）すべて found:false。
  合計 24,251,290,672 nodes。下界は k=18 witness
  `[0,1,4,11,13,15,25,34,37,42,44,54,57,66,68,75,80,83]`
  （前セッション発見・出版セッションで再検証: Fraction 3060 組 0違反）。
- **K_2D(7,11) = 17**: k=18 (=3a−3) 完全列挙 48ラン
  （3P 20: c1+c2+c3≤9 / PS 24: cp+cs≤6 / E 4: ce=0..3）
  すべて found:false。合計 22,336,707,364 nodes。下界は k=17 witness
  `[1,8,10,19,22,25,34,38,39,42,51,61,62,63,70,72,76]`
  （前セッション発見・出版セッションで verify_witness.py による独立検証を
  再実施・記録: Fraction 2380 組 0違反）。
- **a=7 列 m=11..16 完結**: 17,18,19,20,20,21。
  線形域 K=m+6 は m=11..14 の4連続。m=14→15 で 20 停滞、
  m=16 で 3a=21 到達（m_stab(7)=16）。

## 実行と検証

- 引き継ぎ: 2P(1,2) は ckpt 434,962,432 nodes から resume し
  1,172,486,502 nodes で完了（v2.2 pending-candidate 再処理 semantics）。
  残り (7,12) 3ラン + (7,11) 38ランを lane2_t712t711.sh で実行
  （budget 900s/incarnation・ckpt 15s・resume loop・TIMECAP 4h）。
- **環境リセット耐性の実証**: 出版セッション（08:19Z開始）中に
  sandbox 環境リセット3回（~08:18/08:26/08:31Z）で全 background worker が
  死亡したが、runner の ckpt/resume loop がその都度 15s 以内の損失で
  自動再開し、t711 残りラン（3P_0_1_4 以降）を完走した。
  ckpt 15s 設計の実地検証になった（lesson: foreground bash は 120s 以内に
  抑える・重い処理は必ず background + ckpt）。
- 並走協調: k22 (8,14) ランナー（S0・2P12 resume）は本セッションが
  再始動・監視（driver_note.txt に主張記録）。sa_8x9 レーンの
  k=17 witness は別セッション発見・本セッションで再検証の上 K1797 として
  別項目で出版。
- catalog 検証: quads_7x12.json（30,153 quads）と quads_7x11.json
  （23,659 quads）を gen_catalog --verify で D1/D2 双方向検査
  （DET=0 健全性・独立全数再計数の完全性）いずれも PASS
  （出版セッションで再実行・記録）。sha256 pin を catalog_sha256.txt に
  追加（7x11・19df64f2…。7x12・dcc2bcb9… は既存 pin）。
- witness 検証: 両 witness を verify_witness.py（catalog-free・
  Fraction・外心明示・列挙器とコード非共有）で出版セッションが再実行し
  0違反を確認（verify_*_rerun.json も同梱）。
- 決定論性: (7,12) の S_2 と 2P_1_3 を ckpt クリアから再実行し
  nodes/dead/found が完全一致
  （519,053,932/516,694,596/false・1,342,711,942/1,336,608,660/false。
  det_S_2.json・det_2P_1_3.json・det_status.txt）。

## エピステミック状態

2 厳密値は有限完全列挙（上界）と Fraction 検査 witness（下界）の一致。
依存: K1758/K1759 出版補題（列構造強制・C1/C2・全称証明・機械検証済み）・
catalog 完全性（D1/D2 PASS）。標準 11×11 空盤・19 roots・二石 root
{60,27}・第三手 {100,108}・全 closure class は全時点 UNKNOWN・
verdict 不消費。check.py/build.py 未実行（sandbox に repo 全体なし・
慣例開示）。
