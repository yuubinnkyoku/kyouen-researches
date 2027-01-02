# 169例外型のmisère直和：再帰behaviorによる有限商帰納法

## 結論

`game_structure_20261003_complexes.json` の `censuses[5].exception_isomorphism_classes` にある
169個の6頂点 placement game について、**それぞれの任意の安全局面を成分とする任意有限
disjunctive sum**（空直和を含む）で、次の公式が成り立つ。

各成分の通常Grundy値を `g`、misère補助値を `h`（終端1、その他は子の `h` のmex）とし、

- `X` = 成分の `g` のxor、
- `big` = `g >= 2` の成分が存在、
- `hasA` = `(g,h)=(0,0)` の成分（この169型では根のみ）が存在、

とするとき、

```text
F = X                 (big または hasA)
F = tau(X)            (それ以外)
tau(0)=1, tau(1)=0, tau(2)=2, tau(3)=3
```

に対して `h=F` である。`h=0` がmisère P、`h>0` がNである。

したがって、空でない根だけの有限直和では `X=0`、`big=false`、`hasA=true` より `h=F=0` で、
すべてmisère Pである。これがK8448の命題である。空直和は `hasA=false`、`big=false`、`X=0` で
`F=tau(0)=1` となり、終端の `h=1` と一致する。

適用範囲は、このsource hashの169型とその安全局面だけである。他のゲーム・他の盤・任意の
placement gameへは拡張しない。

## 1. 成分表と再帰behavior

入力は `research/experiments/game-structure/output/game_structure_20261003_complexes.json`、
SHA-256 `0f80e0af49da7f2fba3792e8a3109fce0f89bf4ff80f0c1dc047262bec19c47e`。
全169クラスで `minimal_forbidden` から安全族を再構成して `safe_mask` と一致させ、下方閉性も検査する。

全4,775安全局面の `(g,h)` は次の5種だけである。

| signature | 個数 |
|---|---:|
| A = (0,0) | 169（全て根、非根0） |
| B = (0,1) | 1,597 |
| C = (1,0) | 1,650 |
| D = (2,2) | 936 |
| E = (3,3) | 423 |

signatureと子のsignature集合だけ見た7 flavorsでは、子の再帰behaviorまで一意に定まらない。
そこで証明では、再帰構造まで固定するより細かい15 behaviorを採用する。これはrefinementであり、
7 flavorでは `F` の商が閉じないと主張するものではない。各安全局面 `s` に

```text
B(s) = (g(s), h(s), frozenset(B(t) : t は s の合法子))
```

という再帰behaviorを割り当てる。全4,775局面で distinct な behavior は **15型** である。
決定的なID・depth・具体witness・子IDは `output/behavior_table.json` に記録する。
現行tableのSHA-256は
`94f265932b2966bec98aa1d7c5b7103b41e634dd559b270267074a693e5ef8ba`。

| ID | `(g,h)` | depth | 子ID |
|---:|---|---:|---|
| 0 | (0,0) | 3 | 10 |
| 1 | (0,0) | 4 | 10,11,12,14 |
| 2 | (0,0) | 4 | 10,12 |
| 3 | (0,0) | 4 | 10,12,13,14 |
| 4 | (0,0) | 4 | 10,12,14 |
| 5 | (0,0) | 4 | 10,13,14 |
| 6 | (0,0) | 4 | 10,14 |
| 7 | (0,1) | 0 | なし（終端） |
| 8 | (0,1) | 2 | 9 |
| 9 | (1,0) | 1 | 7 |
| 10 | (2,2) | 2 | 7,9 |
| 11 | (2,2) | 3 | 8,9 |
| 12 | (3,3) | 3 | 7,8,9,10 |
| 13 | (3,3) | 3 | 7,9,10 |
| 14 | (3,3) | 3 | 8,9,10 |

ID 0–6 がA、ID 10–14 が `g>=2` のBIG、ID 7–9 がOTHERである。Aへ戻る子はない。
全ての子で `depth(child) < depth(parent)` が成り立つ。証明が使うのはこの厳密な順序だけで、
depthの絶対値そのものはwell-foundednessに影響しない。各行の `position_count` の合計は4,775である。

