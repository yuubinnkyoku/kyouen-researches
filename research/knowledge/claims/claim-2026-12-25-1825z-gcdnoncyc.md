# claim 2026-12-25 1825z: gcdnoncyc

- **status: CLOSED**
- session: 2026-12-25 1825z fastlane（第4課題・hnfull CLOSE 後に着手）
- lane: emxen cyclic 分類の完成（K3263 主 open「m,n ≥ 3 ∧ gcd > 1 ⟹ 非 cyclic」全称予想・K3254/K3255/K3253/K3258 から移管された open・K3276 予定）

## claim

Aut 分類の完成（K3258 THM-ODD-CLASS・K3273 AUT4N-COMPLETE・K3274
BOTHEVEN-AUT・K3255 SQAUT/SQ-NOCYC・K3253 GRID-CLASS）を組み合わせ、
「m,n ≥ 3 ∧ gcd(m,n) > 1 ⟹ E_m×E_n 非 cyclic」を全称証明として出版する:

1. **THM-GCD-NONCYC（全称・アセンブリ証明）**: 場合分け
   (i) m = n: K3255 SQ-NOCYC（m ≠ 4）・K3254 E44-NOCYC（m=4）。
   (ii) min = 4 < max: gcd>1 ⟹ max 側偶 n ≥ 6 ⟹ K3273 COR-NO4N。
   (iii) それ以外（min ≥ 3・m ≠ n・min ≠ 4）: 転置で正規化し
   Aut = S_m×S_n（K3258 m 奇 / K3274 両偶 ≥ 6）⟹ K3253 GRID-CLASS
   ⟹ gcd>1 なら非 cyclic。
2. **COR-CYC-CLASS**: K3225（gcd=1 ⟹ cyclic）と合わせ
   **E_m×E_n（m,n ≥ 3）は cyclic ⟺ gcd(m,n) = 1**。
3. **COR-SINGLE-UNIV**: gcd(m,n) = 1 なら full cycle は単一共役類で
   #full = |Aut|/(mn)（K3260 COR-GRID + K3275 COR-SINGLE-CLASS +
   APP-LEAK (3,4)/(5,4) + 転置双対のアセンブリ）。
   ⟹ full-cycle 構造の完全決定: gcd=1 は単一類・#full = |Aut|/N・
   gcd>1 は #full = 0。
4. 検証: アセンブリ表の完全被覆（m,n ≤ 12 全ペアのカテゴリ割当・
   判定の gcd 規則一致）・GRID-CYC 再検・SQ-NOCYC アンカー・
   AGL(4,2) 回帰・cyclic 計数回帰・K3265 36 ケース整合・published 回帰。

並走注意: 反映前に最新 main を取り直す。1725z emxen-dim25-heavy とは
無衝突。11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py は
repo checkout なし運用の慣例開示。

## 結果（CLOSE 時点）

完了（2026-12-25 1825z task 4）。

- **出版コミット**: 7203cbaf720ff05004bd07bac12d7f43b001f34a（main・12 ファイル・fetch-back 12/12 blob SHA 照合一致）
- **判定**:
  - THM-GCD-NONCYC（全称・アセンブリ証明）: m,n ≥ 3 ∧ gcd>1 ⟹ E_m×E_n 非 cyclic。**K3263 主 open 解決**。
  - COR-CYC-CLASS: cyclic ⟺ gcd=1（K3225 と合わせ）。E_m×E_n（m,n ≥ 3）の cyclic 分類が完全決定。
  - COR-SINGLE-UNIV: gcd=1 ⟹ 単一共役類・#full = |Aut|/(mn)。K3258 の観測が一般則に。full-cycle 構造の完全決定（gcd>1 は #full=0）。
- **検証**: verify_gcdnoncyc.py 7/7 ALL PASS（決定的・約 8.6 秒・別 cwd 再実行で log byte-identical）。K3265 掃引領域 36 ケース独立再現・K3255 m=5 位数ヒストグラム完全一致・AGL(4,2) 322560 元再計算を含む。
- **K 項目**: K3276 新規 + K3263（主 open 閉鎖・body/epistemic 更新）+ K3254/K3255/K3253/K3258（移管 open 閉鎖・relation 追加）。
- **残 open**: CYC-OBS/DIM-OBS の独立 Aut-free ルート一般化（分類には不要・独立証明としての価値）・m ≤ 2 境界の統合分類・11×11 枝刈り接続。claim 自体の残 open なし。
