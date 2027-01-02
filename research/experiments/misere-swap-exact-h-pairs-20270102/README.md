# swap則部品の2成分直和における正確な `h=F` の有限検査

## 事前登録（計算実行前）

登録日: 2027-01-02（UTC）。この節と判定規則を固定してから主計算を実行する。

### 問い

K0319は、各部品と全後続局面がswap則 `h=tau(g)` を満たすとき、直和の **P/N** を通常Grundy値から判定する。一方K8479は、固定した169例外型について、より強い **補助値そのものの等式** `h=F` を証明した。

ここで、swap則が定理により全局面で保証される `v<=4` のhereditary placement gameだけを対象に、次を検査する。

> 任意の2成分（各成分は任意の安全局面）について、K8479と同じ `F` が直和の補助値 `h` に一致するか。

P/Nが一致しても `h` の値が一致するとは限らないため、両者を別々に記録する。これはK0319の再検査ではなく、正確な値の公式へ拡張できるかの境界検査である。

### 定義

- 安全族は空集合を含み下方閉で、根では全頂点が合法（singletonがすべて安全）。合法手は安全な頂点を1個追加すること。
- 成分の通常値 `g`、補助値 `h` は終端 `(0,1)`、非終端はそれぞれの子の値のmex。
- `tau(0)=1`、`tau(1)=0`、`tau(t)=t (t>=2)`。
- 2成分について `X=g1 xor g2`、`big=(g1>=2 or g2>=2)`、`hasA=((g1,h1)=(0,0) or (g2,h2)=(0,0))`。
- `F = X (big or hasA)`、それ以外は `F=tau(X)`。空直和は `X=0`、`big=hasA=false` で `F=h=1`。
- K0319のP/N予測は、この `v<=4` では `hasA=false` を全成分でassertした上で、`big` なら `X=0` がP、そうでなければ `X=1` がP。

### 列挙と順序

1. `v=1,2,3,4` それぞれについて、安全族をbitsetsで全列挙し、空集合・全singleton・下方閉性をfilterする。族数は既知の `1, 2, 9, 114` と一致することをassertする。
2. 各族の全安全局面を成分とする。異なる `v` やlabeled familyも重複除去せず保持する。
3. 成分は `(v,safe_mask,state)` の昇順に並べ、`i<=j` の順序なしペアをすべて検査する。事前校正では成分1,146個、ペア657,231組だった（公式の勝敗はこの校正では評価していない）。
4. 各成分で `h=tau(g)` をassertする。単成分と空直和もoracleのsanity checkとして検査する。

### 硬い上限

- 成分: 2,000個
- ペア: 1,000,000組
- 直和DPで新たに計算する状態: 合計250,000,000状態
- wall time: 300秒

いずれかを超えた場合は `INCONCLUSIVE` として終了コード2を返し、負の結論も全数完了の主張もしない。上限内で全ペアを完了した場合だけ `complete=true` とする。

### 事前登録した判定規則

- **`h!=F` を1件でも検出:** `v<=4` のswap則部品の2成分直和へ正確な値の公式を一般化することは反証される。K8479の固定169型の証明 itself は反証されない。最初の20件を具体witnessとして保存し、上限内で全ペアを数え終えてから終了コード1を返す。
- **P/N予測との不一致:** 値の不一致とは別集計する。1件でもあれば終了コード3で止め、列挙・合法手・oracleのmodeling auditを先に行い、K0319を反証したとは即断しない。
- **`h!=F` もP/N不一致も0で全ペア完了:** 「`v<=4` の全labeled family・全安全局面の順序なし2成分ペア657,231組における有限の完全 corroboration」とだけ記録する。3成分以上、`v>=5`、任意ゲームへの証明にはしない。
- **上限到達:** `INCONCLUSIVE`。成功とも反例とも記録しない。

### 実装と独立検査

- 主計算: C++17。成分とペアを固定順で列挙し、ペアごとの直接DPで `h` を計算する。`output/components.bin` と `output/pair_values.bin` を保存する。
- 独立検査: Python。候補の最小禁止辺のantichainから安全族を再構成する別経路で全成分を照合し、全ペアの `F`・P/N集計を再計算する。`v<=3` の全ペアと、固定seed `20270102` で選ぶ `v=4` を含む200ペアについて、別実装の直接DPで `h` を再計算する。
- binary形式はlittle-endianで、成分6 bytes `(v:u8,safe_mask:u16,state:u8,g:u8,h:u8)`、ペア6 bytes `(i:u16,j:u16,h:u8,F:u8)`。Pythonが全レコードの順序と件数を検査し、SHA-256を `verification.json` に記録する。

