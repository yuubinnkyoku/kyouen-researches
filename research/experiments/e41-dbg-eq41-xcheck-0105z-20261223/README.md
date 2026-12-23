# e41-dbg-eq41-xcheck-0105z-20261223 — dbg_eq41 (K2850) cross-host fresh-cold xcheck

高速レーン 2026-12-23 0105z セッション。K2850（dbg_eq41・2220z
セッション出版）の cross-host xcheck。0050z セッションの e41 キット
xcheck（e41fortyfirst-xcheck-0050z-20261223）と同じ X0/X1 手順。
2220z セッションとは別 host/session（python 3.12.14）。

## X0 (fetch pin audit) 6/6 PASS

- キット 5 ピン（e41-dbg-eq41-2220z-20261222 MANIFEST）を main から
  取得し sha256 照合・全件 byte-exact:
  README.md 02fcd30a…・dbg_eq41.py afc724b6…・
  outputs/out-dbg-eq41-run1.txt 32b986fc…・run2.txt 32b986fc…・
  outputs/prec130-e41-values.txt b6db76f3…。
- 依存 e41fortyfirst.py: dform41 キット同梱コピー（sha256
  3c24c9c1…・dform41 MANIFEST pin と一致）と e41 キット公刊コピー
  （research/experiments/e41fortyfirst-2110z-20261222/・git blob
  71999169…）を両方取得し **byte-identical を確認**（2 キットに
  渡って依存機械が単一 blob であることを交叉確認）。

## X1 (fresh-cold 再実行) 2/2 byte-exact PASS

- `python3 dbg_eq41.py`（~11.4 秒/run）を 2 回実行・両 run の stdout
  が公刊 outputs/out-dbg-eq41-run1.txt と **byte-exact**
  （sha256 32b986fc…・末行 DBG-EQ41: PASS・run 内 63 行 prec130
  回帰・route (b)・raw 証人 4 本・K2791 n=41 第十四の道などの
  全ゲートがこの host でも初回 PASS）。
- 再現された主要値（公刊 K2850 と同一）: e42 スリールートピン
  route-1 Newton 7-fit **+1223381679048.9131**・route-2 恒等式
  7-fit +1223381679048.7029・route-3 H′-route Cfit5-200
  +1223381679048.7393・C₄₁ = −152987452109.519653・
  K2789 gap n=41 = −3.94%・j=1000 メンバー +6.771e-03 完全
  クリーン・崖 j=2000 +1.497e+10・ratio-2 ペア (1e3,2e3) 死亡
  rel 5.29e-02・drift41 = −0.002040・ratio e41/e40 = −2.165477。

## 意義

e42 キット（2250z stake・NMAX=42）の閉形式昇格ゲートは K2850 の
スリールートピン +1223381679048.91 をターゲットに消費する。本
xcheck によりピンが第 2 独立 host で再現され、昇格ゲートの入力が
cross-host 保護された（e42 キットが garbage-in で昇格判定を
汚染されるリスクの排除）。

## ファイル

- README.md（本ファイル）
- MANIFEST-sha256.txt — 3 ピン（self-pin なし）
- outputs/out-dbg-eq41-xcheck-run1.txt / run2.txt — 本 host の
  fresh-cold 再実行 2 回（byte-identical・公刊 run1/run2 とも
  同一 sha256 32b986fc…）

## 再現

```
# 依存: e41-dbg-eq41-2220z-20261222 キット一式 + e41fortyfirst.py
python3 dbg_eq41.py   # ~11 秒・末行 DBG-EQ41: PASS
```
