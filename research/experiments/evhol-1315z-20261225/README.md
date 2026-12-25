# evhol-1315z-20261225

K3264-evhol の検証キット。偶ホロモーフ G = Hol(C_N) ∩ A_N の R 上軌道構造の完全決定（K3262 open #3「1+p^jZ ⊆ E_{p^k} の軌道論的な意味」の解決）: N 奇では R(G) = R(Hol)・#full 不変・sf-被覆軌道のちょうど 2 分裂・im μ^G = im μ^{Hol} ∩ E_N・#orbits と ratio の閉形式。

## 構成

- `scripts/evhol_verify.py` — 検証器（stdlib のみ・決定的・約 2.6 秒・5 checks）。
- `outputs/evhol_verify.json` — 機械可読結果。
- `outputs/evhol_verify.log` — 人間可読ログ（末尾行 ALL PASS）。

## 内容

1. census_evenhol: N = 奇 3..49 ∪ {63, 75, 81, 125} の完全センサス（R 集合一致・#full・THM-COUNT・軌道数・ratio・分裂規則・im μ 簿記）。
2. pk_anchors: N = 27（5 軌道 [1,1,1,3,3]・ratio 18）・N = 125（5 軌道 [1,2,2,10,10]・ratio 50）・N = 81（平方: G = Hol）。
3. composite_split: N = 675 = 27·25 の類空間ルート（sf-被覆 4 タイプが 2 分裂し #orbits = 10）。
4. even_n: N = 2..20 偶で R(G) = ∅。
5. k326x_regression: E_N・Hol(C_9)/Hol(C_25)/Hol(C_27) の K3260/K3261/K3262 出版値との回帰。

## 実行

```bash
python3 scripts/evhol_verify.py
```

stdout が log としてそのまま保存される（elapsed なし・別 cwd 再実行で log・JSON とも byte-identical）。
