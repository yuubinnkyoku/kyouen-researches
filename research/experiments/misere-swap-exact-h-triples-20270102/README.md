# swap則部品の3成分直和における正確な `h=F` の有限検査

## 事前登録（計算実行前）

登録日: 2027-01-02（UTC）。この節、script、判定規則を固定してpushしてから、主計算もsmoke計算も実行する。

### 問い

K0319は、各部品と全後続局面がswap則 `h=tau(g)` を満たすとき、直和の **P/N** を通常Grundy値から判定する。K8479は固定した169例外型について補助値そのものの等式 `h=F` を証明し、K8504は `v<=4` の全安全局面の順序なし **2成分** 657,231組で同じ等式を有限検査した。

ここでは成分数を2から3へ進める一方、計算量を有限に保つため対象を `v<=3` へ絞る。

> 任意の3成分（各成分は `v<=3` の任意の安全局面）について、K8479/K8504と同じ `F` が直和の補助値 `h` に一致するか。

P/Nが一致しても `h` の値が一致するとは限らないため、両者を別々に記録する。これはK0319の再検査ではなく、正確な値の公式について成分数方向の境界を調べる有限計算である。

### 定義

- 安全族は空集合を含み下方閉で、根では全頂点が合法（singletonがすべて安全）。合法手は安全な頂点を1個追加すること。
- 成分の通常値 `g`、補助値 `h` は終端 `(0,1)`、非終端はそれぞれの子の値のmex。
- `tau(0)=1`、`tau(1)=0`、`tau(t)=t (t>=2)`。
- 3成分について `X=g1 xor g2 xor g3`、`big` は `g>=2` の成分の有無、`hasA` は `(g,h)=(0,0)` の成分の有無。
- `F = X (big or hasA)`、それ以外は `F=tau(X)`。空直和は `X=0`、`big=hasA=false` で `F=h=1`。
- この `v<=3` domainでは全成分で `h=tau(g)` と `hasA=false` をassertする。K0319のP/N予測は、`big` なら `X=0` がP、そうでなければ `X=1` がP。

### 列挙と順序

1. `v=1,2,3` それぞれについて、安全族をbitsetsで全列挙し、空集合・全singleton・下方閉性でfilterする。族数は既知の `1, 2, 9` と一致することをassertする。
2. 各族の全安全局面を成分とする。異なる `v` やlabeled familyも重複除去せず保持する。成分数は **61** とassertする。
3. 成分は `(v,safe_mask,state)` の昇順に並べ、`i<=j<=k` の順序なし三つ組をlexicographic順ですべて検査する。組数は `C(63,3)=` **39,711** とassertする。
4. 各成分で `h=tau(g)` をassertする。単成分と空直和もoracleのsanity checkとして検査する。
5. 各成分 `c` について、開始state以上の安全な上位stateの個数を `r_c` とする。下方閉性により、DPはこれらのupper setの直積だけを訪問する。公開済みK8504の `components.bin` を `v<=3` へfilterした事前calibrationでは、`r_c` の分布は `{1:23, 2:18, 3:7, 4:5, 5:3, 6:3, 7:1, 8:1}` で、`S1=148`、`S2=534`、`S3=2554` である。したがって順序なし三つ組の訪問状態総和 `(S1^3 + 3*S1*S2 + 2*S3)/6` は **580,666** となる。主計算とverifierの両方で、完全列挙時のDP状態総数がこの値と一致することをassertする。同じ計算法をK8504の全2成分へ適用すると `(3550^2+19166)/2=6,310,833` で公開済み実測値と一致することも、計算前に確認した。これは `h` の計算結果を使わない事前の組み合わせcalibrationである。

### 硬い上限

主計算と独立verifierにそれぞれ次を適用する。

- 成分: 100個
- 三つ組: 50,000組
- 直和DPで新たに計算する状態: 合計250,000,000状態
- wall time: 300秒

主計算では成分・三つ組の上限を対応するcount calibrationより先に判定し、いずれかを超えた場合は `INCONCLUSIVE` として終了コード2を返す。verifierではDP状態数・wall timeの上限超過を終了コード2の `INCONCLUSIVE` とし、成分・三つ組record数の上限超過とcalibration不一致はverification failure（終了コード1）として報告する。負の結論も全数完了の主張もしない。主計算で上限内に全三つ組を完了した場合だけ `complete=true` とする。1三つ組のboxは最大 `2^9=512` 状態で、単純な最悪積は20,332,032状態である。

### 事前登録した判定規則

- **`h!=F` を1件でも検出:** `v<=3` のswap則部品の3成分直和へ正確な値の公式を一般化することは反証される。K8479の固定169型の証明やK8504の2成分の有限結果 itself は反証されない。最初の20件を具体witnessとして保存し、上限内で全三つ組を数え終えてから主計算は終了コード1を返す。
- **P/N予測との不一致:** 値の不一致とは別集計する。1件でもあれば主計算は終了コード3で止め、列挙・合法手・oracleのmodeling auditを先に行い、K0319を反証したとは即断しない。列挙・calibration・oracleのmodel errorも同じ終了コード3を使う。
- **`h!=F` もP/N不一致も0で全三つ組完了:** 「`v<=3` の全labeled family・全安全局面の順序なし3成分39,711組における有限の完全corroboration」とだけ記録する。4成分以上、`v>=4`、任意ゲームへの証明にはしない。
- **上限到達:** `INCONCLUSIVE` で終了コード2を優先するが、それまでに検出したvalue/P-N不一致数とwitnessもsummaryへ保存し、反例候補の監査を省略しない。部分列挙を無不一致・成功・完全corroborationとは記録しない。

### 実装と独立検査

