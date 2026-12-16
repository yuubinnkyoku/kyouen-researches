# X1 — K2533 kit script 再実行（決定性・出版 log.json 再生成）

対象: research/experiments/circle-primitive-direction-cap-1615z-20261216/scripts/circle_primitive_direction_cap.js
（fetch 済みローカルコピー・MANIFEST-sha256 再hash 一致済み・現在の main 内容と一致）

3 回実行（node v22・依存なし・各回約 30 秒）:

```
003285105c30c8e5880153e6b5e9d74ed98efb0b8b01ddd294902fbf7ec956be  run1 stdout
003285105c30c8e5880153e6b5e9d74ed98efb0b8b01ddd294902fbf7ec956be  run2 stdout
003285105c30c8e5880153e6b5e9d74ed98efb0b8b01ddd294902fbf7ec956be  run3 stdout
```

- stdout 3 回 byte-identical（cmp で確認）・allPass=true・41 checks・失敗 0。
- script は自分の詳細 log.json を `__dirname/../output/log.json` に書き出す仕様。
  再生成 log.json の sha256:
  `f0c9a16e91d1e555cab015611d3095c1bcaad00a878bd34d49cef2d22364f231`
  = 出版 MANIFEST-sha256 記載値・byte-identical。
- summary 主要値: n0Pm1=116（b·(n−1) 規約・headline）・n0P=118（b·n 規約）・
  n0Sm1=182・n0S=184・totalCircles=633,708（K2529 交叉）。
- X2 変異実行が一時的に output/log.json を上書きしたが、無変異再実行で
  出版値に byte-identical 復元した（上の hash は復元後の再生成）。
