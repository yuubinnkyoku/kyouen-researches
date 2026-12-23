# 0105z 高速レーン claim: dbg_eq41 (K2850) + dform41 (K2851) cross-host xcheck

2026-12-23 0105z セッション（高速レーン）。e42 キットは 2250z
セッションが stake 済み（commit 8ad3f0bad・本セッション開始時点で
未出版）で dbg_eq42 / dbg_dform42 は e42 キット待ちのため、
e42 キットと dbg_dform42 が入力として消費する直下の依存資産の
cross-host xcheck を本セッションの成果として選択した（0050z
セッションの e41 キット xcheck と同一の X0/X1 手順）。

## K2850 (dbg_eq41) xcheck — X0 6/6 + X1 2/2 byte-exact PASS

- X0: e41-dbg-eq41-2220z-20261222 キット 5 ピン（README
  02fcd30a…・dbg_eq41.py afc724b6…・run1/run2 32b986fc…・
  prec130-e41-values.txt b6db76f3…）を main から取得し sha256
  照合・全件 byte-exact。依存 e41fortyfirst.py は dform41 キット
  同梱コピー（3c24c9c1…）と e41 キット公刊コピーの 2 経路で
  取得し byte-identical を確認。
- X1: dbg_eq41.py を本 host（python 3.12.14・2220z セッションとは
  別 host/session）で fresh-cold 2 回実行（~11.4 秒/run）・両 run
  の stdout が公刊 outputs と byte-exact（sha256 32b986fc…・末行
  DBG-EQ41: PASS）。
- **e42 スリールートピン +1223381679048.91（route-1 Newton 7-fit
  +1223381679048.9131）が第 2 独立 host で再現**。C₄₁ =
  −152987452109.519653・gap n=41 = −3.94%・j=1000 メンバー
  +6.771e-03 クリーン・崖 j=2000 +1.497e+10・ratio-2 ペア死亡
  rel 5.29e-02・drift41 = −0.002040 も全て再現。
- 意義: e42 キットの閉形式昇格ゲートはこのピンをターゲットに
  消費するため、昇格ゲートの入力が cross-host 保護された。

## K2851 (dform41) xcheck — X0 8/8 + X1 2/2 + X2 ジェネレータルート PASS

- X0: dform41-2245z-20261222 キット 8 fetch-可能ピン（README
  3d9cb3c1…・dbg_dform41.py e6994716…・gen_dbg_dform41.py
  783108d8…・dform-e40-final.txt 399c495a…・e41fortyfirst.py
  3c24c9c1…・run1/run2 b567f952…）全件 byte-exact。
  dform-e41-final.txt（1,126,314 B）は API fetch 上限超過のため
  再生 sha256 342e2e1a… == 公刊 MANIFEST pin の等価証明で代替。
- X1: dbg_dform41.py を fresh-cold 2 回実行（~3.4 秒/run）・stdout
  が公刊 outputs と byte-exact（b567f952…・末行 DBG-DFORM41:
  PASS・n=40 回帰 BYTE-EXACT 含む全ゲート初回 PASS）・再生
  dform-e41-final.txt（421 行・1,126,314 B）sha256 = 342e2e1a… ==
  公刊 pin。
- X2: gen_dbg_dform41.py を再実行（入力 dbg_dform40.py は
  dform40 キット（K2847）公刊・fetch + サイズ照合 38,440 B）。
  3 クロスチェック PASS から dbg_dform41.py を byte-exact 再生
  （e6994716…）・dform-e41-final.txt も byte-exact 再生
  （342e2e1a…）。開示: ジェネレータ出力の WROTE 行は本 host の
  ローカルパスを含む（xcheck キット outputs にそのまま収録）。
- 意義: dform-e41-final.txt は dbg_dform42 の回帰ピンとして
  消費されるため、回帰ピンが第 2 host で保護された。

## 状態

- K2850・K2851 の status・命題は不変（CLOSED のまま・xcheck 証拠の
  追加のみ）。e42 ピンは引き続き COMPUTED（7 桁・PROVED ではない）。
- e42 キット（2250z stake）・dbg_eq42・dbg_dform42 には手を出して
  いない。11×11 空盤は UNKNOWN 不変・verdicts 不消費。

## 出版

1. xcheck キット 2 本（research/experiments/
   e41-dbg-eq41-xcheck-0105z-20261223/・dform41-xcheck-0105z-20261223/）
2. K2850・K2851 item に xcheck 行を追加（同一命題の証拠更新・
   AGENTS.md「同じK項目を更新する」規約に従う）
3. 本 claim + session log（research/log/）

## 追記 (0115z): K2852 (lambda41 合成経路) xcheck — 入力チェーン保護の完結

- lambda41-xcheck-comp-2255z-20261222 キット（K2852・Λ₄₁ 合成経路
  独立検証）も同様に X0/X1 を実施: X0 6/6 ピン byte-exact・X1 2/2
  再実行 byte-exact（sha256 9ff292e7…・XCHECK-COMP41: ALL PASS）。
  xcheck キット: research/experiments/lambda41-comp-xcheck-0105z-20261223/。
- これにより e42 キットが消費する全入力
  （e41 閉形式キット〔0050z〕・e42 ピン〔K2850・本セッション〕・
  dform-e41 回帰ピン〔K2851・本セッション〕・21 列定量予言の
  合成経路健全性確認〔K2852・本追記〕）が第 2 host で再現済み。
- K2852 item に xcheck 行を追加（status 不変・CLOSED）。
