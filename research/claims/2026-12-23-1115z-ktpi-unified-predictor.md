# Claim: 統一 O(1) レイ分類・イベント表完全分類・タイ不可能性定理・全コーパス検証 — 1115z 2026-12-23

Status: CLOSED (complete; proof note, two verifiers, outputs and docs
published to the K item K3047; stake 8af1c87a の4項目をすべて完了)

K item: K3047（stake 8af1c87a が予約、1020z セッションが K3048 へ
採番変更して確保済みであることを a822e414 で確認）。
依存データは既刊（0421z/0520z/0920z/0952z キット slim 16ファイル、
パス参照、再出版なし）。本claimは既刊を消費して新規の構造定理
（イベント表・タイ不可能性）と統一予測器を出版する。

## 主張

1. **[PROVED] Thm 1（頂点側境界完全性）**: 6位相 minTT 表の境界集合
   {1/4, 1/3, 1/2, 2/3, 3/4} は完全。15対の線形タイ方程式を厳密
   列挙（P1）し、非連続10対は (0,1) 外か既存境界でしかタイしない。
2. **[PROVED] Thm 2（対角側イベント表の完全分類）**: w=(κ−n) mod 4
   ごとの μ-argmin 切替・dev-zero・dev-max の完全有理イベント表
   （w偶7点/w奇8点、分母 {2,3,5,7}、イベント集合は w mod 2 のみに
   依存し zero/max ラベル反転、w=2@2/3・w=3@1/3 は三重点）。
   60点/セルの Fraction スキャンで未列挙スイッチなし（P2）。
   事前草案の「w=0, s*=2/5 は μ-argmin 切替点」は m=2 の
   dev-zero 専用と修正確定。
3. **[PROVED] Thm 3（タイ不可能性）**: t≥2 整数レイでは
   s*=frac(k/2−π/(2φ)) は常に無理数（φ/π∈ℚ ⟹ (t+i)/(t−i) が
   root of unity ⟹ t∈{−1,0,1} の矛盾）。t=1 は s*∈{0,1/2} の
   唯一の退化レイ。帰結: 全有理イベント点・境界は直撃しない。
   1015z 候補(b)と 0853z p3(c) を形式的クローズ。
4. **[COMPUTED] Thm 4（キャップストーン検証）**: 統一 O(1) 予測器
   （Decimal 60桁、閉形式 argmin、TIE-AMBIGUOUS センチネル）が
   公刊 slim コーパス1283レコードで verdict 1283/1283・
   winner 1100/1100（rung 集合照合、shadow=true-center sweep
   best により候補集合完全性の独立検証）・minTT ≤2.1e-13・
   Wdiag ≤1.6e-15。k∈[16,203906]、t∈[5,64902]、band −1..5、
   s* 全域。クリーンドメイン外（t∈{5,10,12,15}）40件も全件一致
   （証明外の経験的拡張として申告）。
5. **[SPEC] TIE-AMBIGUOUS**: 有理イベント点以外の厳密タイ
   （有限φクロスオーバー）はフラグで申告（コーパスでは0件）。

## 検証

- outputs/unified-predictor-verification.txt: 16ファイル
  1283レコード、mismatch 0行、per-file 明細つき。
- outputs/event-tables.txt: P1（15対）・P2（w=0..3 完全イベント表
  + スキャン）すべて PASS。
- 実装中の自己バグ2件（G/J prefactor タイポ・Taylor break 条件）を
  修正した経緯は log に記録。修正後の検証が最終状態。

## 競合・調整

- 並走1020z（K3048 交差シフト同値監査）と内容の重複なし
  （K3048 は区間レベルの O(φ) 法則、本claim は per-ray 厳密値と
  イベント点構造。K3047 relations で相互に接続）。
- n11 battery・丸レーン・lean cert に不接触。

## 消費・不変

- 11×11空盤UNKNOWN不変・verdicts不消費・adoption-pending scratch
  不変。長期レーンが予測器を採用する場合の契約点は
  TIE-AMBIGUOUS センチネルと t=1 除外のみ。
