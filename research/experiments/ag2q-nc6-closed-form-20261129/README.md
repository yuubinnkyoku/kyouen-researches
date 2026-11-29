# K1432: NC_6(q) 閉形式 (円錐非包含6-cap・全素数冪)

publish-then-execute。宣言: `research/log/2026-11-29-ag2q-nc6-closed-form-K1432-declaration.md` (commit 609d58ea, HEAD pin 3790bd1e)。

## 主張

**NC_6(q) = q²(q³−1)C(q+1,5)(q²−9q+21)(q²−5q+10)/[6(q²+q+1)] − [N_0C(q+1,6)+N_1C(q,6)+N_2C(q−1,6)]** (N_0=q³(q−1)²/2, N_1=q²(q²−1), N_2=q³(q²−1)/2)。K1429 resume (b)・K1430 completion resume (b) の閉形式候補を閉鎖。

- 較正: q=4:48・q=5:0・q=7:263,424・q=8:2,878,848・q=9:20,030,976 (全出版全数値と零逸脱)。
- 新規値: NC_6(11)=436,993,920・NC_6(13)=4,937,028,096・NC_6(16)=89,130,961,920・NC_6(25)=3.35478e13。
- 新補題L1: 6-cap を含む円錐は非退化かつ一意 (退化は3点共線を強制、Bézoutで一意性)。

## ファイル

- `nc6_closed_form.py` 主実装 (3 checks: 較正・新規値・整除性sweep q≤64)。`out/nc6_closed_form.json`
- `verify_nc6_independent.py` 独立検証器 (5 checks: 円錐力ず全列挙 q=4..9・AG(2,7) DFS 460,992・PG(2,7) DFS 1,094,856・NC_6(7) 完全独立再導出)。`out/verify_nc6_independent.json`
- `verify_stab_independent.py`: K1431 kit からの copy (GFx クラスをverify_nc6_independent.pyが再利用)
- `fresh_run.sh`・`DECLARATION.md`・`PROOF.md`・`MANIFEST.json`

## 再現

```sh
./fresh_run.sh   # 約60〜90秒
```

決定的。2回実行で out/*.json byte-identical。

## ステータス

宣言からの偏差ゼロ。開発バグ2件 (検証器) は PROOF.md に開示。11×11空盤ほかは全時点 UNKNOWN・verdict不消費。