## 結果

事前登録した上限内で全ペアを完了した。`summary.json` は `complete=true`、`status=no_mismatch` である。

- 族数: `1 / 2 / 9 / 114`（`v=1,2,3,4`）。成分数: **1,146**。
- 順序なしペア: **657,231組**。直和DPの新規計算状態: **6,310,833**。
- 正確な値の不一致 `h!=F`: **0**。K0319のP/N予測との不一致: **0**。
- 実行時間はdeterministic certificateから `run_metadata.json` へ分離した。本記録は0.385147秒、独立再現は0.364545秒だった（性能主張ではなく記録）。

独立Python verifierも `all_pass=true` だった。**1,973,802 checks** で、全成分・全ペア順序・全 `F`・P/N集計を照合し、`v<=3` の全ペアとseed `20270102` の `v=4` を含む200ペアを合わせた **2,091件** を別DPで再計算して不一致0だった。独立reviewの第三実装は、さらに全657,231ペアをbottom-up box DPで再計算し、`h`・`F`・P/Nの不一致0を確認した（この第三実装の証拠はreview recordであり、`verification.json` の2,091件とは別である）。

全ペアの `h` と `F` の分布はともに `{0: 272245, 1: 271953, 2: 57950, 3: 55083}` で、P **272,245**・N **384,986** だった。`big or hasA` branchは **119,028**、`tau` branchは **538,203**、`hasA` は **0件** である。したがって、このdomainでは `hasA` clauseは未試験であり、結果の主張に含めない。

artifactのSHA-256:

- `components.bin`: `a0391b5f44fb99645368354af65d4e1c4da5416b7da0a6084ac3280272f9c3f5`
- `pair_values.bin`: `a31344e570c1643d00ba6b473b0f5be65294f908fb39de73f94573564daca8cd`
- `summary.json`: `6b05af211bb1a4130cca2cacfb9fb958c952c35d0502d3d7a1db78acd4751109`
- `verification.json`: `138713efafd4d44b3edd4049df8bc4c5a88bd4935e0c3e0935922aef6a39cb03`

実行時間を `run_metadata.json` へ分離したため、上の4ファイルは独立したtemp再現でもbyte-identicalだった。`run_metadata.json` だけが実行ごとに異なる想定で、deterministic certificateには含めない。

上のhashは `.gitattributes` でbyte-preserveした公開blobに対するもので、stage blobのexportとfresh cloneでもverifier passを確認した。下の再現blockは主計算を `output/` へ再生成するため、C++ text modeによるJSON改行はhostに依存する。異OSでは公開blobの検証と再生成outputの比較を分け、再生成byte一致までは主張しない。

これは事前登録どおり、**`v<=4` の全labeled family・全安全局面の順序なし2成分ペアにおける有限の完全corroboration** である。反例は見つからなかったが、3成分以上・`v>=5`・任意のhereditary placement gameへの一般定理ではない。なお、swap則を満たさない盤まで含めた無条件の一般化には、既存の2×6一石witness `(g,h)=(3,0)` という反例がある。本結果はその反例を上書きするものではなく、swap則が保証される有限範囲を確定したものである。

### Verifier semanticsの補足（2027-01-02）

現行の `verify_pairs.py` の `all_pass` はartifactとsummaryの整合性を報告するもので、仮想的な `status=value_mismatch` のrunをそれだけで反例として終了1にする設計ではない。内部整合した `value_mismatch` runでは `all_pass=true`・終了0になり得る。反例runでは、主計算の終了1/3と `summary.status` をauthoritative signalとする。

公開runは主計算終了0、`status=no_mismatch`、value/P-N不一致0であり、全recordの `stored_f==expected_f` も検査されている。したがって記録された有限結果に影響はない。この補足はscript・artifact・hash・結論を変更しない。

### 再現

repo rootで次を実行する。主計算の終了コード0は `no_mismatch` を意味する。

```bash
set -e
Exp=research/experiments/misere-swap-exact-h-pairs-20270102
tmp=$(mktemp -d)
g++ -O3 -std=c++17 -Wall -Wextra -Werror \
  "$Exp/scripts/pairs_exact.cpp" -o "$tmp/pairs_exact"
"$tmp/pairs_exact" "$Exp/output"
python "$Exp/scripts/verify_pairs.py"
rm -rf "$tmp"
```
