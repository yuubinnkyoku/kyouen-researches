# Uniform-2安全配置のn=10 discriminator

## 事前登録（計算前）

`research/experiments/column-profile-safe-sets-20270102/`（commit `08fc46db85d99879d97ba97907d1ff567da41991`）はn=4..9でuniform-2安全配置を全て排除し、n=10を次のdiscriminatorに指定した。今回はその1点だけを調べる。安全性は同じく**共円・共線4点の禁止**で、3点共線は許可する。uniform-2は各列ちょうど2点、盤は `[0,9]^2` である。

コードは前実験からコピーし、C++はboard boundをn=10へ広げただけである（100ビットのmaskは `unsigned __int128` に収まる）。SATは同じpair-selector符号化を使う。DFSがcapで inconclusive でもSATを実行し、inconclusiveを負の証拠にしない。結論を見てcapやansatzを調整しない。

### Capと判定規則

1. **DFS**: node cap **500,000,000**、time cap **60秒**、`stop_after_first=true`。証人を見つければ存在が確定するが全数は主張しない。cap到達で証人がなければINDET。`completed=true` かつ `safe_configs=0` の場合だけDFS単独の不存在が確定する。
2. **SAT**: CaDiCaL 1.9.5とGlucose 4.2を、前実験と同じSAT/UNSAT基本例＋100個のランダム小CNFのbrute-force calibrationに通してから使う。各backendに外部timeout **180秒**を設定する。timeoutやnative crashはそのbackendについてINDETで、不存在の証拠ではない。
3. **正の判定**: SATが返す配置をpair selectorから復号し、各列2点・20点・全 `C(20,4)=4,845` 組の `det4!=0` を独立に確認した場合に限り、`K_10≥20` の有限証人として記録する。
4. **負の判定**: 2 backendとも完了してUNSATの場合に、SAT側の計算機的不存在を記録する。DFSも完了していれば一致を確認する。片方だけのtimeout/ crashを隠して「2 backend一致」とは書かない。DFSとSATが矛盾した場合はどちらの結論も採用せず、実装を監査する。
5. conclusiveな結果だけを新しいK項目にできる。INDETの場合はこの実験記録に留め、K8459のn=4..9という範囲やstatusを変更しない（originの優先解決でK8459を維持）。n=10の新項目だけを暫定K8470とする。

## 実行結果

- 元のDFSは **272,741,220 pair trials、58.922316秒** で `completed=true`、`safe_configs=0` だった。500,000,000 node／60秒のcap内で全枝を調べたので、DFS単独ではn=10のuniform-2安全配置不存在が確定する。禁止四点組は54,441個、triggerは340,569個である。
- SATのCNFは550変数・65,351節で、2回のencodingが同じSHA-256 `08f3c32755c78dc4f3e15872d77f53853b297c3910829e990023c633093e1920` を生成した。しかしCaDiCaLとGlucoseはどちらもCNFを書いた後のsolveで外部timeout 180秒（exit 124）になった。**SAT側は両backendともINDETで、不存在にも存在にも使わない。** 詳細は `output/sat_run_status.json` と保存されたlogに記録する。CaDiCaLの元logは保存前に一時領域から消失したため、raw logを捏造せずhash不明と明記した。

## 独立再走の事前登録（SAT timeout後、再走前）

SATが不定なので、単一実装への依存を減らすため、元のDFSとは別に書いた `scripts/independent_dfs_n10.cpp` を使う。これは `[1,x,y,x²+y²]` の4×4行列をcofactor展開するdet4と、明示stackの反復DFSを使う。元の3次行列式・再帰DFS・cap・ansatzは変更しない。

1. まずn=4..9で、公開済みの禁止四点組数・trigger数・pair trials・safe数を全て一致させる。1つでも不一致ならn=10の再走を採用しない。
2. 校正後だけ、n=10をnode cap **500,000,000**、time cap **120秒**、`stop_after_first=true` で再走する。これは元の60秒capの延長ではなく、別実装の検証に与える独立したcapである。cap到達なら検証側をINDETとし、元結果を「独立再現済み」とは書かない。
3. n=10でもnode数・safe数・停止理由を元の `dfs_n10.json` と比較する。SATのtimeoutをこの再走で穴埋めしたかのように記載しない。

### 独立再走の結果

- 校正のn=4..9では、禁止四点組数・trigger数・pair trials・safe数・停止理由が全6盤で元実装と一致した。
- n=10のcofactor det4＋反復DFSも **272,741,220 pair trials、62.603306秒** で `completed=true`、`safe_configs=0` だった。禁止四点組54,441個とtrigger 340,569個も一致し、120秒cap内で完了した。
- `scripts/compare.py` は **46 checks、mismatches 0、independent_reproduced=true** を記録した。したがってn=10のuniform-2安全20点配置不存在は、det4実装とDFS走査実装を変えた2経路で再現される。両SATのtimeoutは依然INDETであり、結論を「SAT検証済み」とは書かない。
- これはn=10の特定プロファイルだけの有限結果で、`K_10` の値やn≥11・混合列プロファイル・漸近構成を決めない。

## 再現

repo rootで：

```bash
Exp=research/experiments/column-profile-safe-sets-n10-20270102
g++ -O3 -std=c++17 -Wall -Wextra -Werror "$Exp/scripts/column_profile_n10.cpp" -o /tmp/column_profile_n10
/tmp/column_profile_n10 dfs 10 500000000 60 1 > "$Exp/output/dfs_n10.json"
# SATはbackendごとに外部timeout 180秒。片方の結果をもう片方へappendする。
timeout 180 python "$Exp/scripts/sat_verify_n10.py" --backend cadical195 --append
timeout 180 python "$Exp/scripts/sat_verify_n10.py" --backend glucose42 --append

g++ -O3 -std=c++17 -Wall -Wextra -Werror "$Exp/scripts/independent_dfs_n10.cpp" -o /tmp/independent_dfs_n10
for n in 4 5 6 7 8 9; do /tmp/independent_dfs_n10 "$n" 0 0 0 > "$Exp/output/independent_dfs_n${n}.json"; done
/tmp/independent_dfs_n10 10 500000000 120 1 > "$Exp/output/independent_dfs_n10.json"
python "$Exp/scripts/compare.py"
```

SATを2回に分けて実行すると、最初のbackendだけが完了した時点では集約が未完なのでexit 2になりうる。2 backend目までの集約と `complete` flagを確認する。timeoutしたbackendを成功として再記録しない。
