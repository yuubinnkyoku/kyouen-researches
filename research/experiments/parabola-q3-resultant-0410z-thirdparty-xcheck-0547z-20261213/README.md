# parabola-q3-resultant-0410z-thirdparty-xcheck-0547z-20261213

2026-12-13 長期レーン 0547z セッション（scheduled task・パソコン到達不可）。
0410z 高速レーン出版の K2237（q=3 b-終結式消去・survivor
k=115,965,452 の q=3 kill）の**第三者検証**キット。
出版キット（q3_resultant.py / cong_solver.py / q3_published_scan.py）の
コードは一切使用せず、出版テキスト（K2227 補題・K2237 README・ログ値）
のみから書き下ろした独立実装 `scripts/q3_sieve_xcheck.py` による。

## 1. 独立系統（出版キットとの差分）

| 要素 | 出版キット | 本キット |
|---|---|---|
| moment 候補 | 因数分解 + Tonelli-Shanks + Hensel + CRT | **全域増分走査**（|S| ≤ 2(3n−3)/(k(k−3))・合同式 D \| (N+2A·S²) を直接判定・因数分解不使用・パリティ Q≡S mod 2） |
| 終結式 | Sylvester 5×5 Laplace 展開 | **Sylvester 5×5 Bareiss（fraction-free）+ 整数点評価 → Lagrange 補間で係数復元** |
| 整数根発見 | Sturm 連鎖 + modular-CRT | **modular レジデュア集合 A_p のうち最小2素を選び [0,k] を直接ウォーク**（Sturm 不使用） |
| 多項式形 | 係数ごと手計算 | **自前の多変数多項式展開から導出**（出版形と一致を機械検証） |

いずれも探索論理は同じ（budget-1 盤・moment 拘束下の正確勘定
tri[s] = ext[−s] + [s=su] の必要条件チェーン）だが、実装・アルゴリズム
系統は独立。survivor kill は本キットで **repo 全体 6 実装系統目**。

## 2. 検証結果（すべて出版と一致・誤りなし）

1. **多項式形の三重一致**（selftest 1）: 自前導出の F6=6·E1・G6=6·E2 が
   出版形 E1_6・−3·E2m とも直接組合せ勘定とも k∈{4,12,16,19,28,56,193,22576}
   × su∈{0,1,2} × 30 点で完全一致。
2. **恒等式 R_A = p2²·R_B**（selftest 2）: (k,S) = (12,0), (19,3), (56,16)
   の3盤で、自前 Bareiss+補間の R_B に対し出版 L,M 公式の
   R_A = p0L²−p1LM+p2M² が係数単位で +p2²·R_B/9 と完全一致
   （G6=−3·E2m のスケール差 9 を除いて恒等・符号は+）。
3. **アンカー 9 盤すべて完全一致**: k=4 SURVIVES 7 feasible
   （brute と pipeline 一致・c=(2,1,1) 系の分布も一致）・k=12 KILLED・
   k=16 SURVIVES 1 (c=(4,6,6))・k=19 SURVIVES 2 (c=(5,7,7))・
   k=28 KILLED・k=56 KILLED・k=22576 KILLED・k=25884 KILLED・
   k=2837612 KILLED。moment S-候補リスト（S・Q 全桁）も全盤で出版と
   完全一致（例: k=2837612 の Q=1143050638765222780971131227092775580747254）。
4. **本命盤 k=115,965,452**: S=±10,614,118（Q 全54桁一致）の両方で
   **R_B が mod 101 で根を持たない**（どの整数 a にも R_B(a)≡0 (mod 101)
   とならない）→ 整数根は存在しない → feasible 0 → **KILLED at q=3**。
   出版の Sturm(R_A)=[38655150]（spurious）・modular(R_B)=[] をより強い
   単一素数証拠で再現。実行 25.6 秒。
5. **spurious 根の検証**: a₀=(k−2)/3=38,655,150 で p2(a₀)=0・
   R_A(a₀)=0（spurious 根の再現）・R_B(a₀)=33,269,365,747,614,487,648,901,256≠0
   （R_B は p2² 因子を運ばない）・E1_6(a₀,·) は非零定数 154,620,594 で
   b について解なし。出版主張「退化ケース・b について解なし」を完全再現。

## 3. 本キット実装のバグ開示（すべて検証過程で発見・修正・出版値との比較で検出）

1. **Lagrange 補間項の係数順序逆転**（(x−xj) 掛けの係数を誤る）。
   補間 verify 二点検査で発覚。
2. **Sylvester 行列の係数順序**（low-to-high で構築していました。
   2×3 の場合標準 Res と符号 (−1)^{df·dg}=+1 で一致するため結果は
   無影響だが、1×1 では符号が反転する。標準 high-to-low に修正し
   既知終結式 Res(x−1,x−2)=−1・Res(x²−1,x−3)=8 で較正）。
3. **`f2, f1, f0 = fv` アンパック順序誤り**（fv は [f0,f1,f2] low-to-high）。
   k=4 の S=+1 で発覚（b=2 の根を取り逃がし brute と不一致）。
4. **disc=0 の重解二重カウント**: 出版キットの開示バグ #2 と同一の過ちを
   独立に再発（k=4 S=0 で c=(2,1,1) を2回計上）。`sorted(set(bs))` で修正。
   出版側バグ開示の妥当性を第三者系統からも裏付け。

バグ 3・4 は k=4 アンカーの brute/pipeline 不一致（8 vs 7）として
最初の anchors 実行で検出。修正後は全盤一致。

## 4. エピステミクス

- kill は moment 拘束下の正確勘定による**無条件**結果（必要条件の
  不成立 = 飽和配置の不存在の証明）。本キットはその計算部分の
  独立再現であり、紙証明補題（K2227・K2234）自体には依拠しないが
  その文言通りの実装である。
- 生存（feasible > 0）は必要条件の通過のみで**存在主張ではない**。
- R_A = p2²·R_B の恒等式は係数単位の機械検証（3盤）。形式的証明は
  引き続き今後の課題（出版と同一の位置づけ）。
- **11×11 空盤は UNKNOWN のまま**（放物線盤の計数下界のみに影響）。
- check.py/build.py 未実行（repo checkout なし・慣例開示）。
- パソコン到達不可（scheduled task 実行）。

## 5. 再現

```sh
python3 scripts/q3_sieve_xcheck.py selftest        # 三重一致+恒等式+較正
python3 scripts/q3_sieve_xcheck.py anchors         # 9盤アンカー（bruteつき）
python3 scripts/q3_sieve_xcheck.py 115965452       # 本命盤（約26秒）
```

依存: Python 3 標準ライブラリのみ（fractions・math）。

## 6. ファイル

```
README.md                     本書
scripts/q3_sieve_xcheck.py    独立検証器（Bareiss+補間+modularウォーク）
output/selftest.log           三重一致・恒等式・較正ログ
output/anchors_run.log        9盤アンカー実行ログ（brute一致つき）
output/survivor_run.log       本命盤 k=115965452 の実行ログ
output/spurious_root_check.log  退化点 a0=38655150 の検証ログ
MANIFEST-sha256               sha256 一覧（自己を除外）
```
