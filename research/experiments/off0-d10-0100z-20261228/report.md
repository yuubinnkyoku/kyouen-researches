# OFF0-D10 法則キット (fast lane 0100z, 2026-12-28)

OFF0-D10: H(s; X; s-10) (s=sum(X), X は s の分割族) の完全パラメトリック法則。
OFF0シリーズの次ラング (OFF0-D9 = K3588 の続き)。D10 スライス (H(s+k;X;s-10))
の k=0 点 = C子供供給源。

## 主張 (claims_d10.js v5, 本ワーク)

値は 0/1/2。sp = s%2。分類: r = #1, Y = X∖1, mu = min(Y),
n2 = #2, n3 = #3, R = Y∖2。

1. **[1^s]**: s偶→0 / s奇: s<=9→1, s>=11→2。
2. **[m,1^r]**: m=2: r∈{1,3}→1他0 / m=3: r奇→0, r偶: r<=6→1, r>=8→2 /
   m=4: r∈{0,2}→0他1 / m=5: r=0→1, r=1→0, r∈{2,3}→1, r>=4→2sp /
   m=6: r=0→0, r∈{1,3}→1, 他2sp / m=7: r∈{0,3}→1, r<=5→0, r>=6→2sp /
   m>=8: r=0: m=9→1他0, r∈{1,3}→1, r∈{2,4}→0, r>=5→2sp。
3. **[2^j,1^r]**: j=2: r偶→0, r奇: r<=5→1, r>=7→2 / j=3: r=0→0他1 /
   j>=4: r=1→1, r偶→0, r奇>=3→2。
4. **[3^j,1^r]**: j=2: r偶→0, r奇: r<=3→1, r>=5→2 / j=3: r=0→1, r=3→1,
   r=2→2, r偶>=6→2, 他0 / j=4: r偶→0, r=3→1, r奇他→2 /
   j>=5: r=0→0, r=3→1, r=4→0, 他2sp。
5. **mu5+ (|Y|>=2, mu>=5)**: r=0: mu=5→2sp, mu>=6→0 / r∈{1,3}→1 /
   r∈{2,4}→0 / r>=5→2sp。
6. **mu4**: r=0: n4=1→1, [5,4^j](n4>=2)→1, [4,4,4]→1, 他2sp /
   r=1: [4,4,1],[5,4,1]→1, 他2sp / r=3→1 / r∈{2,4}→0 / r>=5→2sp。
7. **mu3n1 (3が1個, 残り>=4)**: r=0: n4=0→1 ([5,3]→0), n4=1: [4,3]→1,
   [5,4,3]→1, 他2sp, n4=2: [4,4,3]→1, 他2sp, n4>=3→2sp / r=1→0
   ([5,3,1]→2 EXC) / r=3→1 / r=4→0 / r=2,r>=5→2sp ([4,3,1,1]→0 EXC)。
8. **mu3R (3がj>=2個, R>=4)**: r=0→0 ただし **mod-6 スパイン則** (下記) /
   r=1: [4,3^j,1]→0, 他2sp / r=3→1 / r=4→0 / r=2,r>=5→2sp。
9. **mu2a [a,2^j,1^r]**: r=0: j=1: a∈{4,6}→0他1, j=2: a=3→1, a=5→2,
   他0, j>=3→2sp ([3,2^3]→0 EXC) / r=1: j=1: a=4→1他0, j=2: a>=6→1他0,
   j>=3: a=5→0他1 / r=2: j=1: a=3→1, a<=5→2sp, a>=6→1, j>=2: a=3→1他2sp /
   r=3: j=1: a∈{3,4}→1他2sp, j>=2→2sp / r=4→0 ([3,2,1^4]→1 EXC) /
   r>=5: j=1: a=3→1 ([3,2,1^r]スパイン) 他2sp, j>=2→2sp。
10. **mu2ab [a,b,2^j,1^r] (a>=b>=3)**: r=0: j=1: b=3: a∈{4,5}→1,
    a>=8→0, 他(a∈{3,6,7})→2sp, b=4: a<=5→1他2sp, b>=5→1, j=2→0,
    j>=3→2sp / r=1: j=1: (b=3,a>=4)→2sp他0, j>=2: [4,3,2^j,1]→0他1 /
    r=2: j=1→1, j>=2→2sp / r=4→0 / r=3,r>=5→2sp。
11. **mu2R3 [R,2^j,1^r] (|R|>=3, minR=min(R))**: r=0: j=1: minR=3→0,
    minR=4→2sp, minR>=5→1, j=2→0, j>=3→2sp / r=1: j=1: minR=3→2sp,
    minR>=4→0, j>=2: [3,3,3,2^j,1]→0, 他1 / r=2: j=1→1, j>=2→2sp /
    r=3→2sp / r=4→0 / r>=5→2sp。

**EXC 表 (census s=1..24 のみ、s=9..11 の6族)**:
[3,2,2,2]@9→0, [3,2,1,1,1,1]@9→1, [5,3,1]@9→2, [4,3,1,1]@9→0,
[4,3,3]@10→1, [5,3,3]@11→1。

**mod-6 スパイン則 (mu3R r=0)**: Y = [6,3^j] / [5,4,3^j] / [4,4,4,3^j]
(j>=2) のとき値は s≡3 (mod 6) なら 2 (=2sp)、それ以外 0。
census (s=15,21) + OOS (s=27) + far (s=33) + PyHスポット (s=39) で確認。

