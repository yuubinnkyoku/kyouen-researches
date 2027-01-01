#!/usr/bin/env python3
"""Band-structure law verification for the CAPS cross-divisor t=0 column.

Self-contained: embeds the exact-integer engine (NumL_a / diff, identical to
scripts/engine.py and to the K8455 T17-EXACT kit engine) and recomputes the
whole census k=2..330 from scratch, then checks every law claimed in the
README. Fail-closed: any failed gate exits nonzero without writing a PASS
verdict.

Definitions (row offset j means a = k+j; sign of diff(k,0,a,v)):
  w(k)      = max r with diff(k,0,k+j,1) < 0 for all j in [1,r]
  depth2(k) = max r with diff(k,0,k+j,v) < 0 for all j in [1,r], v in {1,2}
  depth3(k) = max r with the same for v in {1,2,3}

Gates:
  G1  w law:      w(k) = floor(3(k-1)/13) + [k in {9,18}]  on [6,330];
                  w(k) = 1 on [2,5].
  G2  w jump set: jumps of the census equal jumps of the closed-form law
                  (mod-13 residue classes {1,6,10} from k=14, plus the two +1
                  exceptions at 9 and 18, which absorb the formula jumps at
                  10 and 19).
  G3  depth2 law: floor((7k-25)/47) on [11,110]; floor((7k-26)/47) on [111,330]
                  (single phase shift at k=111); depth2(k)=1 on [3,10]; 0 at k=2.
  G4  depth2 onset set on [17,330] matches the mod-47 residue classes
                  {17,24,31,38,44,4,11} pre-shift, {18,24,31,38,44,4,11} post-shift.
  G5  depth3 law: floor((2k-29)/33) on [31,330]; small-k regime
                  depth3(3)=depth3(4)=1, depth3=0 on {2} U [5,30].
  G6  no holes: for k in [2,70] no v=1-negative row beyond the band inside the
                  full 18-row window; for k in [71,330] the 3 rows past the band
                  end are v=1-clean.
  G7  cross-check pins against K8455/K8456 exact values (k=17 x6, k=18 x4,
                  d23(28,1), d27(33,1)) and the Addendum 2 boundary pins
                  (k=261 band end/last row, depth2 onset 265/266 j=39,
                  depth3 onset 261/262 j=15) and this kit's boundary pins
                  (k=43/44 wave onset, k=111/112 phase shift, k=196 w and
                  depth3 boundaries, small-k v=3 pins). Pins are computed via
                  the direct (non-table) diff path.
  G8  output determinism: canonical JSON md5 printed; two consecutive runs
                  must agree (checked by the caller; the script itself is
                  deterministic - no time, no randomness).

Performance note (Addendum 2): the census is accelerated by a shared in-memory
NumL table (a in [3,410], v in {1,2,3}, t in [0,330]); every value is an exact
integer from the same embedded engine, only evaluation is memoized. The
k <= 260 subset is byte-identical to the Addendum 1 verification (canonical
md5 2a1a457c6232089c8e439211e50fef08 at K_MAX=260). ~2.5 min total.

Usage: python3 verify_bandlaws.py   (writes ../output/bandlaws_verification.json)
"""
import json
import hashlib
import os
import sys
from math import comb

# ---------------- embedded exact engine (verbatim from the T17 kit) ---------
def prodr(xs):
    r = 1
    for x in xs:
        r *= x
    return r

def NumL_a(a, t, v):
    N = t * (v + 1); tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    return 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6

def diff(k, t0, a, v):
    return sum((-1) ** (k - j) * comb(k, j) * NumL_a(a, t0 + j, v)
               for j in range(k + 1))

def sign(d):
    return -1 if d < 0 else (0 if d == 0 else 1)

# ---------------- census recomputation -------------------------------------
K_MIN, K_MAX = 2, 330
ROW_CAP_SMALL = 18   # full window for k <= 70
T_MAX = K_MAX
A_LO, A_HI = 3, K_MAX + 80

