# parabola-go-semantics-repro-2337z — satsearch.go 忠実ポートによる Go エンジン n=32 再現実験（2236z エラータの定量補強）

2236z エラータ（`parabola-zerosum-go-mask-erratum-2236z-20261212`）は、
出版 Go ソルバー `satsearch.go` の uint64 マスク幅バグ（m=65 で点 idx=64 の
ビットが常に 0・Go のシフト幅超過は 0 を返す）により、n=32 k=9 の
「exhausted=true, found=false, nodes=2,005,598,649」が**腐化盤面についての
真なる結果**であると主張した。本キットはその**定量再現**である:
satsearch.go を uint64 意味論ごと忠実に移植した独立実装が、
出版ノード数に1ノードのずれもなく到達することを示す。

**主結果: n=32 k=9 → found=false, exhausted=true, nodes=2,005,598,649
（出版値とノード完全一致・`output/run_v4_n32k9.txt`）。**
対照的に、健全な3語マスク実装（逆順序木・satcheck2/v3系）は同じ実盤面の
9点解 t={−20,−10,−7,−4,−3,−1,1,19,32} を 1,022,676,845n で発見する
（3実装交叉確認済み・K2200/K2219）。腐化盤面の完全探索は実9点解を
系統的に見逃す、というエラータの機構説明が探索軌道全体で正しいことが
確認された。

## 1. 実装

- `scripts/faithful_go_satcheck.js`（v2）: 出版 satsearch.go
  （`parabola-zerosum-20261212/solver/satsearch.go`・sha256 55e02965…）の
  忠実 JS ポート。`rec(mask,start,size)` の木・枝刈り（size+残余カット・
  excluded-cut）・node計数（rec 入口で計上）が同一。uint64 は lo/hi 2語
  (uint32×2) で再現し、**点 idx=64 のビットは常に 0**（Go: 1<<64 == 0）・
  **64 を含む quad のパートナーマスクはビット64を失う**。
  `((1<<start)-1) &^ mask` の start=64 での全ビットラップアラウンドも
  Go 仕様どおり。blocked[] は addLists 増分更新。
- `scripts/fast_go_satcheck.js`（v4・本キットの主エンジン）: v2 と同一木・
  同一計数の高速版（~13倍速）。blocked[p] = #quads Q∋p with
  trunc(Q\{p}) ⊆ mask を零和補完点一意性（t_d = −(t_a+t_b+t_q)）による
  増分更新で維持。Go 意味論の切り捨ては2規則で正確に保持:
  (T) 64を含まない quad は3点パートナー ⊆ mask でブロック
  （補完点 d は実点ならよい・d=64 を含む）。
  (B) 64を含む quad {p,a,b,64} は点 p のパートナーマスクが {a,b} に縮む
  ため、**ペア {a,b} ⊆ mask でブロック（64の選択は不要）**。
  点64の追加はマスク不変（blocked[] 不変・size のみ増加・start=65 で
  即枝刈りまたは葉）。前提: instance の quads が零和4点部分集合の全集
  （`output/completeness.txt` で全インスタンス独立列挙検証済み・n=32 の
  7,116 は 2236z キットの独立列挙と一致）。
- チェックポイント機構（30秒毎の原子書込・kill→resume で進捗喪失なし）。
  v2/v4 はバージョン文字列が異なり、相互に誤 resume を拒否する。

## 2. ポート固有バグ（v1→v2 修正・`output/erratum_notes.md` に記録）

JS のビットANDは符号付き32bitを返すため、bit31/bit63 を含む部分集合判定
`(x & y) === y` が偽陰性化し木が肥大化する（n=25 k=9 で 15,104,578n ≠
出版 13,953,590n で検出）。全判定を `((x & y) >>> 0) === y` に修正した。
修正前プロセスのチェックポイント（fast-go-satcheck-1・1,063,309,624n）は
修正版の木と混ぜられないため廃棄（知識トピックに記録保存）。
このバグはポートの実装バグであり、出版 Go エンジンの意味論とは無関係
（Go の `&` は uint64 で定義済み）。

## 3. 較正（出版 go_search2.json との完全一致・8ピン）

`output/calibration.txt` に全ピンの生の出力を収録:

