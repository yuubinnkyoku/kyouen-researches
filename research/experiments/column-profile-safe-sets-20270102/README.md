# 一様2点/列の安全配置：有界な列プロファイル実験

## 問いと定義

`[0,n-1]^2` で、各列 `x` にちょうど2点 `(x,f(x)),(x,g(x))`（`f(x)<g(x)`）を持つ配置を **uniform-2** と呼ぶ。安全性はrepo標準の `K_n` と同じく、**共円または共線する4点を持たない**ことである。3点共線は禁止しない。したがって判定は4点行列式 `det4=0` の有無であり、round61が別途証明する3点非共線はここで追加条件にしない。

列の多重度により禁止四点組は `2+2`、`2+1+1`、`1+1+1+1` に分かれる（uniform-2では3点以上が同一列になる四点組は作れない）。

- `2+2`: 点の順を `(x,u),(x,v),(z,s),(z,t)` とすると、行基本変形と3次行列式の展開から
  `det4=(z-x)(v-u)(t-s)((u+v)-(s+t))` である。4点が相異なる列の2点対なら最初の3因子は非零なので、列和 `u+v=s+t` と禁止四点組になることは同値である。
- `2+1+1`: 列 `x` の2点 `(x,u),(x,v)`、単点 `(y,w),(z,t)` に対して
  `E=(t-u)(t-v)(y-x)+(z-x)(z-y)(y-x)-(z-x)(w-u)(w-v)` とおくと、同様の展開から `det4=(u-v)E` である。`u≠v` なので `det4=0 ⇔ E=0` である。
- `1+1+1+1`: 既知の積因子分解は使わず、直接 `det4` を計算する。

以上の2つの等式は行0を他の行から引いて展開する一般の代数恒等式である。`scripts/identity_checks.py` はseedを固定した各1,000例で等式そのもの（零か非零かだけでなく値）をrepoの `det4` と比較する回帰検査で、証明の代替ではない。

## 独立SAT検査

`scripts/sat_verify.py` はDFSと別のモデルで同じ有限命題を調べる。各列にpair selectorをちょうど1つ置き、selectorから2点への含意と、各点からそれを含むselectorへの被覆節で「各列ちょうど2点」を表す。直接 `det4` で求めた禁止四点組それぞれを、その4点変数の否定だけからなる1節にする。したがってUNSATはuniform-2安全配置の不存在を意味し、SATなら復号した証人を全四点組で再検証する。

システムPythonのPySATを使う（repoのuv環境には追加していない）。CaDiCaL 1.9.5（`cadical195`）とGlucose 4.2（`glucose42`）は、SAT・UNSATの基本例とseed 20270104の100個のランダム小CNFに対するbrute-force比較を両方通してから使用する。Kissat 4.0.4はcalibration中にnative crashしたため除外し、その結果は証拠に使わない。`sat_results.json` は `complete=true`、全ケースのDFS一致、CNFのSHA-256を記録し、途中経過やtimeoutのファイルを成功とみなさない。

存在DFSはこれらの式を**使わず**、直接 `det4` で生成した禁止四点組だけからpruning表を作る。安全集合の部分集合は安全なので、割当済み列だけで禁止四点組が完成した枝を刈っても完全性は失われない。式と直接行列式は全数censusで別々に照合する。

## 事前登録した計算範囲と判定規則

1. **Census（実行済み）**: `n=4,5` について、列ごとの順序を同一視した2点選び `C(n,2)` の全積を列挙する。それぞれ `6^4=1,296`、`10^5=100,000` 配置。全配置で、直接 `det4` による禁止四点組数と上記の式による `2+2`・`2+1+1` 数をレベル別に一致させる。`1+1+1+1` は両経路とも直接 `det4` を使う。不一致が1でもあれば結論を止める。
2. **存在DFS（n=4,5,6は実行済み）**: `n=4..6` はcapなしで全枝を調べ、safe配置数をcensus/K0029と照合する。
3. **事前登録cap（以下のn=7,8,9を実行する前に固定）**:
   - `n=7,8`: node cap **100,000,000**、time cap **各60秒**、`stop_after_first=false`。
   - `n=9`: node cap **100,000,000**、time cap **60秒**、`stop_after_first=true`（証人を1つ見つけたら停止）。
   cap到達で証人がない場合は **INDET** であり、uniform-2安全配置が存在しない証明ではない。証人が見つかった場合は存在のみが確定し、全数や最大性は主張しない。数値を見てcapやansatzを後から調整しない。
4. 証人は別実装のPythonからrepoの `round25_forced_verify.py:det4` で全四点組を再計算して初めて受理する。負の結論は `completed=true` かつ `safe_configs=0` の場合だけに限定する。

## 既存記録との交差チェック

- `n=4,5,6` は `K_4=7`、`K_5=9`、`K_6=11<2n` なので、uniform-2安全配置が存在すれば既知値と矛盾する。
- `n=7` には `K_7=14=2n` の証人が存在するが、`research/experiments/n7-all-maximal-20261221/` の完全列挙は14石極大安全配置が2 D4軌道・16配置だけと報告する。`output/rho_n7_k14.json` の2代表をrow-major `cell=x+n*y` で復号し、D4像と転置も含めて列 counts を独立に調べる。uniform-2がどこにもなければ、これは「`K_7=14` だからuniform-2も存在する」という類推を finite に否定する。既存catalog自体の完全性はこの実験で再証明せず、出典のtrust boundaryを明記する。
- `n=9` のW9（`round55_eighteen_verified.json`）は列 counts が `[3,2,2,1,1,2,2,3,2]` でuniform-2ではない。W9だけから他の18石証人まで否定しない。

