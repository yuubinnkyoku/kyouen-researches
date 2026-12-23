status: CLOSED (2026-12-22, fast lane 2255z セッション・lambda41 xcheck)
kit: research/experiments/lambda41-xcheck-comp-2255z-20261222/
（xcheck_comp41.py = K2849 公刊 xcheck_comp40.py（lambda40-xcheck
kit）の order-41 適応。独立アルゴリズム = Taylor shift 合成経路
（LET[p](B0+u) の係数 d_k を (b+u)-環上 Horner 係数演算で直接構成・
pderiv/peval 不使用・LETDER[p][k] = d_k·k!·(−1)^k/ALPHA^k）。共有
入力は LET[p]・B0・ALPHA・E[2..41]（e41 キット自身の prec130 定数）
のみで下流はすべて独立コード。検証ターゲットは同梱
out-gen-lambdas41-run1.txt（e41 キット公刊・git blob f017970a… と
照合済み）から正規表現で機械抽出（手転写ゼロ）。run1/run2
byte-identical（sha256 9ff292e7…・~5 秒/run・末行 XCHECK-COMP41:
ALL PASS・全検査初回 PASS）。MANIFEST-sha256 6 ピン・fetch-back
全ファイル git blob SHA 照合済み）。
xcheck: research/experiments/lambda41-comp-xcheck-0105z-20261223/
（2026-12-23 0105z セッション・2255z とは別 host による fresh-cold
再実行。X0: キット 6 ピン（README 7e187481…・xcheck_comp41.py
21d71b8b…・e41fortyfirst.py 3c24c9c1…・
out-gen-lambdas41-run1.txt 3104bbcf…・run1/run2 9ff292e7…）sha256
照合 byte-exact。X1: xcheck_comp41.py 再実行 2 回（~3.7 秒/run）
が公刊 outputs と byte-exact（sha256 9ff292e7…）・
XCHECK-COMP41: ALL PASS。**合成経路による Λ₄₁・Λ₄₀・380 列・21
本の e42 キット定量予言列の一致が第 2 独立 host で再現**され、
e42 キット第 2 定量ゲートの入力が cross-host 保護された）。
prior: K2849（xcheck_comp40・Λ₄₀ の合成経路独立検証）の order-41
版。e41 キット（2110z・gen_lambdas41.py）の Λ₄₁ と 21 本の n=42 級
拡張列の二重検証。K2851（dform41）の次セッション課題。
claim: research/claims/2026-12-22-2255z-lambda41-xcheck-claim.md
（出版時に最新 main で K2852 空番を再確認・lambda41-xcheck 照合
0 件）。

## 結果

**Λ₄₁ 合成経路独立検証: 全検査 PASS** [PROVED級・アルゴリズム独立
（反復微分 vs 多項式合成）+ 機械抽出ターゲット]。

- **(1) e41 キット LETDER 全 380 列**が合成経路で ≥120 文字一致
  （最悪 127 = prec130 演算床・(p, r) = (19, 7)）。55 桁出版主張を
  はるかに超えて全表が独立経路と一致。
- **(2) 21 本の n=42 級拡張列**（e42 キット定量予言セット）:
  EV′(c₀) = −7196303.7470…（Λ₄₁ の r=0 項）〜
  **EB⁽²¹⁾(c₀) = 953205.2109546098987802046944436112766934945170180**
  （EB の真 top・n=42=2p 初生存 = K2802 一般則第 11 検証点・分母
  21!）・EU″(c₀)（2 文字字母導関数 21 例目のクラス）まで全 21 列が
  pderiv 拡張経路と ≥120 文字一致（127〜132）かつ同梱 run1 の印刷値
  50 文字全员が合成経路値の完全接頭。
- **(3) Λ₄₁ = 167005066919.5648160295694352380435453193626639893791
  4858351138671333525699305649008462275865712316026505474973163115023
  32220979179**（e41 キット公刊 prec130 全桁）が合成経路ベース表 +
  独自 dmultisets 総和で再計算され **130 文字一致**。
  |L41/L40| = 2.2104（減少比系列 2.2128→2.2120→2.2113→2.2108→
  2.2104・K2795 lobe 分解材料）・符号 +（s=14 からの交互継続）。
- **(3b) Λ₄₀**（K2848 軽量ルート出版値 = e41 キット数値閉環値）も
  合成経路から **130 文字一致** — K2848 deferral が第 2 の独立経路
  （ネイティブ梯子に続き合成経路）で閉環。

## 意義

e41 キットの Λ₄₁ と e42 キット定量予言セットが K2848→K2849 の Λ₄₀
と同じ二重検証（キット自身のルート + 合成経路）に到達した。e42
キットの最初のゲート（21 列の再現）の予言健全性が前倒し確認され、
EB⁽²¹⁾（第 11 検証点・21!）の検証基準が確定した。K2848 deferral
（Λ₄₀ の数値独立検証）も合成経路から第 2 の独立閉環。

## 次課題

1. **e42 キット**（NMAX=42・重い・別セッション級）: build_e41.py
   適応の build_e42.py 新規作成・EB⁽²¹⁾ first-alive @ n=42=2p の
   再現（第 11 検証点・21!・本予言セットが最初のゲート）・e42 閉形式
   昇格候補 +1223381679048.91（K2850 ピン）・生存表 p(42)・
   Λ₄₂機械生成。
2. dbg_eq42・dbg_dform42 は e42 キット後。
