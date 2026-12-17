# X1 公刊 verifier 再実行の決定性記録（byte-identical）

0250z xcheck として、K2555 kit の公刊 verifier を取得環境で再実行。

## Node エンジン run67on66（3 回）

`node scripts/n66_closure.js run67on66 --out <file>` を 3 回実行
（約 0.54 秒/回）。

| run | run67on66.jsonl sha256 | summary sha256 |
|---|---|---|
| 1 | 508ea77709e3f12ae18c0e96d6ed91421348d1837174ed0c0e58fa692a23956a | 1814700bbe830fc275fe6b9d5236b3f5c2837d7c33d605e4c9976ebce420b19e |
| 2 | 508ea77709e3f12ae18c0e96d6ed91421348d1837174ed0c0e58fa692a23956a | 1814700bbe830fc275fe6b9d5236b3f5c2837d7c33d605e4c9976ebce420b19e |
| 3 | 508ea77709e3f12ae18c0e96d6ed91421348d1837174ed0c0e58fa692a23956a | 1814700bbe830fc275fe6b9d5236b3f5c2837d7c33d605e4c9976ebce420b19e |

3 回とも公刊 `output/run67on66.jsonl` と byte-identical。
summary: 71 ケース・closed 49,656・cyclic 0・closureProven true。

## Python vantage xr66_vantage.py（1 回）

`python3 scripts/xr66_vantage.py` を 1 回実行（約 36 秒）→
公刊 `output/vantage.json` と byte-identical
（sha256 83b66d71adc1ac241318c47d36d12143b2d2bf73134d74e7217bc0c6c32ba5fe）。

## 備考（erratum 候補の根拠データ）

公刊 run67on66.jsonl の leaves 総和は **5,485,513**
（71 行の leaves フィールド総和・per-case で node-leaves ≤ xr2 は
71/71 成立）。census66.json の XR2 列挙総和 37,332,936 の 14.7%。
Node エンジンの run67on66 は x/y 枝刈りありのため leaves ≠ 列挙。
leaves==enumeration が成立するのは枝刈りなしの Python vantage 側のみ。
