# 2027-01-01 misère例外型signature商証明の公開

## 結果

`research/experiments/misere-exception-signature-quotient-20270101/` に、6頂点swap例外169型の
任意安全局面を成分とする任意有限misère直和（空直和を含む）へのsignature公式 `h=F` の証明書を公開した。

- `X` = 成分の `g` のxor、`big` = `g>=2` の成分の有無、`hasA` = `(g,h)=(0,0)` の成分の有無。
- `big` または `hasA` なら `F=X`、それ以外は `F=tau(X)`。`tau` は0と1を入れ替え、2と3を固定する。
- 空直和は `F=tau(0)=1=h`。空でない根だけの直和は `X=0`、`big=false`、`hasA=true` なので `h=F=0`。

正準再帰behaviorは15型。A/BIG/OTHERのconfigurationは135/37/8、実現可能なlocal contextは132,840、
終端contextは2である。各contextについて最小個数のprimary witnessと、fixed singleton以外の成分個数に2を加えた
alternative witnessを検査し、両方とも132,840件、context・現在値・子 `F` 集合の不一致は全て0だった。
READMEにcontext-key lemmaを明記し、depthの厳密減少と終端baseを含めて総残りdepthの帰納法が閉じる。

独立abstract DPはsize 1〜10の全3,268,759 multisetで不一致0だった。これは補強計算であり、証明本体は有限商帰納法である。

## 再現とhash

Focused re-reviewがrepo外のtemporary mirrorで全pipelineをbyte-identicalに再現した。

- source SHA-256: `0f80e0af49da7f2fba3792e8a3109fce0f89bf4ff80f0c1dc047262bec19c47e`
- `output/behavior_table.json`: `94f265932b2966bec98aa1d7c5b7103b41e634dd559b270267074a693e5ef8ba`
- `output/quotient_verification.json`: `0f51d3d265dbcff3acf099787a0fb9fba049a5a3c2bf9fd9814b56f229e8cbc2`
- `output/abstract_dp.txt` raw: `96ab0ac0af3d185dfbb904cd31062ba070b4105060fe4bd32b79e1306030afc7`
- `output/abstract_dp.txt` LF canonical: `387952dd3c31b6c3e9281f4768e8375a590be33c823acea7d845347b7cb491e2`
- `output/abstract_verification.json`: `b2a99471299c271671c097cafeaaf1dd29bd6a485674872471c12179b2cb61a7`

最終review: [Quotient certificate fixes re-review](t3-thread://v2/6499a871-e2f1-4089-9ec3-aedb823c7445/thread:delegated-task:command%3Amcp%3Aa1ad8b9f-2438-415e-83ad-162a1520857a%3Adelegate-task%3A0095e224-9cce-4fc4-aee2-3bbaa41e140e)

VerdictはPUBLISH。独立実装でも132,840 contextへ合計664,200のrandom witnessを追加検査し、key・`S_real`/`S_enum`・`h=F` の不一致0だった。
非blockingのLOWとして、table/raw hashのpinが主にREADMEと再生成にあり `all_pass` 自身にはないこと、abstract verifierが未知行を無視すること、
reproductionのpath指定がMSYS2/native Pythonの組合せを前提にすること、が記録された。今回のレビュー済みcertificateは変更していない。

## Knowledgeの更新

- K8448は根だけの空でない有限直和という狭い量化範囲を保ったまま `conjectured` から `proved` へ更新した。K8479からの直接の系である。
- より広い任意安全局面の公式は量化範囲が異なる別命題なので、K8479を `proposition / proved` で新規作成した。`generalizes -> K8448` とし、K8447の有限計算は補強証拠に留めた。
- 統合時に仮番号K8478が `K8478-caps-m4row-t26exact` と衝突したため、AGENTS.mdに従い新規項目のfilename・front matter・全参照をK8479へ再採番した。
- K8447の `computed` は明示された有限範囲だけに適用することを維持し、証明元がK8479であることを明記した。
- 旧direct-sum experiment READMEの当時の予想記述は、AGENTS.mdに従い一次資料として保持した。現在のstatusの正本はK8448/K8479である。

## 信頼境界

証明は固定source hashの169型と、そこから再構成した安全族・合法手・`g`/`h` の定義に相対する。
Lean形式化ではなく、機械検査済み有限証明書と数学的帰納法である。実装の独立性はモデルの独立性を意味しない。
他の例外族・任意のplacement game・11×11空盤の勝敗には何も主張しない。

N1のhardened direct-sum follow-upは別commit `28262fb4d878d2381daa581f5f71676684f71f43` ですでに公開済みで、この証明commitの差分には含めない。
