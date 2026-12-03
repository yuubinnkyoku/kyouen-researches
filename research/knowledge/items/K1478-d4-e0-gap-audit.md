---
id: K1478
title: "K1474 の d=4 国勢調査の e0-gap 完全性監査 (e=0 行の 7-hit cell は q=32/64/128 の全セクターで 0 個、K1474 出版値と完全一致 → 漏れなし) + K1475 (segre-d6) の q=128 家族アルゴリズム結果の独立 full-grid 交叉確認 ((32,6) 930・(128,6) 408,432 = A 359,156 + B 1,016 + C 48,260、k_hist {8:376047, 9:27940, 10:4445}、正規化 51,904 解全て conic、Frobenius 軌道 A 404x7 / B 146 / C 6,896) [EXHAUSTIVE q in {32,64,128} (d=4 audit)・q in {32,128} (d=6 full grid)]"
kind: verification
status: verified
topics: [geometry]
aliases:
- "[EXHAUSTIVE・監査] K1474 e0-gap 監査: K1474 は 8-hit cell で k>=8 を数えたが、k=#roots(g)+[a=0]+[e=0] (K1475 の計算式) により e=0 行の 7-hit cell も k=8 になり得る潜在的な抜けだった。d=4 国勢を e=0 行を分離した閾値で再実行し、hist_e0[7] と b0_hist_e0[7] が q=32 (b=1,0)・q=64 (b=1,2,4,0)・q=128 (b=1,0) の全セクターで 0 個であることを 2 実装 (異なる原始多項式・異なる grid layout) で確認。8-hit ヒストグラムは K1474 出版値 (q32 b0=620、q64 768/576/576・b0=11,160・b0_e0_8=72、q128 hist8=4,608・hist_e0_8=128・b0=188,976・b0_e0_8=2,032) と完全一致。e=0 行の 8-hit cell は k=9 quadric であり K1474 の k-histogram と整合、erratum 不要。K1474 残務 (a) を閉じた。"
- "[EXHAUSTIVE・交叉確認] K1475 (segre-d6) q=128 の独立 full-grid 国勢: K1475 は q=128 を family (軌道重み) アルゴリズムのみで数え full 列挙を残務としていた。本 kit は (e,f,c,g0) 全 cell の直接 grid (cell c*q+g0) で数え直し、A 正規化 2,828 (=127x2,828 総 359,156)、B 1,016、C 48,260、総 408,432、k_hist {8:376,047, 9:27,940, 10:4,445} を再現。全 51,904 正規化解を capture して個別分類し全て conic (K1476 arc 定理の系と整合)、Frobenius 4-tuple 軌道は A 404 (全 size 7)、B 146 (GF(2) 固定 1 + 145x7)、C 6,896 (固定 2 + 6,894x7) で軌道和が総数と一致。(32,6) は 930 = A 775 + B 0 + C 155 で K1469・K1475 と厳密一致。"
- "[装置] 双方向検証アーキテクチャ: probe (標準 grid FLAT[psi][inv][g0]) と verify (第 2 原始多項式・log/exp 乗算・転置 grid cell g0*q+c・(t,c)->g0 直接構成による 128 row/cell 突合・q=32 は完全直接列挙 (grid 不使用)・ガウス消去による polar 型判定) が全集計量で一致。両スクリプト 2 走 byte 同一 (sha256 は MANIFEST)。q=128 の e0/7-gap 主張と K1474 定数は verify 側でもハード assert。"
relations:
- type: verifies
  target: K1474
  note: K1474 の d=4 国勢 (q=32/64/128) の完全性を正面から監査。e=0 行 7-hit cell は 0 個で、出版値と完全一致することを確認。K1474/K1469 残務リストのタスク (a) を閉鎖。
- type: verifies
  target: K1475
  note: K1475 (segre-d6) の q=128 家族アルゴリズムによる総数 408,432・k_hist・全 conic を、family とは独立な full-grid 直接列挙 (異なる原始多項式・異なるレイアウト・全 51,904 正規化解の個別 capture と分類) で再現。K1475 の「q=128 は family のみ」という制限を列挙レベルの交叉確認で補完。
- type: related
  target: K1469
  note: (32,6) の k=8 conic 930 個という K1469 の較正値をセクター分解付き (A=775, B=0, C=155) で再現。
- type: related
  target: K1476
  note: k>=8 quadric が全て conic という観察は K1476 の M_6 arc 定理 (奇数 h) の系として構造的に説明される。本 kit の 51,904 解の個別分類はその有限インスタンス。
artifacts:
- path: research/experiments/ag2q-d4-e0-gap-audit-20261130/PROOF.md
  role: proof
  note: '証明鎖 (Lemmas 1-6: k 計算式、hyperoval→conic、セクター分解、sigma_lambda 自由軌道と (q-1) 重み、grid 中心限、tau-mirror)、主結果表、開発バグ開示 (K1475 二重採番の記録を含む)'
- path: research/experiments/ag2q-d4-e0-gap-audit-20261130/probe_d4audit.py
  role: verification
  note: 主 kit (S0 hyperoval line census、S1 q=32 全解検証、S2 q=128 full capture・全解分類、S3 d=4 audit)
- path: research/experiments/ag2q-d4-e0-gap-audit-20261130/verify_d4audit.py
  role: verification
  note: 独立検証器 (第 2 原始多項式、転置 grid、直接 row 突合、q=32 完全直接列挙、ガウス消去分類)。ALL_OK 35/35
- path: research/experiments/ag2q-d4-e0-gap-audit-20261130/MANIFEST.md
  role: evidence
  note: 出力 sha256・再現手順 (fresh_run.sh の分割ステージ実行)・headline 数値

## 命題 (検査対象)

1. K1474 の d=4 国勢は完全である: e=0 grid 行の 7-hit cell
   (k = 7 + [e=0] = 8 となる候補) は q=32/64/128 の検査済み全
   セクターで 0 個であり、K1474 の出版総数に k=8 の抜けはない。
---
2. K1475 (segre-d6) の q=128 国勢 (family アルゴリズム) の総数
   408,432・k-histogram・全 conic は、family とは独立な full-grid
   直接列挙でも再現される。

## 対象範囲

監査は有限完全計算: d=4 は q in {32, 64, 128} (K1474 の国勢場)、
d=6 は q in {32, 128}。いずれも全称定理ではない。d=6 の q=64
(h 偶、M_6 が arc でない) は対象外。

## 現在の根拠

- probe_d4audit.py / verify_d4audit.py (ALL_OK 35/35)、2 実装・
  2 走 byte 同一。数値は item 冒頭の表の通り。
- 証明鎖と限界は PROOF.md。b=0 の e=0 行に 7-root cell が無い
  ことには構造的理由 (多項式の次数低下) もあるが、機械結果を
  正本とする。

## 限界

- K1474 の hist8 に e=0 行の 8-hit cell (q=128 で 128 個など) が
  含まれる点は k=9 との会計上の注意であり、K1474 の出版
  k-histogram と整合する (erratum 不要)。
- 軌道数 (404/146/6,896) の群論的説明、K1474 の N_norm=4,608 の
  説明は未解決。