## 結果

| n | 配置数/枝 | safe | 最小禁止四点組 | 直接det4と式の不一致 |
|---|---:|---:|---:|---:|
| 4 census | 1,296 | 0 | 2（12配置） | 0 |
| 5 census | 100,000 | 0 | 1（2配置） | 0 |
| 4 DFS | 318 pair trials | 0 | — | — |
| 5 DFS | 3,390 pair trials | 0 | — | — |
| 6 DFS | 34,800 pair trials | 0 | — | — |
| 7 DFS | 324,492 pair trials | 0 | — | — |
| 8 DFS | 2,881,396 pair trials | 0 | — | — |
| 9 DFS | 26,943,228 pair trials | 0 | — | — |

DFSは `n=4..9` のすべてで `completed=true`、`safe_configs=0` であり、事前登録したnode/time capには達していない。したがって **n=4..9のいずれでも、各列ちょうど2点の安全な2n点配置は存在しない**。特に `K_7=14` と、18石安全証人が存在する `n=9` では、安全な2n点配置はすべて混合した列プロファイルを持たなければならない。盤の転置により、行がすべて2点である配置も同じく存在しない。`K_n` の値自体は変えず、n≥10・他の列プロファイル・無限族へは拡張しない。

`n=5` の2個の最小配置はいずれもレベル別に `(2+2, 2+1+1, 1+1+1+1)=(0,0,1)` である。また `2+2=0` かつ `2+1+1=0` を同時に満たす配置はちょうど2個で、残る禁止四点組はいずれも1個だけ `1+1+1+1` である。これはdelegateのad-hoc報告をrepo内で再現した有限事実であり、無限族や係数2の構成を意味しない。

`n=4` の最小値2の12配置のレベル内訳は `(0,0,2)` が4、`(0,1,1)` が4、`(1,1,0)` が4で、`n=5` と同じ単一残差パターンには還元できない。

## 独立検証と信頼境界

- `output/verification.json`: **103,345 checks、mismatches 0、all_pass=true**。repoの `round25_forced_verify.py:det4` を使うPython実装が、n=4,5の全censusとn=4..7のDFSを節数・safe数・証人まで一致させた。n=8,9のgeometry tableも一致する。
- `output/reproduction.json`: 全8個のC++ JSONを別のtemporary directoryで再生成し、`elapsed_seconds` だけを除いたcanonical JSONが **8/8一致**した。数理フィールドの比較であり、SATやPython検証をこの検査に含めていない。
- Pythonでn=9までDFSを再走する試行は、検証用の外部timeout 300秒に達した（exit 124）。これは数学的な反例や不定結果ではなく、n=8,9の独立検査をSATへ切り替えた理由である。上記の103,345 checksに、timeoutした走行を成功として含めていない。
- `output/identity_checks.json`: 2つの代数恒等式について計 **2,000個の厳密な値比較** が全て一致した。
- `output/sat_results.json`: `complete=true` で、CaDiCaLとGlucoseの **12/12ケースがUNSAT**、全てDFSと一致した。n=9は405変数・35,560節で、CNF SHA-256は `8531fb8ec0ee8b3a8c3512d04f3468af5193d389a8b99cc6bd05540155586332` である。両backendとも事前calibrationは100/100のランダム小CNFを含む全問通過した。
- n=7 catalogの2代表から展開した16個のD4配置は、全て安全かつ極大で、uniform-2は0個だった。catalog自体の完全性は出典の既存記録に依存し、ここで再証明したものではない。一方、uniform-2不存在自体は上記のDFSと2つのSAT検査で独立に支持される。
- W9は全 `C(18,4)=3,060` 組の `det4` が非零で、列 counts `[3,2,2,1,1,2,2,3,2]` を再確認した。W9単独から他の証人を否定したのではなく、uniform-2全枝のDFS/SATが別途否定している。

次の有限discriminatorはn=10だが、今回は事前登録外なので実行していない。

## 再現

repo rootで：

```bash
Exp=research/experiments/column-profile-safe-sets-20270102
g++ -O3 -std=c++17 -Wall -Wextra -Werror "$Exp/scripts/column_profile.cpp" -o /tmp/column_profile
/tmp/column_profile census 4 > "$Exp/output/census_n4.json"
/tmp/column_profile census 5 > "$Exp/output/census_n5.json"
for n in 4 5 6; do /tmp/column_profile dfs "$n" 0 0 0 > "$Exp/output/dfs_n${n}.json"; done
# 事前登録cap:
for n in 7 8; do /tmp/column_profile dfs "$n" 100000000 60 0 > "$Exp/output/dfs_n${n}.json"; done
/tmp/column_profile dfs 9 100000000 60 1 > "$Exp/output/dfs_n9.json"
BINARY_WIN=$(cygpath -w /tmp/column_profile)
python "$Exp/scripts/reproduce.py" --binary "$BINARY_WIN"
python "$Exp/scripts/sat_verify.py"  # system Python + PySAT
python "$Exp/scripts/identity_checks.py"
python "$Exp/scripts/verify.py" --max-independent-dfs 7
```

SAT検査はシステムPythonとPySAT 1.9.dev27を使う。`verify.py` の `--max-independent-dfs 9` はこの環境で300秒を超えるため、公開した再現手順ではn=7までのPython replayと全nのSAT検査を組み合わせる。