| run | 出版値 | 結果 |
|---|---|---|
| v4 n=32 k=3 | 28,215n found=false | **完全一致** |
| v4 n=32 k=4 | 377,485n | **完全一致** |
| v4 n=32 k=5 | 3,908,314n | **完全一致** |
| v4 n=32 k=6 | 30,868,942n | **完全一致** |
| v4 n=25 k=9 | 13,953,590n・witness [0,1,5,18,20,34,36,42,50] | **完全一致** |
| v4 n=29 k=9 | 79,667,371n・witness t={−29,−28,−9,0,2,4,8,9,14} | **完全一致** |
| v2 n=25 k=9 | 同上 | **完全一致** |
| v2 n=29 k=9 | 同上 | **完全一致** |

n=32 の k=3..6 は**腐化盤面の出版値そのもの**であり、切り捨て規則
（ケースB・点64のマスク不変性・start=64 ラップ）を各深度で検証する。
n=25/29（m≤63）は Go 意味論が実盤面と一致する健全域での較正。
n=32 k=7（178,273,620n）・k=8（722,632,851n）の追加ピンは
00:38Z のコンテナリセットでチェックポイントを喪失（再実行は容易・次回候補）。

## 4. 主結果

```
node scripts/fast_go_satcheck.js instance_n32.json 9 3000000000 <ckpt> 30
→ {"k":9,"found":false,"exhausted":true,"nodes":"2005598649",
   "witness_idx":[],"witness_popcount_check":0,"resumed":true,
   "impl":"fast-go-satcheck-4"}
```

- 実行: 23:52Z 起動・00:38Z コンテナリセット（1,320,080,036n 時点）を
  チェックポイントから resume（進捗喪失ゼロ）・~01:08Z 完了
  （`output/k9_progress.txt` に軌跡）。
- 単一コア（cgroup quota 1.0）・平均 ~480K nodes/s。

**解釈**（2236zエラータ §2・§3 の定量化）:

1. 出版 Go エンジンの 2,005,598,649 ノード走査は、bit64消失の意味論を
   正確に模した独立実装の走査と全ノードで一致する。エラータが特定した
   バグ機構（マスク幅）が探索軌道を完全に決定していたことの第三者確認。
2. 同じ実盤面の健全な探索（3語マスク・逆順序木・3実装交叉）は9点証人を
   1,022,676,845n で発見する。したがって出版 UNSAT 主張は実盤面については
   誤りであり、腐化盤面については正しい——エラータの結論どおり。
3. 影響範囲の査定（n≤31 無影響・n=32 は k=9 行のみ無効・k≤8 行は結論として
   正しい）は本再現でさらに裏付けられた（k=3..6 は腐化盤面値と完全一致）。

## 5. ファイル

- `scripts/faithful_go_satcheck.js` — v2 忠実ポート（addLists 増分）
- `scripts/fast_go_satcheck.js` — v4 高速版（complement-sum blocked[]）
- `scripts/test_completeness.js` — インスタンス完全性検証（零和4部分集合の独立列挙）
- `scripts/gen_instance.py`・`scripts/geom.py` — インスタンス生成（出版版 pin・sha256 e73cba0f…）
- `output/calibration.txt` — 較正8ピンの生出力
- `output/completeness.txt` — 全インスタンス完全性検証（n22/23/25/29/32/33）
- `output/run_v4_n32k9.txt` — 主結果の生出力
- `output/k9_progress.txt` — チェックポイント進行記録（リセット+resume込み）
- `output/erratum_notes.md` — v1汚染チェックポイント・リセット等の経過記録
- `MANIFEST-sha256` — sha256 pin

## 6. 再現

```
node scripts/test_completeness.js <instance.json>            # 完全性
node scripts/fast_go_satcheck.js <instance.json> <k> <limit> [ckpt] [interval]
```

決定的（乱数不使用）。n=32 k=9 は単一コアで ~70 分。
instance_n32.json は出版由来と byte 同一（sha256 0104e952…）。

## 7. エピステミック状態

- s(32)=9 は3系統の構成的証人検証で確定済み（本キットはその裏付けと
  エラータ機構の定量再現であり、新たな存在主張はなし）。
- 本キットの再現は「出版 Go 出力が腐化盤面木の正確な計算であること」の
  確認であり、実盤面の勝敗・s値を変えない。11×11 空盤は UNKNOWN のまま。
- check.py / build.py は未実行（repo checkout なし・慣例開示）。
