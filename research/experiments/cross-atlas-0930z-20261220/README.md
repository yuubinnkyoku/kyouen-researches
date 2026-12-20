# CROSS-ATLAS kit (fast lane s11 0930z, 2026-12-20)

CROSS-ATLAS: 鏡像条件付き形式の交差 (cross) の k=5..14 系統的局所化 +
ピン横断非対称 (cross-window pin asymmetry) の測定。[COMPUTED]。

## 背景・目的

- K2710/K2715/K2716/K2717 の prescan で、rank 階段を生む条件付き形式の
  うち鏡像対 **+f_{2K−2}+1 (ep− 側)** と **+g_{2K−2}+1 (ep+ 側)** に注目し、
  「cross (form 値 = pin 値の t) は窓のどこにあるか」を k=5..14 で
  正確に局所化する。
- K2715 次課題 3 (0830z log) の遡及的問い: **k=11 で初めて現れた ep+ 低 t 側
  条件付き +g_{2K−2}+1 は、k≤10 では B≤20 prescan の網羅漏れか、それとも
  本物の位相転移か。**
- K2717 次課題 3 (ep+ 条件付きの k=8..13 遡及集計) の cross 部分を先取り。
- 併せて、K2712 (ep− 構造) と K2713 (ep+ の S± ブリッジ) を横断する
  「他側ピンの達成者数」を k=12 両窓全 spot で測定した。

## 構成

- `crossatlas.js` — 両窓 (ep−/ep+) の鏡像条件付き cross の Stern-Brocot
  局所化 (幅 < 1e-9・BigInt 符号評価)。KMIN=5 KMAX=14 が正準実行。
  EXTENDED=1 KMIN=6 KMAX=12 で窓の 1 幅下までの拡張走査。
  **注意 (開示)**: v1 は `process.env.KMIN || 6` を数値化せず文字列比較
  `("5" <= "13")` でループが空回りするバグがあった (既定値 6..12 は数値
  リテラルなので気づかず、KMIN/KMAX 指定時のみ発生)。parseInt 修正済み。
- `wideprobe.js` — ep+ 形式 +g_{2K−2}+1 の広域走査 t ∈ [2, 窓上端]
  (B≤60・t 昇順ソート・符号変化ごとに Stern-Brocot 局所化)。
  k=6..14 でバンド [c1, c2] を同定。
- `prescan22.js` — 当セッションで独立に作成した k=12 (s=22) 全窓 prescan
  (v2)。**並走 0830z セッションの task 8 (K2716) と完全重複していたことが
  push 前確認で発覚**。本 kit では K2716 の複製としては再出版せず、
  K2716 に含まれない **otherPin 測定** (他側ピン達成者数・剛構造) の
  計測器として収録する。集計値は K2716 と全項目一致 (独立複製・下記)。
  **開示**: v1 には side マッチングのバグがあった (`'epplus'` vs `'ep+'`
  比較で ep+ 走査が誤って ep− ピンを計測)。v2 で修正。v1 の誤計測は
  v2 では「otherPin 測定」として意図的に再取得した。
- `xcheck22.js` — 独立実装 (再帰組合列挙 + model.js box5) による 4 spot
  完全再計算。
- `survivorcheck.js` — ピン横断サバイバー法則の検証 (k=6..13 各 1 ep+ spot
  + 1 ep− spot・C(4K+2,5) 完全列挙)。サバイバー数 4·C(K−2,3)・rung
  (K−2) 含有グループ全滅・{1,1,K,K} 消滅・middle rungs ∈ 2..K−3・
  逆方向 0・S± = 2 を全 K で検証。
- `model.js` — model_points/box5/cipow (既存 kit と verbatim)。

## 正準実行

```
KMIN=5 KMAX=14 node crossatlas.js > outputs/crossatlas.json
EXTENDED=1 KMIN=6 KMAX=12 node crossatlas.js > outputs/crossatlas-ext.json
KMIN=6 KMAX=14 node wideprobe.js > outputs/wideprobe.json
MAXB=20 node prescan22.js > outputs/prescan22-full.json   # otherPin 測定付き
node xcheck22.js > outputs/xcheck22.json
KMIN=6 KMAX=13 node survivorcheck.js > outputs/survivorcheck.json
```

`outputs/otherpin22.json` は prescan22 v2 実行からの otherPin 部分の
抽出 (per-spot count・剛構造不変量)。`outputs/prescan22.json` は出版しない
(K2716 の s22-prescan-0830z kit が正本。本 kit の実行分は集計値が全項目
一致した独立複製として log に記録)。

## 結果 (要約・詳細は K2718)

1. **ep− 形式 +f_{2K−2}+1**: k=5..14 の全窓で cross は窓内。
   相対位置 (窓幅で正規化) は 0.6460, 0.5371, 0.4593, 0.4011, 0.3559,
   0.3198, 0.2904, 0.2659, 0.2452, 0.2274 (k=5..14) と**厳密単調減少**
   (10 点)。cross の t 値: 5.235481, 6.486055, 7.742759, 9.003430,
   10.266806, 11.532103, 12.798814, 14.066593, 15.335198, 16.604456。
   k=10 の 11.532103 は K2710 の「< 11.6」と整合、k=12 の 14.066593 は
   K2716 の bracket (14.0625, 14.0667) と整合。
