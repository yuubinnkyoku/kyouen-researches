# NOTES-xcheck: K3693 (c=j−3 MASTER THEOREM) 第三者独立検証キット

セッション: 2026-12-29 高速レーン 0130z (cm3 xcheck・2200zレーンの
cm4/cm5/cm6 xcheck に続く cm 系列マスター定理 xcheck の最後の残課題)。
対象: K3693 (c=j−3 MASTER THEOREM, 2035zレーン, kit
`research/experiments/cm3-theorem-2035z-20261228/`, commit 参照)。
engine pin 447f639d (engine.py sha256 952fcdae…, 全キット共通 blob)。

本キットは K3693 の**第三者確認**であり、定理の著者は 2035zレーン。
X1 (verbatim 再実行) + X2 (独立分類器の生 engine 直接照合・彼らの窓を
全次元で超える) + X3 (独立証明・オリジナルとは異なる証明形状) の 3 部。

## X1: verbatim 再実行 (byte-exact)

- `their-verbatim/` に彼らの check_cm3.py / prove_cm3.py / prove_slices.py
  を sha256 明記で同梱 (get_file_contents → write_file → sha256 照合で
  byte-exact 再構成を確認済み)。
- 公開 output 6 ファイルと同一引数で再実行し、**出力 6 点すべて byte-exact
  一致** (sha256 比較・`output/x1-*.txt` が再実行出力):
  - check_cm3.py 1 10 24 10 32 → 70,422 cells ALL PASS
  - check_cm3.py 11 14 26 11 36 → 25,752 cells ALL PASS
  - check_cm3.py 1 2 12 6 50 → 7,854 cells ALL PASS
  - prove_cm3.py 14 18 10 16 → 29,920 steps ALL PASS
  - prove_cm3.py 6 12 6 40 → 16,072 steps ALL PASS
  - prove_slices.py → slice A 666 + S 642 + cross 478 ALL PASS
- 引数は出力の per-b セル数から逆算 (b=1: 23×11×33=8349 等、全点一致)。

## X2: 独立分類器 vs 生 engine (彼らの窓を全次で超える)

`x2_diffcheck.py` は K3693 命題文から独立に実装した行プロファイル型
分類器 (彼らの cell-at-a-time 型とは別コード路) を生 engine H と直接照合。
彼らの窓 (b≤14, m≤26, j≤11, z≤50) を**全次元で超える**:

| チェック | 窓 | セル | BAD |
|---|---|---:|---:|
| W1 連続窓 | b∈[1,16]×m≤34×j≤13×z≤48 | 290,178 | 0 |
| DEEP-B | b∈{20,30,40}×m=b..b+3×j≤6×z≤16 | 1,428 | 0 |
| DEEP-J | j∈{14,16,18,20}×b≤3×m≤24×z≤30 | 8,432 | 0 |
| RIDER | b=1×m∈{20,30,45,60}×j≤18×z≤26 | 2,052 | 0 |
| FAR-Z | b≤3×m≤18×j≤8×z=51..110 | 27,000 | 0 |
| ZSTAR-ROWS | b≤12×alive 全 zstar 行 z≤zstar+8 | 2,228 | 0 |
| **合計** | | **331,318** | **0** |

DEEP-B は彼らの窓の外の double-b 崩壊帯 (b=40, m=40..43)、FAR-Z は
彼らの z≤50 を 110 まで、RIDER は c=k−4 ライダーの深部、ZSTAR-ROWS は
alive 閾値・echo/flip/between 例外の全到達点を b≤12 で直接押さえる。

### engine blob 自体の差分検証 (`naive_engine.py`)

pinned engine.py とは独立の再実装 (明示 dict memo・別列挙) との差分:
ランダム族状態 4,000 + all-ones/単トークン 372 = **4,372 状態 BAD=0**。
X1 の byte-exact 再実行と合わせ、engine セマンティクスの健全性も二重確認。

## X3: 独立証明 (異なる証明形状)

`x3_prove.py`。オリジナル (2035z) は **lex 帰納 (m+b,j,z) + b 非依存
ケース表 (L3) + 長方形被覆グリッド (L4) + 遠方一様補題 F1 (L5)**。
本キットは **R 強帰納 + 有限シグネチャクラス系 (zstar/zrel クランプ) +
シグネチャごとの opts 同一性 + 構成的シグネチャ空間被覆** で同じ分類を
証明する。F1・ケース表・被覆グリッドは使わない。オラクルは K3693 命題文
から書き直した独自実装。

シグネチャ: (jcls {0,1,2,≥3}, mcls {2,3,4,5,≥6}, bcls {1,≥2}, meq,
zstar_cls [−4..6] exact / ≤−5, zrel_cls = clamp(z−zstar, [−7,5])/≥6,
σ, is21, b1j0)。

部品:
- **P1 スライス A (全1族 c=k−5)**: 窓閉包 1,262 セル + クラス被覆
  (kcls×kpar×zcls 87 combo、スケール証人込み) で自己閉鎖帰納。BAD=0。
