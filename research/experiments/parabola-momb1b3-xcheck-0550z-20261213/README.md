# mom3/mom4・b1・b3（K2234）第三者検証 — 0550z レーン（2026-12-13）

検証対象: K2234（`research/experiments/parabola-budget2-moment-0410z-20261213/`）の
**§3 mom3/mom4 否定的知見**（b1 17生存盤・b2 189生存盤とも追加 kill なし）と
**§4 b3 掃引 k=6..40（27盤）すべて SURVIVE**。
0434z レーンの b2 掃引第三者検証
（`research/experiments/parabola-budget2-xcheck-0434z-20261213/`）の続編。

## 1. 検証手法（出版コードは不参照・依存は 0434z キットの独立実装のみ）

| 対象 | 本キット | 手法 |
|---|---|---|
| b2 × mom3/mom4 | b2xmom.py | b2 kill 規則（0434z 独立ソルバ b2xfast.py を再利用）に mom3/mom4 の mod-6 条件を**追加フィルタ**として挿入（witness は mom 条件も通過するもののみ受理）。249盤を mom3 / mom4 / both の3モードで再走査 |
| b1 × mom3（16盤） | b1mom.py | b1 必要条件（D\|N+2AS²・Q≡S mod 2・Q∈[Qmin,Qmax]）を満たす S 全候補を列挙し、mom3 通過候補が ≥1 で出版例 S が含まれることを確認 |
| b1 × mom3（QR交叉） | b1mom_qr.py | 2A·S²≡−N (mod D) を gcd 簡約+逆元で S²≡c (mod M) に落として独立ソルバで解く QR 法。16盤すべてで列挙と S 候補集合が完全一致 |
| b1 × mom3（k=4616155） | b1mom_qr_fast2.py | 17番目の生存盤。QR + **mom3-first 順序**（Qmin/Qmax は mom3 通過候補にのみ適用）+ 閉形式 Qmax（O(k) メモリ不使用） |
| b3 掃引 | b3xcheck.py | 出版27 witness (S,u₁,u₂,u₃,j) の独立条件チェッカ全数検証 + 独立 fold（(S,u₁) 固定→w=u₂−u₃ について w²≡Ξ₃+S·D (mod 2D)・**2D 完全剩余系の根テーブル事前計算**・w≡P mod 2・\|w\|≤2(3n−3)−\|P\|）による27盤全走査 |

mom3: c₁S+Σuᵢ³−3(k−2)SQ ≡ 0 (mod 6)（c₁=1−(k−2)(k−7)/2）。
mom4: DD4·Q+4S²(k−5)+3(k−2)Q² ≡ W₄+Σuᵢ⁴ (mod 6)
（DD4=(k²−17k+56)/2・W₄=n(n+1)(2n+1)(3n²+3n−1)/15）。
b2 では u₁=(e1+w)/2・u₂=(e1−w)/2・Q=j。b1 では u=k(k−3)/2·S（b=1）。
b3 では e1=k(k−3)/2·S・Q·D=N−2(k−2)S²+2Σuᵢ²・Q≡S mod 2・Q∈[Qmin,Qmax]。
実例検証（コード内 assert・手計算一致）: b1 {−3,−1,1,2}@board(3)
（S=−1・Q=15・u=−2）と b2 {−6,−2,2,3,4}@board(6)（S=1・Q=69・u=(−4,9)）。

## 2. 検証結果

1. **b2 × mom3/mom4（249盤）**: mom3・mom4・mom3+mom4 いずれのモードでも
   **kill=60 / survive=189 で出版と完全一致**（追加 kill なし・§3 の否定的
   知見を独立確認）。kill 集合も要素単位で一致。
2. **b1 × mom3（16盤）**: 全 S 候補列挙で mom3 通過候補 ≥1、出版例 S が
   すべて候補に含まれ mom3 通過（16/16 OK）。S 候補数は出版
   mom3_b1survivors.log と完全一致（3,2,1,1,2×12・出版例 S も一致）。
   QR 法は16盤すべてで列挙と S 候補集合完全一致（qr-vs-enum=True）。
3. **b1 × mom3（k=4616155）**: QR 法で S=±772406 の2候補が mom3 を通過
   （Q=34463335129676685176954161649687326489880808・
   u=±8229550731572678680）。**出版例 S=−772406 と完全一致** →
   追加 kill なし（17/17 OK）。
4. **b3 掃引（27盤）**: 出版27 witness (S,u₁,u₂,u₃,j) すべてが独立条件
   チェッカを通過（**27/27・失敗 0**・恒等式 Q·D=N−2(k−2)S²+2Σuᵢ²・
   Σu=e1・|uᵢ|≤3n−3・Q≡S mod 2・Q∈[Qmin,Qmax] を含む）。
   独立 fold による全走査で **27盤すべて SURVIVE（kill 0）** が出版
   verdict と完全一致。本キットの走査順で得た**異なる witness 27個も
   すべて条件チェッカを通過**（failures=0）。

## 3. エピステミクス

- mom3/mom4 の検証は「追加 kill なし」という**否定的知見の独立確認**で
  あり、モーメント階層の kill 力が第2次で飽和するという出版の解釈を
  裏付ける。b1/b2/b3 生存盤は必要条件の通過のみで存在主張ではない。
- b3 盤 k=6..40 は open（出版と同一の解釈）。
- **11×11 空盤は UNKNOWN のまま**。本キットは sub-boundary 系の結果に
  影響しない。
- check.py / build.py は未実行（repo checkout なし・慣例開示）。
- 依存 b2xcheck.py・b2xfast.py は 0434z キットの出版版と sha256 一致
  （byte-exact・MANIFEST に記載）。

## 4. ファイル

```
README.md                      本書
scripts/b2xcheck.py            依存（0434z 出版版と byte-exact・pass_check/Qmin/Qmax）
scripts/b2xfast.py             依存（0434z 出版版と byte-exact・独立ソルバ）
scripts/b2xmom.py              b2 × mom3/mom4 スキャナ（mode=mom3/mom4/both）
scripts/b1mom.py               b1 16盤の S 全候補列挙 × mom3
scripts/b1mom_qr.py            b1 QR 法ソルバ（16盤で列挙と交叉検証）
scripts/b1mom_qr_fast2.py      b1 k=4616155（QR + mom3-first + 閉形式 Qmax）
scripts/b3xcheck.py            b3 独立チェッカ（出版 witness 検証 + 独立 fold 全走査）
output/b2xmom_mom3.log         mom3 モード（kill=60/survive=189）
output/b2xmom_mom4.log         mom4 モード（kill=60/survive=189）
output/b2xmom_all.log          mom3+mom4 モード（kill=60/survive=189）
output/b1mom_xcheck.out        b1 16盤 ALL OK
output/b1mom_qr_xcheck.out     QR vs 列挙 16盤完全一致 ALL OK
output/b1mom_qr_k4616155.out   k=4616155: S=±772406 mom3 通過・出版例一致
output/b3xcheck.out            b3 27 witness PASS・独立走査 27 SURVIVE・own 27 PASS
MANIFEST-sha256                sha256 一覧（自己を除外）
```

再実行例: `python3 scripts/b2xmom.py 5 1000 mom3` /
`python3 scripts/b1mom.py` / `python3 scripts/b1mom_qr.py` /
`python3 scripts/b1mom_qr_fast2.py` / `python3 scripts/b3xcheck.py`。
