# w47 — G0 = P0（ベクトル安定化群）特定 kit

K1507（W(3,q) G0 ペア軌道分類）の続きで、群 G0 自体を特定する:
**奇素数冪 q に対し G0 = P0 = {g ∈ Sp(4,q) : g·p0 = p0}、|G0| = q⁴(q²−1)**。
証明メモは `w47-PROOF.md`。

## 内容

- `w47.js` — 単一ファイル kit（Node.js、外部依存なし）。モード:
  - `fieldcheck <q>` — 有限体の整合確認
  - `ss <q>` — Schreier-Sims で |perm(G0)| を q⁴(q²−1) と比較（q=2..13）
  - `enum <q>` — brute-force 全列挙（q≤5, q=4 で 3840）
  - `p0perm <q>` — (A,ψ,t) パラメータ化の全単射検証（q=3,5）
  - `stab <q>` — 点軌道 BFS + |Stab| 整数性（q=3..13）
  - `keycensus <q>` — K1507 key の全ペア census × 閉形式 × per-key BFS（q=5..41。q=37/41 の fieldSpec 行は 2026-12-01 高速レーン w48 で追加（DEG=1 の素数、他の素数と同一経路））
  - `sl2gen <q>` — canonical W-transvection が SL(2,q) を生成（q=2..49）
  - `comm <q>` — 中心元交換子語 [h_A H_e2 h_A⁻¹, H_e0] = τ_{p0,λ}（奇 q=3..49）
  - `decomp <q> <N>` — P0 元の G0 因子分解の行列完全一致（奇 q=3..49）
  - `buildg <q> <N>` — K1507 Lemma 2 buildG 検証（q=3..13）
  - `p12 <q>` — P1/P2 単一軌道 BFS（q=5..27）
  - `mitm <q>` / `c2scan <q>` — 標数 2 中心元語探索（q=4 witness）
  - `calib <q>` — フィールド較正
- `w47-PROOF.md` — 定理 D'' の構成的証明（奇 q）、偶数 q の実証と trace 障害、
  keycensus q≤41 の結果表
- `outputs/` — 全実行ログ（102 ファイル、`w47_<mode>_q<q>.txt`。q29/q31/q37/q41 keycensus は 2026-12-01 w48 追加）

## 主な結果

1. **定理 D''（全称証明・奇素数冪 q）**: G0 = P0、|G0| = q⁴(q²−1)。
   Sp(W) ⊆ G0 + Heis ⊆ G0 + 中心元交換子語 の構成。perm 核は自明
   （旧 /z 期待値は誤りと確定）。
2. **SS 実装バグ 2 件を修正**し q=2..13 全一致。enum（brute-force）q≤5 一致。
3. **trace 障害**: 標数 2 では ψ-canceling H-語の中心値が trace-0 に留まる。
   q=4 で depth-6 中心元語 witness を MITM 発見。
4. **keycensus q = 23, 25, 27, 29, 31, 37, 41**: 全ペア（24.95 億ペアまで）の census が
   K1507 閉形式と厳密一致、全 key impure=0。P1/P2 単一軌道も q≤27 実測。
   q=29 は P2（365,835）、q=29/31/37 は P3 と P6 全 t-class の collinear key
   （最大 68,921 ペア）をフル BFS で単一軌道として機械確定。
   （高速レーン w48・2026-12-01 追加: q=29 3.19 億・q=31 4.74 億・q=37 13.55 億・q=41 24.95 億ペア。）
5. **stab q=3..13**: 点軌道閉形式（p0: 1、e2/e0 系: q(q+1)、e1: q³）。

## K1507 との関係

K1507 は perm(G0) の pair への作用を群論的に閉じた。本 kit は
G0 = P0 を特定し |G0| = q⁴(q²−1) を与えることで、K1507 の仮定
（群の大きさ）を構成で埋める。K1507 次候補 (b)（q=23,25,27 の key 軌道表）は
keycensus（q≤27 + w48 の q=29,31,37,41）で消費済み。次候補 (a)（P3–P6 key 内推移性）は
stab の |Stab(e2)| = q³(q−1) 等のデータが道具になる。

## 実行環境に関する定型開示

標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・
全 closure class は全時点 UNKNOWN・verdict 不消費。本 kit は 11×11 の
k-chain 測定を含まない（新規 WIN/LOSS 行なし）。WIN 行裁定は
chain owner 待ち。
