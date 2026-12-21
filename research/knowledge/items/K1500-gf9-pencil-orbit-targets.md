---
id: K1500
title: "W(3,9)=GF(9) pencil族の軌道別目標 n_i（X=1,977,669・13軌道）: 空軌道は定理の2ペア {e2,e1},{e2,e0} ちょうど。q=3の追加空軌道は {e2,e2+e3} と特定"
kind: computation
status: computed
topics: [geometry, search-methods, verification, certificates]
aliases: []
relations:
  - {type: extends, target: K1499, note: "K1499の次課題「GF(9) 全目標表」を実施。q=9 の全37,638,000インスタンスを列挙・blocking全件検証（bad=0）し、0含有distinct族集合 X=1,977,669 の軌道別目標 n_i（13軌道）と恒等式を新規確定。空軌道は (1,10),(1,91) のみで、idx_e1=10・idx_e0=91 より定理の2ペア {e2,e1},{e2,e0} と同一と確認。「q≥4では空軌道はちょうど2つ」の検証範囲が q=4,5,7,8,9 に拡大"}
  - {type: related, target: K1490, note: "K1490のpencil族の q=9 (GF(9)) における族レベルの軌道構造データ。q=9のn_i表は（分類予想が正しければ）K=89 censusの基準値"}
  - {type: related, target: K1498, note: "小qの追加空軌道の正体特定（q=3の追加空軌道はペア {e2, e2+e3}、q=2の非空軌道は {e1, e1+e2+e3} のみ）は、K1499が予測した「{e2,e2+e3}型」を精密化する観察"}
  - {type: extended_by, target: K1502, note: "観察(4)の小q空軌道の機構が K1502 の t.i. 直線交叉補題（全称証明）で解明された（q≤3 では3点交叉不可能 → q=3 の追加空軌道 {z,z+p} は空）。keys0 出力は K1502 の linecheck 検証入力として再使用"}
artifacts:
  - {path: research/experiments/w40-gf9-pencil-orbit-targets-20261201/README.md, role: manifest, note: "再現手順・結果表・sha256・限界"}
  - {path: research/experiments/w40-gf9-pencil-orbit-targets-20261201/targets_stream.js, role: solver, note: "メモリ節約ストリーミング n_i 計数器（独立実装。元 targets.js は1.98M集合の全ロードで3GB環境でOOMするため新規作成）"}
  - {path: research/experiments/w40-gf9-pencil-orbit-targets-20261201/w40_constcheck_stream.js, role: verifier, note: "ストリーミング軌道内恒常性検査（w39gf.js に streamconst モードを注入した単体動作コピー）"}
  - {path: research/experiments/w40-gf9-pencil-orbit-targets-20261201/board_q9.txt, role: data, note: "W(3,9) 盤（NP=820, NL=820、初構成。sha256 e1666b29…、リセット前後で byte 一致）"}
  - {path: research/experiments/w40-gf9-pencil-orbit-targets-20261201/outputs/family_run_log_q9.txt, role: data, note: "チャンク別族列挙ログ: 37,638,000インスタンス・blocking bad=0・raw with0 4,085,100→sort-u 1,977,669。per-root 45,900=(q²+q)(2^q−2) と一致"}
  - {path: research/experiments/w40-gf9-pencil-orbit-targets-20261201/outputs/targets_w40_q9.txt, role: data, note: "q=9 n_i表: (1,2):43029,(1,10):0,(1,91):0,(1,172):11826,(10,11):78507,(10,13):78507,(10,14):78507,(10,15):78507,(10,19):11826,(10,20):26970,(10,22):26970,(10,23):26970,(10,24):26970・恒等式 7,570,516,932 EXACT"}
  - {path: research/experiments/w40-gf9-pencil-orbit-targets-20261201/outputs/constcheck_w40_q9.txt, role: data, note: "軌道内n恒常性: 89ペア一括計数・78検査 0不一致 ALL_CONST"}
  - {path: research/experiments/w40-gf9-pencil-orbit-targets-20261201/outputs/targets_check_q7.txt, role: data, note: "検証チャネル: 新ストリーミング実装が出版済みq=7値（X=175,175・n_i全11値・恒等式）を完全再現"}
  - {path: research/experiments/w40-gf9-pencil-orbit-targets-20261201/outputs/constcheck_check_q7.txt, role: data, note: "同: q=7 恒常性66検査 ALL_CONST（出版66件と同数・0不一致）"}
  - {path: research/experiments/w40-gf9-pencil-orbit-targets-20261201/outputs/smallq_orbit_identity.txt, role: data, note: "小q空軌道のベクトル正体: q=3追加空軌道={e2,e2+e3}、q=2非空軌道={e1,e1+e2+e3}のみ、q=4..9の空軌道は全て定理2ペアと同一"}
