# K1445 独立監査（別セッション・別環境での再実行）

日付: 2026-11-30 / レーン: 高速レーン / 対象: K1445 kit
（research/experiments/ag2q-char2-diagonal-line-u4-absence-20261130/）

## 監査1: fetch-back + クリーン再実行

本監査は K1445 出版とは独立のセッション（別マシン環境、node v22 / python3）で実施。

- raw CDN から kit 5 ファイル（probe_k1445.js, verify_k1445.py, fresh_run.sh,
  out/probe_k1445.json, out/verify_k1445.json）を取得し sha256 を照合:
  **全ファイルが MANIFEST.md 記載値と byte-exact 一致**。
  - probe_k1445.js c31450ff…, verify_k1445.py 4c5aff1f…, fresh_run.sh 9b677a49…,
    out/probe_k1445.json 68c35e01…, out/verify_k1445.json db26a88c…
- 取得した out/*.json を「出版時点の出力」として fresh_run.sh を実行:
  **FRESH-RUN OK**（再生成前後で hash 一致、すなわち出版出力と再生成出力が
  byte-exact 一致）。
- 各実行の終了出力: probe ALL_OK=true（18 checks）、
  verifier ALL_OK=True（13 checks、V1..V8 + V7 probe 突合 PASS）。

## 監査2: 手法独立の第三の機械確認（証明書恒等式による）

本セッションでは K1445 とは独立に、external chart の u=4 不在を
λ-ラベルの多項式証明書方式で機械検証する別実装を開発していた
（定理D と同内容に到達した重複研究。出版には用いず、ここに監査記録として残す）:

- **証明書恒等式** A·E1c + B·E2c = E3c·W（GF(2)[a,b,e,c] 上の形式的恒等式、
  A 42項 + B 32項は決定的ガウス消去で発見）。ここで
  E1c=ab+ae²+be²+e²+ac+bc、E2c=ae+ab²+eb²+b²+ac+ce、
  E3c=be+ba²+ea²+a²+bc+ce、W=(b+e)(ab+1)(ae+1)(be+1)。
  N+3f ケース「どの 2 式も残りの第 3 式（分母 3 因子が非零のとき）を導く」の
  代数的実装。
- 4f ケース: P1+P2=(a+d)(b+e) 恒等式（2 式同時成立 → distinct 矛盾）。
- INF+3f: E1+E2=b+e。INF+N+2f: 組論理（全 c、q=8..64）。
- external 全 chart の census（q≤16 全 c、q=32 先頭 3 c）で u∈{3,5,6}・
  #held 構造 {0,1}/{0,1,3} を再確認。9 checks ALL_OK、2 走 byte 同一。

この第 3 実装は定理D の対角線定理（幾何）とは独立な代数経路で同じ結論
（u=4 不在）に到達しており、K1445 主張の三重の独立機械確認となる。

## 結論

K1445 kit は別環境で完全再現可能・出版出力と byte-exact 一致・
第三の手法（多項式証明書）による独立確認も一致。監査結果: **PASS**。
新規 K 項目は不要（K1445 の検証強化のみ）。

標準 11×11 空盤・19 roots・二石root・第三手・S2・全 closure class は
全時点 UNKNOWN・verdict 不消費。
