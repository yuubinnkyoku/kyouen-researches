# OFF0-D10 reduction closure + independent replication (0200z fast lane)

K3590 (0100z fast lane) が OFF0-D10 完全クラス法則を出版した直後の並走
セッション。本キットは K3590 に依存しない独立抽出・独立検証を行い、
3点の追加成果を記録する。

## 成果

1. **独立再現 (independent replication)**: K3590 とは別セッション・別
   コードパス (クラス別残差分析 vs K3590 の v1→v5 一括反復) で抽出した
   `claims_d10.js` (off0d10claim) が、K3590 の `claims_d10.js` v5
   (off0d10par) と s=1..30 全 28,628 族で**点別完全一致** (diff=0)、
   かつ両実装とも engine 直接値と bad=0 (output/equiv.out)。
   mu3R r0 スパイン則も到達一致: 本実装の tight-R 定式化
   (R=[6]/[5,4]/[4,4,4], sum(R)=3|R|+3 → 2sp) は K3590 の mod-6
   スパイン則 (s≡3 (mod 6) → 2) と同値 (3族形すべてで j の偶奇が一致)。
2. **OFF0-D10-REDUCTION の B子 claim化 (V3)**: K3590 の REDUCTION は
   B子 (OFF0-D8 点 H(s-1,X∖1,s-9)) を engine 値のまま残し
   「OFF0-D8 法則抽出が次ラング」としていたが、**公開済みの
   off0d8claim (claims_d7.js, 旧キット) が B子をそのまま被覆**する。
   V3: off0d10(s,X) = mex{ off0d9claim(s-1,Y) A子, off0d8claim(s-1,Z)
   B子 (Z=X∖1), 1^H(s-1,X,s-11) C子 (s>=11) } を s=1..24 全 7,337
   ステップで検証: claim 再構成は off0d10claim とも engine とも
   0 不一致。**残る engine 依存は C子 (deficit-1 D10 点) のみ。**
3. **D9-SLICE の k=1 アンカー claim化 (V4)**: K3588 の D9-SLICE 法則
   (d9claim) を {d8claim, d7claim} + engine D10 スライス点 (k>=2) +
   **本則 off0d10claim (k=1)** から再構成し、d9claim・engine 両方と
   s=1..14 k=1..16 全 8,112 ステップ 0 不一致。K3588 V4 では k=1
   C子も engine だった点が claim-only になった。

## 検証状態 (すべて engine-direct, fail-closed)

- check_off0d10.js: s=1..30 (28,628族) + s=31..32 (15,191) + s=33
  (10,143) + s=34 (12,310) = **66,272 族 bad=0** (output/check.out)。
  K3590 は s=37 までプローブ済みであり、本キットの s=31..34 は
  独立実装による追試として記録。
- verify_d10.js 電池: **107,221 チェック ALL PASS** (output/verify.out)。
  - X0: H vs Hraw (D10 スライス点 s+k=0..12, off0-D11 点) 1,932。
  - V0a: off0d10claim vs engine, census s=1..24 (7,337) bad=0。
  - V0x1..5: OOS s=25..30 (21,291), s=31..32 (15,191), s=33 (10,143),
    s=34 (12,310) すべて bad=0。
  - V2: D10-REDUCTION 恒等式 (engine 子値) s=1..14 k=1..16
    (8,112ステップ) bad=0。d10 = mex{H(s-1+k,Y,s-10) A子,
    H(s-1+k,X∖1,s-9) B子, 1^H(s+k-1,X,s-11) C子 (s>=11)}。
  - V3: 上記成果2。7,337ステップ, mismatches_claim=0,
    mismatches_engine=0。
  - V4: 上記成果3。8,112ステップ, 0/0。
  - V5 TAMPER: 7種の摂動 (flip-base det=545, ones-tail 3,
    mu5-constants 31, mu3R-tight 2, p2-j3 5, [4,4,4] 1, mu3n1-r1 1)
    全検出。
- xcheck_d10.py (独立 Python: 生再帰 H + 法則の独立ポート):
  **22,349 チェック 0 bad** (output/xcheck.out)。
  E1 census s=1..24 (7,337), E2 OOS s=25..27 (7,404),
  E3 還元恒等式 s=1..12 (271), E4 Pythonポート vs JS claim
  s=1..24 (7,337)。

## 法則の定式化について

本キットの claims_d10.js は K3590 のものと拡張的に同値だが、mu3R r0
スパインを「tight R」構造 (R の部分和が 3|R|+3 を満たす唯一形) で
定式化している。s≡3 (mod 6) でのみ値 2 を取るという K3590 の
mod-6 表現と、j の偶奇で決まる 2sp 表現は、3 つのスパイン族形で
機械的に同値である (R=[6]: s=6+3j, R=[5,4]: s=9+3j, R=[4,4,4]:
s=12+3j; いずれも s 奇 ⟺ 2sp=2 ⟺ s≡3 (mod 6))。

## 制約・未解決

- C子 (deficit-1 D10 点 H(s-1,X,s-11)) はまだ法則化されておらず、
  V3 は engine 値を使用。deficit-1 族の census・法則化が完全
  claim-only 還元の最後のピース (K3590 未解決3 と同一)。
- V4 の k>=2 D10 スライス点は engine 値 (D10-SLICE 法則は未抽出)。
- 主張エンベロープ: OFF0-D10 法則は s<=30 で engine 検証、
  s=31..37 は K3590 far-OOS プローブ + 本キット s=31..34 独立追試。
  全称定理ではなく機械検証済み予想。

11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is the chain owner's exclusive right;
check.py/build.py 未実行 (scheduled task、PC 到達不可)。