同じbehaviorを持つ局面は、子のbehavior集合が完全に一致する。子の重複はmexでは無視できるので、
直和の `h` は成分behaviorのmultisetだけで定まる。これは残り手数に関する帰納法で示す。

## 2. 有限商と4つの証明義務

A(7型)、BIG(5型)、OTHER(3型)に分け、次の局所contextを全部列挙する。

1. **Coverage（被覆）**。
   AとBIGについては、存在するbehavior IDの部分集合を列挙する。部分集合がsingletonのときは、
   そのgroupの成分がちょうど1個の場合と、同じbehaviorが2個以上の場合を分ける。
   これでA 135通り・BIG 37通り・OTHER 8通りのpresence配置を得る。
   groupのpresenceは、「除去した成分がそのgroupの唯一のコピーだった場合だけ」変わる。
   任意個数のbehavior multisetはこのいずれかへ写る。
2. **Xor parityの完全性**。
   singletonでちょうど1個のbehaviorは `g` を固定で寄与する。他の存在するbehaviorは
   奇数・偶数個の両方を選べるので、`g != 0` ならoptionalなxor生成元として寄与する。
   `g=0` のbehaviorは個数を変えても `X` を変えない。
   singletonで2個以上の場合は2個/3個、複数型が存在する場合は各1個/2個、OTHERは1個/2個を
   選べる。これのxor closureが可能な `X` を尽くす。逆に、全てのcontextと `X` に具体的な
   成分数witnessを構成し、実現可能性も機械検査する。
3. **Transition setの完全一致とcontext-key lemma**。
   各contextと可能な `X` について、全てのbehavior遷移後の `F` の集合 `S_enum` を作る。
   Parent behavior `b` を子 `c` へ置換するとき、
   `X' = X xor g(b) xor g(c)` で、`hasA`・`big` は上のpresence規則と子のflagで更新する。
   したがって `S_enum` は、選んだwitnessの個数ではなく、context key
   （存在するID集合・singleton flags・`X`）だけに依存する。同じkeyの任意の `P` でも
   直接計算した子の `F` 集合 `S_real(P)` はこれと一致する。なぜなら、子のbehavior multisetは
   成分behaviorだけで定まり、`X'` とflagsの更新も上のkeyだけで決まるからである。
   これを機械検査するため、各contextに最小個数のwitnessと、fixed singleton以外の
   全成分個数に2を加えた第2のwitnessを構成し、両方についてkey・現在値 `F`・子 `F` 集合を比較する。
   個数に2を加えてもpresence・singleton flags・xor parityは変わらない。
4. **Well-foundednessと終端**。
   全ての遷移で残りdepthが厳密に減るので、総残りdepthに関する強帰納法が使える。
   子を持たないlocal contextは、空直和と、成分が全て終端behavior ID 7の場合の2contextだけで、
   どちらも `F=h=1` である。ID 7は子を持たないので、その個数はlocal contextから観察されず、
   任意個の終端成分を1つの代表contextで扱える。

## 3. 帰納法の閉じ方

子全てで `h=F` が成り立つと仮定する。Coverageとtransition setの完全一致により、

```text
h(P) = mex{h(Q) : Q は P の子}
     = mex{F(Q) : Q は P の子}             （帰納法の仮定）
     = mex(S_real(P))
     = mex(S_enum(ctx(P)))                 （context-key lemma）
     = F(P)                                （有限context検査）
```

となる。終端は上で直接確認する。したがって総残りdepthに関する強帰納法により、任意成分数の
任意安全局面の有限直和で `h=F` が証明される。これは有限個の盤面を調べた観測ではなく、
有限behavior表と有限context被覆による全称証明である。

## 4. 機械検査の結果

### 有限商証明書

`scripts/verify_quotient.py` は `output/behavior_table.json` だけから次を再計算する。