2. **ep+ 形式 +g_{2K−2}+1**: k≤10 では窓内に cross なし (**位相転移は本物**)。
   - k=6, 7: 広域 [2, 窓上端] に cross なし (形式は全域で pin 上方)。
   - k=8, 9, 10: 窓の下にバンド [c1, c2] = [6.69685, 8.20048] /
     [7.09080, 9.68016] / [7.59575, 11.05684] (形式は (c1, c2) で pin 下方)。
     k=10 の c2 は窓下端のわずか 0.054 下。
   - k=11: c2 = 12.395698 が窓内に侵入 (相対位置 0.0266)。以後
     0.1636 (k=12)・0.2655 (k=13)・0.3446 (k=14) と**厳密単調増加**で
     窓の深部へ。c1 は 8.14435 / 8.71671 / 9.30395 / 9.90128 と単調増加
     するが常に窓の下。
   - K2717 の相対位置推定 (0-4%→16-19%→19-35%) は正確値
     2.66%→16.36%→26.55% に精密化。
3. **ピン横断非対称 (k=12・otherPin 測定)**:
   - ep+ 窓 (42 spot): ep− ピン +g2+g24 の達成者数は **480 = 4·C(10,3)**
     で窓内定数・剛構造 (poleOne 72/極・poleNone 336 = 84 group × 4・
     全 group size 4・group key は spot 不変)。
   - ep− 窓 (39 spot): ep+ ピン +f24+g24 の達成者数は **0** (全 spot)。
   - K2713 の S± ブリッジ (ep+ ピンは ep+ 窓で 2 達成・S± は ep− 窓で
     ep− ピンを達成) と合わせると、**旧ピンの達成族は境界を越えて 480 個
     生存するが、新ピンは他側窓に達成者 0** という非対称が確定。
     480 = 4·C(K−2,3) は K2712 則の ep− poleNone 成分数と同値。
4. **k=14 (s=26) 事前登録** (次回 S26-PRESCAN 用・K2717 次課題 1 への
   cross 側の追加登録):
   - ep+ 窓 (16.213266, 16.531971) 40 spot / ep− 窓 (16.531971, 16.850661)
     44 spot (B≤20)。
   - +g26+1 cross = 16.323097 (相対位置 0.3446) → **below は 15/40 spot**
     (below 数系列 1→7→5→15)。
   - +f26+1 cross = 16.604456 (相対位置 0.2274) → **above (conditional
     below-pin) は 33/44 spot**。
   - 他の K2717 Notes 登録値 (q0count(ep−) = 4·C(13,3)+2 = 1458・ep+ 2・
     達成値 2k²−5 = 387・MIN-FAMILY ep− = −f24+f28 / ep+ = +g24−g28・
     minCount 4) と整合 (cross 側の追加登録のみ本 kit 由来)。

5. **サバイバー法則 (SURVIVOR-LAW・k=6..13・8 点・K2720)**:
   ep+ 窓 spot で旧ピン +g2+g_{2K} の達成族は **4·C(K−2,3) 個**
   (16/40/80/140/224/336/480/660・K=6..13) で、ep− 窓の自族
   (4·C(K−1,3)+2) から **rung (K−2) を含む全グループと特別
   poleOne キー {1,1,K,K} を除いた部分族** (middle rungs ∈ 2..K−3):
   poleOne {1,1,x,K}/{1,a,b,K}・poleNone {1,1,a,b,K}/{1,a,b,c,K}
   (全グループ size 4・キーは自族の部分集合)。数値 4·C(K−2,3) は
   Pascal 恒等式 (K−4)+2C(K−4,2)+C(K−4,3) = C(K−2,3) で説明され、
   K2712 則の poleNone 成分数との同値は偶然ではない。逆方向
   (ep− 窓での新ピン達成) は全 K で 0。ep+ 窓での自ピン達成は S± の 2。
   消滅 rung K−2 は MIN-FAMILY (f_{2K}−f_{2K−4}) の相手 rung と一致。

## 独立複製 (K2716 との一致)

本セッションの prescan22.js v2 (独立作成・同一 model.js) の集計値は
K2716 (s22-prescan-0830z kit) と全項目一致: q0count 662/2・達成値 283・
MIN-FAMILY −f20+f24 / +g20−g24 (minCount 4)・always 143/140・条件付き
4/1 (+f22+1 33/39・+g6+f18 31/39・+g16+f18 28/39・−f4+g6 16/39・
+g22+1 7/42)・rank 階段 144+#below / 141+#below。xcheck22.js は
4 spot (ep− 57/4・14/1、ep+ 55/4・111/8) で exact 一致。

## 決定性

`outputs/determinism.txt` 参照 (crossatlas 2 回 byte 一致・wideprobe 2 回
byte 一致・crossatlas-ext 2 回 byte 一致・prescan22 2 回 elapsedMs 除き
一致・xcheck 単回)。

## エピステミック状態

[COMPUTED] (有限 k=5..14・有理 spot 有限走査。全称主張なし)。
cross の「単調移動」は 10 点の有限観察で、法則としては未証明。
11×11 空盤 UNKNOWN (不変)。verdicts 不消費。check.py/build.py 未実施
(repo checkout なし・慣例開示)。
