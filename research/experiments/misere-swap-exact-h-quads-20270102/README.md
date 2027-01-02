# swap則部品の4成分直和における正確な `h=F` の有限検査

## 事前登録（計算実行前）

登録日: 2027-01-02（UTC）。この節、script、判定規則を固定してpushしてから、主計算もsmoke計算も実行する。

### 問い

K0319は、各部品と全後続局面がswap則 `h=tau(g)` を満たすとき、直和の **P/N** を通常Grundy値から判定する。K8479は固定した169例外型について補助値そのものの等式 `h=F` を証明した。K8504は `v<=4` の全安全局面の順序なし2成分657,231組、K8509は `v<=3` の全安全局面の順序なし3成分39,711組で同じ等式を有限検査した。

ここでは同じ61成分のまま、成分数を3から4へ進める。

> 任意の4成分（各成分は `v<=3` の任意の安全局面）について、K8479/K8504/K8509と同じ `F` が直和の補助値 `h` に一致するか。

P/Nが一致しても `h` の値が一致するとは限らないため、両者を別々に記録する。これはK0319の再検査ではなく、正確な値の公式について成分数方向の境界を調べる有限計算である。

### 定義

- 安全族は空集合を含み下方閉で、根では全頂点が合法（singletonがすべて安全）。合法手は安全な頂点を1個追加すること。
- 成分の通常値 `g`、補助値 `h` は終端 `(0,1)`、非終端はそれぞれの子の値のmex。
- `tau(0)=1`、`tau(1)=0`、`tau(t)=t (t>=2)`。
- 4成分について `X=g1 xor g2 xor g3 xor g4`、`big` は `g>=2` の成分の有無、`hasA` は `(g,h)=(0,0)` の成分の有無。
- `F = X (big or hasA)`、それ以外は `F=tau(X)`。空直和は `X=0`、`big=hasA=false` で `F=h=1`。
- この `v<=3` domainでは全成分で `h=tau(g)` と `hasA=false` をassertする。K0319のP/N予測は、`big` なら `X=0` がP、そうでなければ `X=1` がP。

### 列挙と順序

1. `v=1,2,3` それぞれについて、安全族をbitsetsで全列挙し、空集合・全singleton・下方閉性でfilterする。族数は既知の `1, 2, 9` と一致することをassertする。
2. 各族の全安全局面を成分とする。異なる `v` やlabeled familyも重複除去せず保持する。成分数は **61** とassertする。
3. 成分は `(v,safe_mask,state)` の昇順に並べ、`i<=j<=k<=l` の順序なし四つ組をlexicographic順ですべて検査する。組数は `C(64,4)=` **635,376** とassertする。
4. 各成分で `h=tau(g)` をassertし、単成分をoracleのsanity checkとして検査する。空直和は定義から `F=h=1` として扱う。
5. `components.bin` はK8509と同一の61成分で、SHA-256 `de4c8d09beb7987e7d2d14aebda1e28176c990b1b25b22956edcf35e3606927d` をverifierがpinする。別domainの成分を黙って混ぜない。

### 事前の状態・分布calibration

各成分 `c` について、開始state以上の安全な上位stateの個数を `r_c` とする。下方閉性により、DPはこれらのupper setの直積だけを訪問する。公開成分からの事前calibrationは `r` 分布 `{1:23, 2:18, 3:7, 4:5, 5:3, 6:3, 7:1, 8:1}`、`S1=148`、`S2=534`、`S3=2554`、`S4=14418` である。順序なし四つ組の訪問状態総和は

```text
(S1^4 + 6*S1^2*S2 + 3*S2^2 + 8*S1*S3 + 6*S4)/24 = 23,080,481
```

となる。主計算とverifierの両方で、完全列挙時のDP状態総数がこの値と一致することをassertする。同じ方法は公開pairの6,310,833状態とtripleの580,666状態も事前に再現した。

これはconfigごとの新規memoによるDP **work** の総和であり、distinct position数ではない。cross-config memoやsymmetry canonicalizationを導入した場合、このassertは設計変更を検出する。`r_c` は必ず同一family内の上位stateで計算する。

公開成分の `g`/`h` だけから四つ組を列挙した計算前の予測は次のとおりである。verifierは `F` 分布とbranch数を必須検査し、仮説 `h=F` 下の `h` 分布も同じ値へpinする。

- `F` 分布、および仮説下の `h` 分布: `{0: 265845, 1: 266291, 2: 51832, 3: 51408}`
- `big or hasA`: **113,521**、`tau`: **521,855**、`hasA`: **0**

