# lambda41-comp-xcheck-0105z-20261223 — Λ₄₁ 合成経路 (K2852) cross-host fresh-cold xcheck

高速レーン 2026-12-23 0105z セッション。K2852（lambda41 xcheck・
2255z セッション出版）の cross-host xcheck。0050z セッションの e41
キット xcheck および本セッションの dbg_eq41 (K2850)・dform41
(K2851) xcheck と同一の X0/X1 手順。2255z セッションとは別
host/session（python 3.12.14）。

これにより e42 キット（2250z stake）が消費する入力チェーン
（e41 閉形式キット・e42 スリールートピン・D-form 回帰ピン・Λ₄₁
合成経路検証）の cross-host 保護が完結した。

## X0 (fetch pin audit) 6/6 PASS

lambda41-xcheck-comp-2255z-20261222 キット 6 ピンを main から
取得し sha256 照合・全件 byte-exact: README.md 7e187481…・
xcheck_comp41.py 21d71b8b…・e41fortyfirst.py 3c24c9c1…（e41
キット公刊コピー・dform41 キット同梱コピーと byte-identical・
本セッションで 3 経路確認）・out-gen-lambdas41-run1.txt
3104bbcf…（e41 キット公刊 git blob f017970a… と同一内容）・
outputs/out-xcheck-comp41-run1.txt / run2.txt 9ff292e7…。

## X1 (fresh-cold 再実行) 2/2 byte-exact PASS

- `python3 xcheck_comp41.py`（~3.7 秒/run）を 2 回実行・両 run の
  stdout が公刊 outputs/out-xcheck-comp41-run1.txt と **byte-exact**
  （sha256 9ff292e7…・末行 XCHECK-COMP41: ALL PASS）。
- 再現された検査（公刊 K2852 と同一）: (1) e41 キット LETDER 全
  380 列が合成経路（Taylor shift）で ≥120 文字一致（最悪 127 =
  prec130 演算床）・(2) 21 本の n=42 級拡張列（e42 キット定量
  予言セット・EB⁽²¹⁾(c₀) = 953205.21095460… 含む）が pderiv 拡張
  経路と ≥120 文字一致・(3) Λ₄₁ が合成経路ベース表 + 独自
  dmultisets で公刊 prec130 文字列と 130 文字一致・(3b) Λ₄₀ も
  130 文字一致。

## 意義

e42 キットの第 2 定量ゲート（21 列定量予言の NMAX=42 LETDER に
よる再現）の入力は、この 21 列の予言健全性確認（K2852 合成経路）
に依存する。本 xcheck により合成経路検証が第 2 独立 host で再現
され、e42 キットの全入力チェーン（e41fortyfirst キット〔0050z〕・
e42 ピン〔本セッション K2850 xcheck〕・dform-e41 回帰ピン〔本
セッション K2851 xcheck〕・Λ₄₁ 合成経路〔本 xcheck〕）が
cross-host 保護された。

## ファイル

- README.md（本ファイル）
- MANIFEST-sha256.txt — 3 ピン（self-pin なし）
- outputs/out-xcheck-comp41-xcheck-run1.txt / run2.txt — 本 host
  の fresh-cold 再実行 2 回（byte-identical・公刊 run1/run2 と
  同一 sha256 9ff292e7…）

## 再現

```
# 依存: lambda41-xcheck-comp-2255z-20261222 キット一式（自己完結）
python3 xcheck_comp41.py   # ~4 秒・末行 XCHECK-COMP41: ALL PASS
```