def census():
    tab = {}
    for a in range(A_LO, A_HI + 1):
        for v in (1, 2, 3):
            tab[(a, v)] = [NumL_a(a, t, v) for t in range(0, T_MAX + 1)]
    coefs = {k: [(-1) ** (k - j) * comb(k, j) for j in range(k + 1)]
             for k in range(K_MIN, K_MAX + 1)}

    def tdiff(k, a, v):
        c = coefs[k]
        tv = tab[(a, v)]
        s = 0
        for j in range(k + 1):
            s += c[j] * tv[j]
        return s

    per_k = {}
    for k in range(K_MIN, K_MAX + 1):
        w = d2 = d3 = 0
        if k <= 70:
            rows = {}
            for a in range(k + 1, k + 1 + ROW_CAP_SMALL):
                rows[a - k] = [sign(tdiff(k, a, v)) for v in (1, 2, 3)]
            j = 1
            while rows[j][0] == -1:
                w += 1
                if rows[j][1] == -1:
                    d2 += 1
                    if rows[j][2] == -1:
                        d3 += 1
                j += 1
            holes = [j for j in range(w + 2, ROW_CAP_SMALL + 1) if rows[j][0] == -1]
        else:
            rows = {}
            a = k + 1
            while True:
                if a > A_HI:
                    raise RuntimeError("row overflow k=%d a=%d" % (k, a))
                s = [sign(tdiff(k, a, v)) for v in (1, 2, 3)]
                rows[a - k] = s
                if s[0] == -1:
                    w += 1
                    if s[1] == -1:
                        d2 += 1
                        if s[2] == -1:
                            d3 += 1
                else:
                    break
                a += 1
            holes = []
            for extra in (1, 2, 3):
                if sign(tdiff(k, k + w + extra, 1)) == -1:
                    holes.append(w + extra)
        per_k[k] = {"w": w, "depth2": d2, "depth3": d3, "holes": holes}
    return per_k

