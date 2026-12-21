# E7: 全95分岐hard-neitherセンサスと命題G（K1998/K1999）

第22セッション（高速レーン）の第2成果。e6キット（K1996/K1997）で
全95候補分岐がscoopedになったことを受け、hard/soft内訳
（K1994系E・K1996系E'）を全95分岐で計算し、**all-hard判定基準（命題G）**
を確立・機械検証した。

- 正本の数学的内容（命題G・系H、証明つき）:
  `research/knowledge/items/K1998-hardneither-allhard-criterion-proved.md`
- 計算結果台帳: `research/knowledge/items/K1999-e7-hardneither-census-ledger.md`

## 命題G（K1998で証明）

C が奇数かつ全素因数が ≡ 3 (mod 4)（3を含む）なら、その分岐の全MIXED類は
hard-neither類（実現されれば必ずneither）。特に
**大域neither自由 ⟺ 全MIXED類未実現**。
根拠: ℓ ≡ 3 (mod 4) の決定単位は任意の j でhard（K1994系E）、
ℓ = 3 の決定単位は j ∈ [1, k−1] で常にhard（K1996系E'）、
C 奇数なので2単位は存在しない。よって任意のMIXED類の決定単位はすべてhard。

系H: scooped分岐で **#実現hard-neither類 ≤ #neither軌道 ≤ #MIXED類**
（下界は実現類⟷軌道全単射と系Fによる単射）。

## 主結果（K1999）

1. **hard-neither類 16,646 / MIXED 44,254**（soft 27,608）。
   センサス窓内実現MIXED類 50、うち実現hard-neither 2（pos(89,17)）。
2. **all-hard分岐（完全還元）21個**: 既知3
   （pos(121138,35369) 6/6・pos(1465,2) 36/36・pos(8875105,825266) 36/36）
   + e4-PASS 3（pos(1018,101) 6/6・pos(21865,3074) 36/36・
   neg(33973,17876) 114/114・大域neither自由と「全MIXED未実現」の整合）
   + **新規の非PASS完全還元目標 15**
   （neg(100,89) 36・neg(1109,772) 114・neg(13108,9113) 36・neg(181,116) 36・
   neg(1972,1097) 114・neg(2333,1636) 108・neg(244,197) 216・neg(260,181) 36・
   neg(286117,199172) 114・neg(2992580,1533781) 474・neg(449,388) 36・
   neg(500,337) 36・neg(661,500) 36・neg(932,661) 36・pos(53954,5017) 36）。
3. **pos(89,17) の両側界**: 2 ≤ #neither軌道 ≤ 36（窓内確認neither軌道2本、
   系Hの実例・高速レーン初の正の下界）。
4. **命題Gの同値性（S10b・有限観察）**: 条件を満たす21分岐すべてall-hard
   （違反0）、条件外の偶然all-hard 0件。95候補では all-hard ⟺ 命題G条件。
   （一般の逆命題は主張しない。）
5. **系F直接検査**: hard-neither類のセンサス点4点（pos(89,17)のneither点）
   はすべて cls=neither、0失敗。S8 gap≤80表（13分岐）のhard計数とS10再計算は
   13/13一致。

## 実験構成（scripts/e7_hardneither_census.js）

e6スクリプト（sha256ピン 47d5d373…）に4個のexact-matchパッチを当てた
provenanceスクリプト（make_e7.py）で相対生成。S0〜S9はe6と同一
（出力もbyte-identical部分は同じ）。追加:

- S8: hard-neither計数を s8hard に記録（S10との照合用）。
- S10: 全95分岐のhard/soft内訳 + realizedMixed/realizedHardNeither
  （センサス実現類）+ all-hard検出 + 系F直接検査 + S8照合。
- S10b: 命題Gの条件判定（factorSmall(C): C奇数・全素因数≡3 mod 4）と
  含意検査（条件⟹all-hard・違反bad）・条件外偶然の報告。

決定論的（Date・乱数不使用、BigInt全面、ソート順固定）。
2回実行byte-identical確認済み（run1 == run2、sha256同一）。

## 実行方法

```
node scripts/e7_hardneither_census.js        # output/run1/e7.log
node scripts/e7_hardneither_census.js        # output/run2/e7.log
```

依存: e3/e4/e5キットが相対位置にあること（S0ピン検証で検出）。
実行時間約4秒。

## エピステミック状態

- 命題G・系Hは紙証明（K1998）。95分岐への適用・同値性の逆方向は有限計算
  （K1999）。
- all-hard 21分岐の「大域neither自由 ⟺ 全MIXED類未実現」は還元であり
  大域neither自由の証明ではない（実現判定は長期レーン）。
- 11×11空盤はUNKNOWNのまま（verdicts不消費）。