- **P2 スライス S (単トークン c=−4)**: 窓閉包 1,224 セル + 78 combo。BAD=0。
- **P3a シフト表**: 子の zstar = 親 zstar + shift(move, jcls, mcls, meq)
  がクラス決定的であることを、公式の変動域 (b≤8×m≤12×j≤8) の全列挙
  1,697 チェック + 深部代表 (b,m≤40, j≤15) で検証。82 グループすべて
  shift 一意。BAD=0。σ_child = 1⊕σ (A/D/B)・j'cls の被覆性は代数的事実。
- **P3b claim-from-classes**: 290,178 セルで claim 値がクラスだけで
  再現されることを直接検証 (クラス系が claim を捕捉する証拠)。
- **P3c 窓ステップ検査 + 飽和**: 4 段階拡大窓 (最大 b≤24×m≤50×j≤16×
  z≤64) で帰納ステップ mex(子オラクル値)==claim を**合計 1,456,863
  ステップ**検証、シグネチャごとの opts 同一性 (signature 内で全セルが
  同一 opts 集合・同一 claim を与える) を確認、シグネチャ集合は
  **1,015 (R≥1) で 3 窓連続飽和**。BAD=0。
- **P3d 構成的被覆**: シグネチャ空間 (107,520 combo) をパラメータ化
  m = b+8−2j−2eps−zstar (mcls≥6) / 有界直接列挙 (mcls≤5) で完全走査し、
  **充足可能 1,016 combo すべてに証人 (未束縛次元はスケール証人 b,m≤40,
  j≤19, zrel≤20, zstar≤−20 を含む)、非充足 106,504**。全証人でステップ
  方程式を検証し、**combo 内全証人の opts が同一** (cross-witness identity)
  であることも確認。充足可能集合は窓実現シグネチャ集合 (R=0 基底セル込み
  1,016) と完全一致。BAD=0。
- **基底**: 定理域で R=0 は (b,m,j,z)=(1,2,0,0) のみ、claim 0 = engine
  基底 (P3c/P3d で検証済み)。

**帰納の完成**: in-domain セルの子は (i) 同線 in-domain 族セル (A/D/B/C,
R−1)、(ii) スライス A ((2,1,j) の A子)、(iii) スライス S ((m,1,0) の B子)
のみで、すべて R−1。P1/P2 (スライス) + シグネチャ決定性 (P3a+クラス代数)
+ 被覆 (P3d) + 基底により、R に関する強帰納で分類 = engine 再帰が
全 (b≥1, m≥max(b,2), j≥0, z≥0) で成立する。

X2 (広域数値照合 331,318 セル) がこの全称主張の独立の経験的裏付けとなる。

## オリジナルとの差異 (独立性の根拠)

| 要素 | 2035z (オリジナル) | 本キット X3 |
|---|---|---|
| 帰納変数 | lex (m+b, j, z) | R 強帰納 |
| 帰納ステップの被覆 | b 非依存ケース表 + 長方形グリッド | シグネチャクラス + 構成的空間走査 |
| 遠方 | 補題 F1 (手証明) | zrel/zstar クランプクラス (クラス代数) |
| スライス則 | 閉包グリッド + engine 交差 | 同一クラス/帰納手法での独立証明 |
| 分類器 | check_cm3.py | x2_diffcheck.py (行プロファイル型・別実装) |

## 限界

- X3 の証明の正当性は (a) シグネチャクラスの定義が claim を捕捉すること
  (P3b)、(b) シフト表のクラス決定性 (P3a・有限変動域の全列挙+深部代表)、
  (c) 構的被覆の完全性 (パラメータ化 m=b+8−2j−2eps−zstar と σ の b 落ち
  (mod 2) に基づく)、に依存する。(c) の充足可能性判定は機械走査による。
- pinned engine (447f639d) セマンティクス内の全称命題。engine blob 自体
  は X1 byte-exact 再実行 + naive 差分 4,372 状態で二重確認したが、
  形式検証ではない。
- 11×11 空盤は管轄外 (UNKNOWN 不変)。

## 再現

```sh
PYTHONPATH=. python3 their-verbatim/check_cm3.py 1 10 24 10 32   # X1 (要 engine.py)
python3 x2_diffcheck.py all                          # X2
python3 naive_engine.py                              # engine 差分
python3 x3_prove.py                                  # X3
```

キット単体で再現確認済み (clean copy で全 9 出力が output/ と byte-exact
一致)。

## エピステミック定型文

11×11 空盤は UNKNOWN 不変。verdicts は消費しない。全 row は
adoption-pending scratch。WIN/LOSS 判定は chain-owner 専権。
check.py / build.py 未実行 (PC 到達不可・scheduled task)。
K3693 は 2035zレーンの定理・本キットは第三者確認 (K item は新設しない)。
