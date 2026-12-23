# dform41-xcheck-0105z-20261223 — dform41 (K2851) cross-host fresh-cold xcheck

高速レーン 2026-12-23 0105z セッション。K2851（dform41・2245z
セッション出版）の cross-host xcheck。0050z セッションの e41 キット
xcheck と同じ X0/X1 手順にジェネレータルート（X2）を追加。
2245z セッションとは別 host/session（python 3.12.14）。

## X0 (fetch pin audit) 8/8 fetch-possible pins byte-exact + 1 regeneration-equivalent

- キット 8 ピン（dform41-2245z-20261222 MANIFEST）を main から
  取得し sha256 照合・全件 byte-exact: README.md 3d9cb3c1…・
  dbg_dform41.py e6994716…・gen_dbg_dform41.py 783108d8…・
  dform-e40-final.txt 399c495a…・e41fortyfirst.py 3c24c9c1…・
  outputs/out-dbg-dform41-run1.txt / run2.txt b567f952…。
- dform-e41-final.txt（1,126,314 B）は API fetch 上限を超えるため
  本文取得不可。**再生 sha256 等価証明**で代替: X1 再実行が再生した
  ファイルの sha256 342e2e1a… が公刊 MANIFEST pin と完全一致
  （sha256 指紋一致 = 内容 byte-exact の等価証明）。

## X1 (fresh-cold 再実行) 2/2 byte-exact PASS

- `python3 dbg_dform41.py`（~3.4 秒/run）を 2 回実行:
  - stdout が公刊 outputs/out-dbg-dform41-run1.txt と **byte-exact**
    （sha256 b567f952…・末行 DBG-DFORM41: PASS・section (0) n=40
    回帰 BYTE-EXACT（キット同梱 dform-e40-final.txt 対して）・
    アサート 129・特徴 71・カウント壁 18 全て初回 PASS）。
  - 再生 dform-e41-final.txt（421 行・1,126,314 B）sha256 =
    **342e2e1a… == 公刊 pin**（568,180 トークンラウンドトリップの
    出版物が第 2 host で byte-exact 再生）。

## X2 (ジェネレータルート再実行) PASS

- `python3 gen_dbg_dform41.py`（入力 dbg_dform40.py は dform40
  キット（K2847・dform40-2050z-20261222）公刊、fetch + サイズ
  照合 38,440 B）: 3 クロスチェック（独立 multisets == モジュール
  multisets 420 列・独立 item 構築 == gen_dform(41)・
  gen_dform_unicode(40) == 公刊 dform-e40-final.txt）PASS から
  **dbg_dform41.py を byte-exact 再生（sha256 e6994716… == 公刊
  pin）**・dform-e41-final.txt も byte-exact 再生（342e2e1a…）。
  壁本体がジェネレータから第 2 host でも機械導出されることを確認。
- 開示: ジェネレータ出力の WROTE 行はこの host のローカルパスを
  含む（out-gen-dform41-xcheck-run1.txt のパス文字列が唯一の
  host 依存内容・ピン照合対象は再生物の sha256）。

## 意義

dform-e41-final.txt は e42 キット後の dbg_dform42 の回帰ピンとして
消費される。本 xcheck によりピンが第 2 独立 host で再生され、
D-form 系の次オーダー（dbg_dform42）の回帰基盤が cross-host 保護
された。EB⁽²⁰⁾ first-alive 描画・カウント壁 18（P⁽⁷⁾ 1175・
N⁽⁶⁾ 1057 含む）も全てこの host で再現。

## ファイル

- README.md（本ファイル）
- MANIFEST-sha256.txt — 4 ピン（self-pin なし）
- outputs/out-dbg-dform41-xcheck-run1.txt / run2.txt — 本 host の
  fresh-cold 再実行 2 回（byte-identical・公刊 run1/run2 と同一
  sha256 b567f952…）
- outputs/out-gen-dform41-xcheck-run1.txt — X2 ジェネレータ出力

## 再現

```
# 依存: dform41-2245z-20261222 キット一式（自己完結）
python3 dbg_dform41.py        # ~3.4 秒・末行 DBG-DFORM41: PASS
python3 gen_dbg_dform41.py    # X2 には dbg_dform40.py（dform40 キット）も必要
```