これは新しいgame DPを実行しない組み合わせcalibrationであり、scoutの予測を公開artifactから独立に再計算して一致した値である。

### 硬い上限

主計算と独立verifierにそれぞれ次を適用する。

- 成分: 100個
- 四つ組: 700,000組
- 直和DPで新たに計算する状態: 合計250,000,000状態
- wall time: 300秒

主計算では成分・四つ組の上限を対応するcount calibrationより先に判定し、いずれかを超えた場合は `INCONCLUSIVE` として終了コード2を返す。verifierではDP状態数・wall timeの上限超過を終了コード2の `INCONCLUSIVE` とし、成分・四つ組record数の上限超過とcalibration不一致はverification failure（終了コード1）として報告する。負の結論も全数完了の主張もしない。主計算で上限内に全四つ組を完了した場合だけ `complete=true` とする。1四つ組のboxは最大 `2^12=4096` 状態で、期待総和は23,080,481状態である。

### 事前登録した判定規則

- **`h!=F` を1件でも検出:** `v<=3` のswap則部品の4成分直和へ正確な値の公式を一般化することは反証される。K8479の固定169型の証明やK8504/K8509の有限結果 itself は反証されない。最初の20件を具体witnessとして保存し、上限内で全四つ組を数え終えてから主計算は終了コード1を返す。
- **P/N予測との不一致:** 値の不一致とは別集計する。1件でもあれば主計算は終了コード3で止め、列挙・合法手・oracleのmodeling auditを先に行い、K0319を反証したとは即断しない。列挙・calibration・oracleのmodel errorも同じ終了コード3を使う。
- **`h!=F` もP/N不一致も0で全四つ組完了:** 「`v<=3` の全labeled family・全安全局面の順序なし4成分635,376組における有限の完全corroboration」とだけ記録する。5成分以上、`v>=4`、任意ゲームへの証明にはしない。
- **上限到達:** `INCONCLUSIVE` で終了コード2を優先するが、それまでに検出したvalue/P-N不一致数とwitnessもsummaryへ保存し、反例候補の監査を省略しない。部分列挙を無不一致・成功・完全corroborationとは記録しない。

### 実装と独立検査

- 主計算: C++17。成分と四つ組を固定順で列挙し、四つ組ごとの直接DPで `h` を計算する。`output/components.bin` と `output/quad_values.bin` を保存する。
- 独立検査: Python。候補の最小禁止辺のantichainから安全族を再構成する別経路で全成分を照合し、全四つ組の順序・`F`・P/N・分布を再計算する。標本ではなく **全635,376組について別実装の直接DPで `h` を再計算する**。同じ300秒/250M状態の上限を超えた場合はverifierも終了コード2の `INCONCLUSIVE` とする。
verifierもvalue/P-N不一致を1件でも検出した場合は終了コード1とし、`all_pass=true` にしない。

- binary形式はlittle-endianで、成分6 bytes `(v:u8,safe_mask:u16,state:u8,g:u8,h:u8)`、四つ組10 bytes `(i:u16,j:u16,k:u16,l:u16,h:u8,F:u8)`。Pythonが全recordの順序と件数を検査し、SHA-256を `verification.json` に記録する。
- `summary.json`、`verification.json`、`run_metadata.json` はLF bytesを明示して書き、既存の `*.json text eol=lf` と整合させる。実行時間はdeterministic summary/reportから `run_metadata.json` へ分離する。主計算とverifierは開始時に旧 `verification.json` を削除し、主計算は旧metadataも削除する。

主計算の起動引数は `quads_exact OUTPUT_DIR` で、公開用には `research/experiments/misere-swap-exact-h-quads-20270102/output` を渡す。`verify_quads.py` は自身の位置から同じexperimentの `output/` を読み、`verification.json` をそこへ書く。verifierの安全族再構成・calibrationのmodel errorは終了コード1とし、旧reportを削除した後のreportなしも失敗として扱う。

### 限界

`hasA` はこのdomainで0件であり、当該clauseを試験しない。`v=4` 以上の3成分以上や5成分以上には何も主張しない。`h` の値はこの成分集合では `{0,1,2,3}` に留まるため、新しい組み合わせ構造を検査するが、より大きな `h` の出現を主張しない。全ての実装は安全族・合法手・終端/mexというゲームモデルを共有する。

## 結果

計算前のため、結果・artifact hash・実行時間はまだ記録しない。計算と独立検証後にこの節だけを追記する。事前登録した列挙・上限・判定規則・分布予測は結果を見て変更しない。