# ---------------- gates ------------------------------------------------------
def main():
    per_k = census()
    failures = []
    checks = 0

    def check(name, cond, detail=""):
        nonlocal checks
        checks += 1
        if not cond:
            failures.append((name, detail))

    # G1 w law
    for k in range(K_MIN, K_MAX + 1):
        if 2 <= k <= 5:
            check("G1-small", per_k[k]["w"] == 1, "k=%d w=%d" % (k, per_k[k]["w"]))
        else:
            expect = (3 * (k - 1)) // 13 + (1 if k in (9, 18) else 0)
            check("G1", per_k[k]["w"] == expect,
                  "k=%d w=%d expect=%d" % (k, per_k[k]["w"], expect))

    # G2 w jump set: jumps of the census equal jumps of the closed-form law
    # (mod-13 residue classes {1,6,10} from k=14, plus the two +1 exceptions
    # at 9 and 18, which absorb the formula jumps at 10 and 19).
    def w_law(k):
        if 2 <= k <= 5:
            return 1
        return (3 * (k - 1)) // 13 + (1 if k in (9, 18) else 0)
    jumps = [k for k in range(K_MIN + 1, K_MAX + 1) if per_k[k]["w"] > per_k[k - 1]["w"]]
    pred = [k for k in range(K_MIN + 1, K_MAX + 1) if w_law(k) > w_law(k - 1)]
    check("G2", jumps == pred, "jumps=%s pred=%s" % (jumps, pred))

    # G3 depth2 law
    for k in range(K_MIN, K_MAX + 1):
        if k == 2:
            expect = 0
        elif 3 <= k <= 10:
            expect = 1
        elif 11 <= k <= 110:
            expect = (7 * k - 25) // 47
        else:
            expect = (7 * k - 26) // 47
        check("G3", per_k[k]["depth2"] == expect,
              "k=%d d2=%d expect=%d" % (k, per_k[k]["depth2"], expect))

    # G4 depth2 onset set
    on2 = [k for k in range(17, K_MAX + 1) if per_k[k]["depth2"] > per_k[k - 1]["depth2"]]
    pre = {k for k in range(17, 111) if k % 47 in (17, 24, 31, 38, 44, 4, 11)}
    post = {k for k in range(111, K_MAX + 1) if k % 47 in (18, 24, 31, 38, 44, 4, 11)}
    check("G4", on2 == sorted(pre | post), "on2=%s" % on2)

    # G5 depth3 law
    for k in range(K_MIN, K_MAX + 1):
        if k in (3, 4):
            expect = 1
        elif k == 2 or 5 <= k <= 30:
            expect = 0
        else:
            expect = (2 * k - 29) // 33
        check("G5", per_k[k]["depth3"] == expect,
              "k=%d d3=%d expect=%d" % (k, per_k[k]["depth3"], expect))

    # G6 no holes
    for k in range(K_MIN, K_MAX + 1):
        check("G6", per_k[k]["holes"] == [], "k=%d holes=%s" % (k, per_k[k]["holes"]))

    # G7 pins
    pins = [
        (17, 18, 1, -67841902168418746368000),
        (17, 18, 2, -37210599001745649672192000),
        (17, 19, 1, -2348501308278665379840000),
        (17, 19, 2, -255190634416747329011712000),
        (17, 20, 1, -41800464857986089615360000),
        (17, 21, 1, 291907528030707127418880000),
        (18, 19, 1, -3123924351481752698880000),
        (18, 20, 2, -57972437978722801874436096000),
        (18, 22, 1, -3751170889395244766330880000),
        (18, 22, 2, 3757427911788067441929517793280000),
        (23, 28, 1, -816174030675885199449135399095500800000),
        (27, 33, 1, -776798316398030860995546795275597119488000000000),
        (3, 4, 3, -3672),
        (5, 6, 3, 224640),
        (261, 321, 1, -575071045419434160880649246300530868168835193667477602801166989834555170497986504021942427088254049665646793812706394141303550119816558554680873973168130124617769470559816094759704644368977180113798916591404802834450911866373276560627780628527108559467897189428732880169390098345723725087839344058054067516207288485065073039094281161673000792882716001301419515657461260363150880618776514387394760688303396499792475507231312441506968871114849872169785568938542034221285889880393353073099371308315162913887221473486320526606716559509502821433454578046586596771788087789620936308079081248757198143080620448949108270706876040777972377848667559494665157320009122645262453460041459391616286543653736942982481838080000000000000000000000000000000000000000000000000000000000000000000000000000000),
        (261, 322, 1, 18138966772846292456458110366137153568705077717295576900057106465614000261234909233309219081425059531987650952773680321999902257343227287123977317299075645637492608709332260501724756921852114345774819332310912135082924128433905908372216028803411383249834039738603686078650423223383570530241031111981460797734086059009809560267961300901478803584876825094623723022484380617922978981549395977431214224985194105196154295043195891016793108744221370446672282612537063707503235110911406620786852650803004513723437732530536775602680762461813874486508585413022811231922358653193880788886083800517433943197261478586647078181773393526966332865383825992555739928289721018831352330491340436814643909327196993940627172779622400000000000000000000000000000000000000000000000000000000000000000000000000000000),
        (261, 276, 3, 4826628964077434206568622965345300887658090263545858125702509655492713129077786151273697795076671708091310106477190836345858603043685895593713690526258071051316957356976661113570683114205497289404472071196015983713552987639157432366987532594677398362988673280460034653252825848705700507376473517570744915362401524275997844844420811008555738879915912484025570516627247983546952226706797823433110516097384132329731558762176179649204358323595574158374783447020123285953889799775524235487692890546834847047016370076369996348337336984262350676972399002097973030158742239338036984796155985186502324805425318490705345764303644300913498401864484406581812269521774226157999226880000000000000000000000000000000000000000000000000000000000000000000000),
        (262, 277, 3, -757879928129710094931916297940097734350582192632126183509212765329185589941139470570425884325655921653697234636419940708732377037209267257799233674848393768186679896013158285081481685938258015102467565182493561589977701478999596364735620605972787808911686221484608334581322505452573921143714835476623971623730328045831685339106628611761776941238530508091789280331216889642472717661049221804410371951078819382007757775337782250262477256093466934509845275073933999738612015590033966474393382796775836989551099003778011647084676448779849212488084638642281858434258435909526463797431522945834735395837310104300686810656008295298005055329271194612800098985608693030259152052551680000000000000000000000000000000000000000000000000000000000000000000),
        (265, 304, 2, 636052954205811975835222358185320336445843525124455692139236649401771699929459981101099953588268332079587523857770616440469318218133130352116500153898252698589395028813660575699773761202761117880262745025180396743973873107527492435154541020209221045700843570954398453305893949138155632762233826301442431741056509624755300128658791880758675486321082163277933824842781629642607956673665693542551215124675689467597770073405572767443489840904254873194927120762517032122014079924725674183527734992816003156498048932402160116805695358986719637967769866639345567639365750791788994115888199824856988779879463321999870344915410110985791173597606420711447325469801977927910889640759129968591596381608658503011948818417069690401587200000000000000000000000000000000000000000000000000000000000000000000000000000),
        (266, 305, 2, -842037605002432979837720684707453004640717403652990050339713844249990958848615099102721265798116264866703498121565283717562675099058711554579603144212822012529192920535168653617462731898409235614907635308723707485353806428641328706360402536263989553293187626066457188231703539333314466606426358851359556659285341763800884528562705429581253914648503593822632533451803036408698915264080394913486519548225520167359715968320669960695537986370382087723046433142829053013845175508453474888411347705459358886931421232496216733880824356028920603477417622457562071031037669863969075653314373957092570406840091316565293512802659810081784269825880026718872109306089669956144914534573841227366720825877727505077536301982462371629126123520000000000000000000000000000000000000000000000000000000000000000000000000000),
    ]
    sign_pins = [
        (43, 49, 2, +1), (44, 50, 2, -1),
        (111, 127, 2, +1), (112, 128, 2, -1), (112, 127, 2, -1),
        (196, 241, 1, -1), (196, 242, 1, +1),
        (196, 207, 3, -1), (196, 208, 3, +1),
    ]
    for (k, a, v, want) in pins:
        got = diff(k, 0, a, v)
        check("G7-pin", got == want, "d%d(%d,%d)=%d want=%d" % (k, a, v, got, want))
    for (k, a, v, want) in sign_pins:
        got = sign(diff(k, 0, a, v))
        check("G7-sign", got == want, "sign d%d(%d,%d)=%d want=%d" % (k, a, v, got, want))

    # assemble output
    out = {
        "meta": {
            "kit": "caps-m4row-bandlaws-20270101",
            "k_range": [K_MIN, K_MAX],
            "engine": "embedded NumL_a/diff (exact integers), identical to K8455 kit",
            "gates": ["G1 w-law", "G2 w-jump-set", "G3 depth2-law",
                      "G4 depth2-onset-set", "G5 depth3-law", "G6 no-holes",
                      "G7 pins+signs x29", "G8 determinism (canonical md5)"],
        },
        "verdict": "PASS" if not failures else "FAIL",
        "checks": checks,
        "failures": [{"gate": g, "detail": d} for g, d in failures],
        "derived": {
            "w_jumps": jumps,
            "depth2_onsets": on2,
            "depth3_onsets": [k for k in range(31, K_MAX + 1)
                              if per_k[k]["depth3"] > per_k[k - 1]["depth3"]],
            "w_law_exceptions": [9, 18],
            "depth2_phase_shift_at": 111,
        },
        "k": {str(k): per_k[k] for k in range(K_MIN, K_MAX + 1)},
    }
    blob = json.dumps(out, sort_keys=True, separators=(",", ":"))
    md5 = hashlib.md5(blob.encode()).hexdigest()
    out["meta"]["canonical_md5"] = md5
    dest = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "..", "output", "bandlaws_verification.json")
    with open(dest, "w") as f:
        f.write(json.dumps(out, indent=1, sort_keys=True) + "\n")
    print("verdict:", out["verdict"])
    print("checks:", checks, " failures:", len(failures))
    for g, d in failures[:20]:
        print("FAIL:", g, d)
    print("canonical md5:", md5)
    sys.exit(0 if not failures else 1)

if __name__ == "__main__":
    main()