---

# W(3,9)=GF(9) pencil族の軌道別目標 n_i と空軌道の精密化

## 命題

W(3,9)（GF(9)=F_3[x]/(x²+1)、シンプレクティック形式は K1489/K1499 と同一、正規化ラベリング point 0=e3, point 1=e2）において:

**(1) 計算（EXHAUSTIVE・族全インスタンス）**: K1490 pencil族の全インスタンス 37,638,000 件（820 root × 45,900 = (q²+q)(2^q−2) per root）を列挙し、全件 blocking 検証 bad=0。0含有 distinct 族集合は **X = 1,977,669**（raw 4,085,100 の重複除去後）。

**(2) 計算（EXHAUSTIVE）**: G0（点0固定生成群、91 transvection 生成元）のペア軌道は 13 個（sizes 360,729×4,3645,7290,29160,58320×5、和 334,971=C(819,2) と整合）。軌道別目標 n_i は:

- (1,2): 43,029・(1,10): 0・(1,91): 0・(1,172): 11,826・(10,11): 78,507・(10,13): 78,507・(10,14): 78,507・(10,15): 78,507・(10,19): 11,826・(10,20): 26,970・(10,22): 26,970・(10,23): 26,970・(10,24): 26,970

恒等式 Σ|O_i|·n_i = X·C(K−1,2) が EXACT（1,977,669·C(88,2)=1,977,669·3,828=7,570,516,932）。

**(3) 観察（計算事実）**: 空軌道は (1,10)・(1,91) のみで、idx_e1=10・idx_e0=91 より**定理の2ペア {e2,e1},{e2,e0}（K1499 空軌道定理）とちょうど一致**。「q≥4 では空軌道は定理の2つちょうど」が q=4,5,7,8 に加えて q=9 でも成立（全称証明ではなく計算事実の積み重ね）。

**(4) 観察（小qの精密化）**: q=3 の追加空軌道は点2=(0,0,1,1) より **{e2, e2+e3}** と特定（K1499の「{e2,e2+e3}型」予測を確認）。q=2 では非空軌道は (3,6)={e1, e1+e2+e3} のみ（n=1）で、定理2ペア (1,3),(1,7) に加え (1,2),(1,11),(3,4),(3,5) が空。

## 対象範囲

- 族: K1490 pencil構成の全インスタンス（k=1..q−1=8）。q=9 は族レベルの主張で、「W(3,9) 全最小 blocking set = 族」分類予想は前提しない。
- 定理（K1499）が保証するのは {e2,e1},{e2,e0} の2軌道が空であること（全素数冪）。(3) の「ちょうど2つ」は q=4,5,7,8,9 の計算による検証。

## 現在の根拠

- 族列挙・blocking検証・盤・軌道BFSは w39 kit の w39gf.js（出版済み・q=5/q=3で出版値再現済み実装）をそのまま使用。盤 board_q9.txt は sandbox リセット前後の2回の構成で byte 一致。
- n_i 計数は新規ストリーミング実装 targets_stream.js（元 targets.js は 1.98M 集合の全ロードが 3GB 環境で OOM）。**独立チャネル検証**: 同一ストリーミング実装を q=7 に適用し、出版済み値（X=175,175・n_i 全11値・恒等式・軌道 reps/sizes・恒常性66検査）と完全一致。q=7 の族列挙（2,822,400インスタンス・bad=0・sort-u後X一致）も自ホストで再実行。
- 軌道内 n 恒常性: q=9 で 89 ペア一括計数・78 検査 0 不一致 ALL_CONST。
- keys0_unique 全行について長さ・popcount=K=89・bit0 含有のセルフチェック（badLen=badSize=bad0=0）。

## 限界・未検証

- keys_all（0非含有を含む全 distinct 族）は計算資源節約で未計測（q=8 と同じ "—" 扱い）。q=9 の族 distinct 総数は未確定。
- 「q≥4 で空軌道はちょうど2つ」の全称化は未証明。次の検証点は q=11（素体、約395Mインスタンス、長期レーン規模）。
- 【K1502で解決済み】小qの追加空軌道の機構: t.i. 直線交叉補題（1 ≤ |ℓ∩B| ≤ q−1、全称証明）により q=3 では3点交叉が不可能で、追加空軌道 {z,z+p}={z,z−p}={e2,e2+e3} の空性が証明された。{e2,e2+e3} の特定は K1502 系B で裏付けられた。
- 11×11標準空盤・19 roots・二石root {60,27}・第三手 {100,108}・全closure class は全時点UNKNOWN・verdict不消費。