- 主計算: C++17。成分と三つ組を固定順で列挙し、三つ組ごとの直接DPで `h` を計算する。`output/components.bin` と `output/triple_values.bin` を保存する。
- 独立検査: Python。候補の最小禁止辺のantichainから安全族を再構成する別経路で全成分を照合し、全三つ組の順序・`F`・P/N・分布を再計算する。標本ではなく **全39,711組について別実装の直接DPで `h` を再計算する**。同じ300秒/250M状態の上限を超えた場合はverifierも終了コード2の `INCONCLUSIVE` とする。
- binary形式はlittle-endianで、成分6 bytes `(v:u8,safe_mask:u16,state:u8,g:u8,h:u8)`、三つ組8 bytes `(i:u16,j:u16,k:u16,h:u8,F:u8)`。Pythonが全recordの順序と件数を検査し、SHA-256を `verification.json` に記録する。
- `summary.json`、`verification.json`、`run_metadata.json` はLF bytesを明示して書き、既存の `*.json text eol=lf` と整合させる。実行時間はdeterministic summary/reportから `run_metadata.json` へ分離する。主計算とverifierは開始時に旧 `verification.json` を削除し、主計算は旧metadataも削除する。

主計算の起動引数は `triples_exact OUTPUT_DIR` で、公開用には `research/experiments/misere-swap-exact-h-triples-20270102/output` を渡す。`verify_triples.py` は自身の位置から同じexperimentの `output/` を読み、`verification.json` をそこへ書く。verifierの安全族再構成・calibrationのmodel errorは終了コード1とし、旧reportを削除した後のreportなしも失敗として扱う。

## 結果

preregistrationはcommit `440cc9b559b7cd24eb3dcf3797f7eae9549c3c69` で計算前にpush済みである。主計算は終了コード0、`complete=true`、`status=no_mismatch` だった。

- 族数: `1 / 2 / 9`（`v=1,2,3`）。成分数: **61**。
- 順序なし三つ組: **39,711組**。DP訪問状態: **580,666** で、事前calibrationの `expected_sum_states` と一致した。
- 正確な値の不一致 `h!=F`: **0**。K0319のP/N予測との不一致: **0**。
- 主計算の記録上の実行時間は0.0450089秒だった（性能主張ではなくrun metadata）。

独立Python verifierも終了コード0、`all_pass=true` だった。**158,868 checks** で、全成分・全三つ組の順序・`F`・P/N・分布を照合し、標本ではなく **全39,711組** を別DPで再計算した。`dp_recomputations=39711`、`dp_states=580666`、`primary_sum_states=580666`、DP不一致0である。

全三つ組の `h` と `F` の分布はともに `{0: 17232, 1: 17336, 2: 2632, 3: 2511}` で、P **17,232**・N **22,479** だった。`big or hasA` branchは **5,491**、`tau` branchは **34,220**、`hasA` は **0件** である。したがって、このdomainでは `hasA` clauseは未試験であり、結果の主張に含めない。

deterministic artifactのSHA-256:

- `components.bin`: `de4c8d09beb7987e7d2d14aebda1e28176c990b1b25b22956edcf35e3606927d`
- `triple_values.bin`: `968e7ccb2bf7cf462208f92cfaa6391b963100889fbde6a29c167595da2c3c41`
- `summary.json`: `bff79374b7bda0c56c8e53819f87638676aa11899a4f0902b13272f2d19e2f3d`
- `verification.json`: `3401420eb43fb8294c8f68594182168ff54b8e148c979801bf940a7b5cbfa293`

2回の独立したfresh reproductionでも、上の4ファイルはrepoおよび相互にbyte-identicalだった。`run_metadata.json` だけが実行ごとに異なり、2回の記録は0.04474秒と0.0494948秒だった。JSONはLF bytesを明示しているが、異OSでの再現は未試験である。

tempでのmutation controlsも事前登録した経路を確認した。三つ組record 0の `h` byte（offset 6）の反転はverifier終了1、主計算の `MAX_SUM_STATES=1` は終了2で部分count/witnessを保持し旧reportを削除、verifierの状態capは終了2の `INCONCLUSIVE`、`EXPECTED_SUM_STATES=1` の意図的な不一致は終了3でobserved 580,666・expected 1・39,711組をsummaryに記録した。

これは事前登録どおり、**`v<=3` の全labeled family・全安全局面の順序なし3成分39,711組における有限の完全corroboration** である。4成分以上・`v>=4`・任意のhereditary placement gameへの一般定理ではない。既存の2×6一石witness `(g,h)=(3,0)` が示す、swap則を満たさない盤まで含めた一般化への反例も上書きしない。

### Verifier semanticsの補足（2027-01-02）

現行の `verify_triples.py` の `all_pass` はartifactとsummaryの整合性を報告するもので、仮想的な `status=value_mismatch` のrunをそれだけで反例として終了1にする設計ではない。内部整合した `value_mismatch` runでは `all_pass=true`・終了0になり得る。反例runでは、主計算の終了1/3と `summary.status` をauthoritative signalとする。

公開runは主計算終了0、`status=no_mismatch`、value/P-N不一致0であり、全recordの `stored_f==expected_f` と全39,711組の独立DPも検査されている。したがって記録された有限結果に影響はない。この補足はscript・artifact・hash・結論を変更しない。

### 再現

repo rootで次を実行する。主計算の終了コード0は `no_mismatch` を意味し、`run_metadata.json` の実行時間だけが更新される。

```bash
set -e
Exp=research/experiments/misere-swap-exact-h-triples-20270102
tmp=$(mktemp -d)
g++ -O3 -std=c++17 -Wall -Wextra -Werror \
  "$Exp/scripts/triples_exact.cpp" -o "$tmp/triples_exact"
"$tmp/triples_exact" "$Exp/output"
python "$Exp/scripts/verify_triples.py"
rm -rf "$tmp"
```
