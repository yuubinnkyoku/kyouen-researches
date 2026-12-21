# q0-general-2150z: q0 族 box の全偶数 s 閉形式と順位

K2683 (s∈{2,4} 3分類) と同日 addendum を全偶数 s に一般化。
q0 族 {q0+, rung1 x鏡像対, rung k x鏡像対} の box が
4 種の閉形式に落ち、選択が位相 (cos Θ, Θ=(s+4)φ/2) と ep 符号で
完全決定されることを証明 (定理 QG)。
さらに s≥6 両分岐・s=4 ep<0 で box_q0 > minV を示し
(定理 RANK)、**q0 族はどの偶数 s でも第二値達成集合に属さない**
ことを確定した。

## 成果

- **定理 QG [PROVED]**: box_q0 の 4 閉形式
  (s=2: 2Mcosφ(sin3φ−cos3φ)、s=4 ep>0: 2Msin2φ、
  ep<0: M[(cosδ−sinδ)+(sin2φ+cos2φ)]、s≥6 ep>0: 2Mcosδ)。
  min-u スイッチは φ=π/(s+4) 交叉で s=4→s=6 境界にちょうど1回
  (= SHARP-core s≥6 境界の q0 族側機構)。
- **定理 RANK [PROVED]**: s≥6 両分岐・s=4 ep<0 で box_q0 > minV。
  s=4 ep<0 の順位は addendum 事前分析の符号誤りを機械検証が訂正
  (box > minV が正しい、addendum の D(T) 比較には影響なし)。
- **[COMPUTED]**: sweep 10310/10310 (BigInt 閉形式一致+順位)、
  enum-small 762/762 + enum-big 22/22 (完全列挙で
  D < second < box_q0 と K2682 第二値法則の独立再検証)、
  certify allOK (§5 定数の厳密有理数検証)。
  すべて決定性 2 回バイト一致。

## ファイル

- `proof.md` — 証明 (定理 QG/RANK・位相図・機械検証・既存成果との関係)
- `scripts/model.js` — 盤面モデル (1930z verbatim)
- `scripts/q0_general.js` — sweep / enum-small / enum-big / certify の 4 モード
- `outputs/*.json` — 検証出力 (md5 記録は proof.md §6)

## 実行方法

```bash
node scripts/q0_general.js sweep       # B<=60 A<=1200 gcd=1 偶数 s 2..30
node scripts/q0_general.js enum-small # s=6,8: B<=40 A<=400 / s=10: B<=25 A<=250 完全列挙
node scripts/q0_general.js enum-big    # s=12,14,16 サンプル完全列挙
node scripts/q0_general.js certify     # proof §5 定数の厳密有理数検証
```

依存: Node.js (BigInt 標準のみ)。

## 制約 (慣例開示)

repo checkout なし (check.py/build.py 未実施)、PC 到達不可、
11×11 空盤 UNKNOWN 不変、verdicts 不消費、手証明の形式検証未実施。
