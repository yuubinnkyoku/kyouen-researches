---
id: K1639
title: tw2Lists npgl 分岐の d≤57 上限は旧 k≤57 宇宙の遺物 — Lemma TW2（単元の f-冪剰余は 1 mod 2^(v2(f)+2)）により正しい宇宙は d ≤ 2^depth2 で上限不要、除去で f=96 k=193 残存が完全解消（truth 不変・46 行で確認）・残存クラスの発火条件は v2(f)≥4 ∧ k≡0,1,2 mod 2^6（w140 予測(d) は REFUTED）・m=2^7 クラスは v2(f)≥5 で初出現
kind: proposition
date: 2026-12-04
experiment: research/experiments/w142-tw2lists-universe-cap-20261204/
relations:
  extends: [K1638]
  uses: [K1632]
status: proved
---

## 主張

1. **Lemma TW2（証明）**: 偶数 f に対し、単元 x の f-冪剰余 r = x^f はすべて
   r ≡ 1 (mod 2^(v2(f)+2)) を満たす。
   証明: x は単元なので x 奇数（2 | M の文脈）。LTE より
   v2(x^f − 1) = v2(x−1) + v2(x+1) + v2(f) − 1。
   x−1, x+1 は連続する偶数で一方は 4 の倍数なので v2(x−1) + v2(x+1) ≥ 3、
   よって v2(x^f − 1) ≥ v2(f) + 2。∎
   ハーネス設定の depth2 = v2(f)+2（f=16: v2f=4, depth2=6・f=96: v2f=5, depth2=7）
   はこの補題そのものであり、split 座標 d = 2^a (a ≤ depth2) の '0' は必ず dead。
   **npgl tw2 リストに上限は不要**（正しい宇宙は d ≤ 2^depth2）。

2. **公表ハーネスの欠陥と修正（機械検証）**: 公表 w132-repaired.js
   （blob 0b6f04a3）の tw2Lists() npgl 分岐には旧 k≤57 宇宙の遺物
   `while (d <= 57 && Math.log2(d) <= cfg.depth2)` が残存し、npgl リストが
   d=32 で打ち切られて d=64 座標が欠落していた（gsplit 分岐に上限はない）。
   上限除去（1 行）により:
   - **f=96 k=193 完全クローズ**: refined form 156 OK / 0 違反（旧 152/4）・
     naive 0 MISS（旧 4）・killer-structure 144 OK / 0 失敗（旧 138/6）・
     W96 148 OK/0・witness 148 OK/0。truth 不変（realized 156・dead 148・
     per-k 同一。killerA 帰属 60→66・s2 source 24→30 のみ変化）。
   - **回帰**: 8 モード（d16/d32/d48/d64/d80/d96/d11/d34）× k=4..57 で
     旧 vs 新 byte-identical（16/16）。v2(f) ≤ 3 では 2^depth2 ≤ 32 < 64 で
     上限が不活性（公表結果への影響なし）。

3. **残存クラスの発火条件（構造帰属・有限確認）**: 欠落座標 d=2^6 が影響するのは
   depth2 ≥ 6（v2(f) ≥ 4）かつ k ≡ 0,1,2 mod 64 の行。
   - **w140 予測 (d)「v2(f) ≤ 4 では残存不出現」は REFUTED**: f=16/32/48/80
     （v2f=4..5）× k=64/65/66 の 12 行すべてで旧エンジンに m=64 sigma=1 残存
     （form 違反 8/8/4・8/8/4・2/1/2・8/8/2・非 m=64 署名ゼロ）。
     新エンジンは 12/12 クリーン・truth 不変。
   - **m=2^7 座標クラス（初出現）**: k=256 で f=16（depth2=6）旧は m=64 のみ
     （2 件・m=128 ゼロ）、f=32（depth2=7）旧は m=64（2）+ m=128（2）。
     m=2^7 クラスは v2(f) ≥ 5 でのみ出現。m=64 と m=128 は常に対で発火
     （k ≡ 0,1,2 mod 128 ⟹ k ≡ 0,1,2 mod 64）。
   - **署名**: 残存は form 違反 + naive MISS + killer-struct 失敗のみで、
     witness 違反・W 違反・predicate 違反はゼロ（16 旧行すべて）。
     形式的帰属の欠落であり真値を変えない。

4. **K1638 との関係**: w140 の「f=96 は必要だが不十分」残存は
   v2(f)=5 特有の数学的機構ではなく、ハーネスの npgl 宇宙定義の欠陥だった。
   K1635 の完全 conflict 集合は npgl cap 除去と合わせて十分。
   w140 予測 (a)(b)(c)（f=224 k=449・f=96 k=386・f=288 k=577）は旧 capped
   エンジンの残存発火範囲の予測に変質する（新エンジンでは出現しないはず）。
   (b) k=386 と t2 k=257 は本ホストで V8 heap OOM（cgroup 約 1.04 GiB）で
   .FAILED 記録・メモリ余裕あるホストへ持ち越し。

## エピステミック状態

- Lemma TW2 は数学的証明。発火条件（3.の構造帰属）は補題とハーネス構造から
  導かれる構造命題で、46 測定行（回帰 16・閾値 24・t2 4・d96-193 2）で
  有限確認済み（反証可能予測として事前登録した w140 (d) は反証された）。
- 全測定は (f,k) 行の有限完全列挙（d-mode ハーネス・決定性・旧/新両エンジン）。
  truth（realized/dead）は全行で不変。
- 11×11 空盤・19 roots・二石 root・第三手・全 closure class は全時点 UNKNOWN・
  verdict 不消費・WIN 行の裁定は chain owner 待ち。
- check.py/build.py は sandbox に repo 全体がなく未実行（慣例的開示）。