**[3,3,3,2^j,1]→0 (j>=2)**: census j=2..7 + OOS j=8..10 + far j=11..13
(s=32,34,36) + PyH j<=10 で確認。

## 検証

- **census s=1..24** (7,337族): engine 直接 bad=0 (resid_off0d10.js)。
  base(s%2) からは 3,301族 (45.0%) が逸脱。値ヒストグラム: 0=4,092 /
  1=1,478 / 2=1,767。
- **OOS s=25..30** (21,291族): bad=0 (oos_off0d10.js)。初回は3族のみ失敗
  ([6,3^7],[5,4,3^6],[4,4,4,3^6]@27 → すべてmod-6スパインのOOS継続)。
  mod-6則へ統一して bad=0。逸脱 9,848族 (46.3%)。
- **far-OOS プローブ s=31..37** (92,141族): **全 s で bad=0**。
  s=31: 6,842 / s=32: 8,349 / s=33: 10,143 / s=34: 12,310 / s=35: 14,883 /
  s=36: 17,977 / s=37: 21,637。**失敗境界は s=37 まで未検出**。
  主張エンベロープは s<=30 と明示し、s=31..37 はプローブ証拠とする
  (output/faroos-probe.txt に per-s 統計と full dump の sha256)。
  計 120,769族 (s=1..37) で法則と engine が一致。
- **電池 verify_d10.js** (ALL PASS, 34,084チェック):
  X0 engine pin (sha256 865b2f71...) / V0a census bad=0 + published dump
  byte-identical (TAMPER) / V0x OOS bad=0 + dump byte-identical /
  V1 決定性 (2回計算 byte-identical) / V2 REDUCTION / V3 TAMPER 8種
  (T1 flip-base det=4036, T2 all-ones det=7, T3 mu2ab-spine det=59,
  T4 mod6-spine det=8, T5 3332j det=6, T6 mu2a-j3 det=21, T7 EXC det=5,
  T8 43j1 det=3 — 全て検出) / V4 mod-6 スパイン監査 s=1..30 (18族)。
- **REDUCTION恒等式 (V2)**: v10(s,X) = mex{ off0d9claim(s-1,Y) (A子,
  公開済みOFF0-D9法則 K3588), H(s-1,X∖1,s-9) (B子, OFF0-D8点, engine),
  1^H(s-1,X,s-11) (C子, deficit-1 D10点, engine, s>=11) }。
  s=1..20 (2,713族) で claim・engine 両方と 0 不一致。
  A子構造は公開 OFF0-D9 法則から完全に決まる。B子は OFF0-D8 点であり、
  OFF0-D8 法則化が次ラングなら reduction は claim-only になる。
- **独立 Python xcheck (xcheck_d10.py)**: 生再帰 H (別コードパス) +
  Python移植 claims (claims_d10_py.py)。Y1 census s=1..24 (7,337) /
  Y2 OOS s=25,26 (4,394) / Y3 reduction s=1..12 (271) / Y4 スポット監査
  (EXC 6行 + mod-6スパイン j=2..9 → s最大39 + [3,3,3,2^j,1] j=2..10) =
  **12,080チェック 0 bad**。JS claim との等価は「両者が全検査点で
  engine と一致」により担保。

## 抽出プロセス (再現)

1. `node dump_off0d10.js 1 24 output/off0d10_census.txt` (7,337行)
2. `node resid_off0d10.js 1 24` — 残差を class|r 別に集計。
   v1 bad=1,318 → v2 1,102 → v3 331 → v4 3 → v5 0。
   v3→v4 修正: mu2ab r3→2sp (168残差), mu3n1 r2→2sp (45),
   mu3R r2→2sp (38), mu2a r1 j=2/j>=3 の a奇数則 (28),
   mu2ab r0 j=1 スパイン b=3: a∈{4,5}→1, a>=8→0 (33)。
3. `node dump_off0d10.js 25 30 output/off0d10_oos.txt` (21,291行)
   → `node oos_off0d10.js output/off0d10_oos.txt`
4. far-OOS: s<=34 は単一プロセス、s>=35 は `dump_batch.js` 分割
   (s=35 単一プロセスは ~1GB コンテナ上限で OOM kill exit 137、
   5,000族/バッチの fresh process 分割で解決)。
5. `node verify_d10.js` (電池) / `python3 xcheck_d10.py` (xcheck)

## 技術メモ

- push経路: tools.github_app.push_files。fetch-back検証は
  get_file_contents → result.content[] から resource.text を持つ要素を選ぶ。
- bash長出力は~6k charsで切れる。node実行のUNDICI-EHPA警告は無視。
- dump_off0d10.js の引数は (smin smax outfile)。v1 は (smax outfile)
  だったため出力先を誤ってファイル「30」に書いた (即座に発見・修正)。

## 次の課題

1. **OFF0-D8 法則抽出** (B子の claim化 → REDUCTION の完全 claim-only 化)。
2. far-OOS s=38.. の継続 (失敗境界の探索。s=37 まで未検出)。
3. deficit-1 D10 点 (C子 H(s-1,X,s-11)) の族化・法則化。
4. OFF0-D11 (次オフセット) — OFF0シリーズの前進。
5. 11x11 接続: OFF0-D10 は D10 スライスの C子供給源。D10 スライス
   法則化 (k>=1) に本則を入力として使える。

11x11 空盤 UNKNOWN 不変・verdicts 不消費・全 row adoption-pending
scratch・WIN/LOSS adjudication は chain owner 専権・check.py/build.py
未実行・PC 到達不可 (scheduled task)。