- A/BIG/OTHERのconfiguration数 = **135 / 37 / 8**。
- 実現可能なlocal context = **132,840**、帰納法の等式の不一致 = **0**。
- 全132,840 contextへの明示witness = **132,840**。さらに各contextについて、
  個数を変えた第2witness = **132,840** を検査する。
- 両方のwitnessについて、context不一致・現在値不一致・子 `F` 集合不一致 = **全て0**。
- behavior別 `position_count` の合計 = **4,775**、終端以外の `g`・`h` が子のmexと一致し、
  `is_a` が `(g,h)=(0,0)` と同値であることもassertする。
- 終端local context = **2**、深さの厳密減少とAへ戻る子の不在もassertする。

結果は `output/quotient_verification.json`（`all_pass=true`）。

### 独立なabstract DP（有限の補強証拠）

`scripts/abstract_dp.cpp` はquotient列挙とは別に、behavior multiset上の実際の `h` を
残りdepth順DPで計算し、`F` と比較する。size 1–10の全multisetで次を確認した。

```text
k=1      15
k=2     120
k=3     680
k=4   3,060
k=5  11,628
k=6  38,760
k=7 116,280
k=8 319,770
k=9 817,190
k=10 1,961,256
```

合計 **3,268,759 states、不一致0**。生出力は `output/abstract_dp.txt`、
事前登録した個数との照合は `output/abstract_verification.json`（`all_pass=true`）。
`verify_quotient.py` は審査済みtableのraw/LF SHA-256を `all_pass` にpinする。
`verify_abstract_dp.py` は未知の出力行を拒否し、LF canonical SHA-256を必須、raw SHA-256を
審査済みのCRLF/LFのいずれかにpinする。reportには両方のhashを記録し、WindowsのCRLF出力もそのまま保存する。
これは証明の補強であり、証明本体は上の有限商帰納法である。

## 5. 再現

repo rootで次を実行する。

```bash
set -e
Exp=research/experiments/misere-exception-signature-quotient-20270101
python "$Exp/scripts/build_behavior_table.py"
python "$Exp/scripts/verify_quotient.py"

tmp=$(mktemp -d)
tmp_win=$tmp
if command -v cygpath >/dev/null 2>&1; then tmp_win=$(cygpath -w "$tmp"); fi
python "$Exp/scripts/emit_abstract_header.py" \
  "$Exp/output/behavior_table.json" "$tmp_win/abstract_behaviors.hpp"
g++ -O3 -std=c++17 -Wall -Wextra -Werror -I"$tmp_win" \
  "$Exp/scripts/abstract_dp.cpp" -o "$tmp_win/abstract_dp.exe"
"$tmp/abstract_dp.exe" > "$Exp/output/abstract_dp.txt"
python "$Exp/scripts/verify_abstract_dp.py"
rm -rf "$tmp"
```

`build_behavior_table.py` はLFバイト列を明示して書き、再生成時も同じtable hashになる。
`cygpath` があるGit Bash/MSYS2では、g++へ渡すinclude/output引数をWindowsパスに統一し、
POSIXの `/tmp` をコンパイラへ渡さない。`cygpath` がない環境では従来のPOSIXパスへfallbackする。
生成binaryの起動と出力redirectionだけGit Bash側のPOSIXパスを使う。
C++のinclude headerはtemporary directoryに作り、repoには生成物を残さない。

## 6. 信頼境界

- 証明の入力は上のsource hashの169型と、そこから再構成した安全族・合法手である。
- 7 signature flavorsをそのまま再帰behaviorの完全なモデルとはみなしていない。証明は再帰構造を
  固定する15 behaviorのrefinementを使うが、7 flavorでは `F` が閉じないとは主張しない。
- 既存のpair/triple等の有限計算は公式の補強証拠であり、全称証明の代わりではない。
- 実装の独立性はゲームモデルの独立性を意味しない。source censusと `h` の定義は共有する。
- 11×11空盤や他の共円ゲームの勝敗、他の例外族、任意のplacement gameには何も主張しない。
