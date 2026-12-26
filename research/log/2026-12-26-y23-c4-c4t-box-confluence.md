# 2026-12-26 y23 C4 box confluence PASS・C4t clip-47 tightness確定・C4t予想ずれ解決

**結論**: long-lane (2245z) 2成果。**K1258 は observed のまま**。**11×11 空盤は UNKNOWN のまま**。二石root {49,60}/{59,60}、S2 {59,60}、classes 1/2/4 は本成果と無関係に未解決。

## 1. 成果

1. **C4 (y=23, clip 48/sentinel 49, 11特徴タイプ): PASS。** 出版y=22機のbox_points(60)幾何をy=23行(x>=23)で実行、**556,699点**。identity (mex(opts23) vs cand23) **bad 0**、confluence **bad 0**、T/P述語の重なり **0 (y=23とy=22の両方)**、タイプ数 **465,939**。preflightの広幾何2,389,442点・C7の200k probeに加え、box幾何(深merge領域 x-z>=-60、低R領域 R-x>=-60 を含む)でも閉形式identityが成立。
2. **C4t (clip 47/sentinel 48 = 2y+1 tightness probe): violations 182、first (60,110,110)。**
   - **preflight report.mdが継承した予想ずれを解決**: unified-window logの「first (60,110,110)・violations=182」が**正確に正しい**。2026-11-23宣言の「first (60,108,108)」は**違反タイプですらない**(タイプ `0,0,0,0,0,48,0,48,-48,-48,-12`、値1、opts [0,0,2]、conflicting 72タイプのどれにも入らない)。
   - first violationのタイプクラスは2点: (58,106,106) 値1 opts [0,0,2] と (60,110,110) 値1 opts [0,0,0]。clip47では x-z=48 と x-z=50 がともにsentinel 48に潰れるが、clip48では分離する → **2y+2=48 がこのbox内でタイト**。
   - 違反系列の頭部: (60,110,110),(58,108,108),(56,106,106),(54,104,104),(52,102,102),(50,100,100),(0,50,50),(58,109,108),... 全182点はaudit-c4.json。

## 2. 手法

- box: (v0,v1,v3)=(x-z,R-x,R-x-z) 各[-60,60]、z>=0, x>=23, R>=1、v0外側→v1→v3内側の出版反復順序。
- タイプ: 出版11特徴 (x==23, z==0, z%2, x%2, R%2, clip(x-z), clip(R-x), clip(R-z), clip(R-x-z), clip(R-2x), clip(R-2z))。
- **メモリ有界な厳密confluence検査**(近似・ハッシュなし): 内部点(6つのclip生入力がすべて[-CL,CL]内)は3特徴が生座標v0,v1,v3そのものなのでタイプが(v0,v1,v3)と一対一 → 単独タイプで衝突しえない。飽和点のみ tnum*240+effect (< 2^53) をFloat64Arrayにパックしてソート → 同タイプグループ内で効果が2種以上あるタイプをconflictingとする → 出版反復順序の第2スイープでconflictingタイプのみregistryを再現し、出版機のfirst-violation定義と違反点カウントを完全再現。
- verify_y23_c4.jsの閉形式ブロック(MT〜c7Run)は出版verify_y23_c7.js (commit 8c360d7e) の前置とバイト同一(プログラム抽出・転写ゼロ)。

## 3. 検証

- 単一実行・決定論的・fail-closed。ゲート: clip sentinel spots、小域identity 24,705点 bad 0、C4期待値5ゲート、C4t期待値2ゲート、予言判定2ゲート。全PASSでexit 0、otherwise exit 1。
- サンドボックス内で構築と同じバイト列を実行し、全体PASS・全数値一致を確認後に出版。

## 4. 意味

- K1258 (y=23 fit) の証拠は拡大したが、**昇格判定はフル14-check機完了後**のまま。C4/C4tはobservedなfitへの追加検証とclip窓のタイトness確定。
- C4tの182違反はclip 47では11特徴タイプ機がconfluentでないことを示す。y=22機のC4t (clip45) と同型の結果であり、18族続行候補 2y+2 (y=23では48) が必要である見立てをbox内で支持。

## 5. 次の継承

- C8/C9 (y=23 boundary manifolds・v空間シェル、閉形式のみ、cand22逐語は出版済みc7/c4ファイルにあり)
- C1d出版切片アンカー (z=8/9/10/15/16/17 の6閉形式転写)
- C11r第三実装census消費、fail-closed改ざん電池、3回byte-identical
- C12 z=81..120 (ネイティブ正本)
- K1258 observed→proved昇格判定はフル14-check機完了後

## 6. 注意

- C4tのidentityは再計算していない(C4が同一box点集合でidentity bad 0を確認済みのため。C4tはconfluence専用)。
- violations_listは182点すべてをaudit-c4.jsonに収録。
- K1258 は observed のまま。11×11 空盤は UNKNOWN のまま。
