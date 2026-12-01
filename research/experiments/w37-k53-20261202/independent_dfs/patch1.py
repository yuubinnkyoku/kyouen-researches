import re
p = 'w37k53.c'
s = open(p, encoding='utf-8').read()
n = 0

def rep(a, b):
    global s, n
    assert a in s, a[:60]
    s = s.replace(a, b, 1)
    n += 1

rep("    unsigned char req[NL], cov[NL], cnt[NL], dom[NCLS];",
    "    unsigned char req[NL], cov[NL], cnt[NL], dom[NCLS];\n"
    "    unsigned char cost[NP];   /* covered non-spread lines through p */")

rep("static int g_forbid = 0;          /* rule (3) */",
    "static int g_forbid = 0;          /* rule (3) */\n"
    "static int g_mincb = 0;           /* rule (4): forced-future-waste bound */")

rep("""        } else {
            tpush(s, 0, l, 0);
            s->cov[l] = 1;
            s->u--;
            bremove(s, l);
        }""",
    """        } else {
            tpush(s, 0, l, 0);
            s->cov[l] = 1;
            s->u--;
            bremove(s, l);
            if (g_mincb) for (int z = 0; z < DEG; z++) s->cost[L[l][z]]++;
        }""")

rep("        case 0: s->cov[a] = 0; s->u++; bset(s, a, s->cnt[a]); break;   /* line was covered */",
    "        case 0: s->cov[a] = 0; s->u++;\n"
    "            if (g_mincb) for (int z = 0; z < DEG; z++) s->cost[L[a][z]]--;\n"
    "            bset(s, a, s->cnt[a]); break;   /* line was covered */")

rep("""    s->u = s->M;
    s->waste = 0;""",
    """    s->u = s->M;
    s->waste = 0;
    for (int p = 0; p < NP; p++) s->cost[p] = 0;
    if (g_mincb)
        for (int l = 0; l < NL; l++)
            if (!isSpread[l] && s->cov[l])
                for (int j = 0; j < DEG; j++) s->cost[L[l][j]]++;""")

rep("static int dfs(St *s);",
    """static int dfs(St *s);

/* Rule (4): a complete solution has final waste exactly W0, and every not yet assigned
 * class c, whatever point q in dom[c] it takes, adds at least
 * min_{p in dom[c]} cost[p] waste markers (cost[p] = non-spread lines through p already
 * covered by E or by assigned points, and coverage only grows).  Hence
 *     waste + sum_{c unassigned} min_{p in dom[c]} cost[p]  <=  W0
 * is necessary. */
static int minc_bound(St *s) {
    int lb = s->waste;
    for (int c = 0; c < NCLS; c++) {
        if (s->asg[c] >= 0) continue;
        unsigned d = s->dom[c];
        int mn = 99;
        while (d) {
            int pos = __builtin_ctz(d);
            d &= d - 1;
            int p = L[spreadLi[c]][pos];
            int v = s->cost[p];
            if (v < mn) mn = v;
        }
        lb += mn;
        if (lb > s->W0) return 0;
    }
    return 1;
}""")

rep("""    if (!propagate(s)) return 0;
    if (s->u == 0) { build_witness(s); s->found = 1; return 1; }""",
    """    if (!propagate(s)) return 0;
    if (g_mincb && !minc_bound(s)) return 0;
    if (s->u == 0) { build_witness(s); s->found = 1; return 1; }""")

rep("        g_forbid = (argc > base + 2) ? atoi(argv[base + 2]) : 0;",
    "        { int fl = (argc > base + 2) ? atoi(argv[base + 2]) : 0; g_forbid = fl & 1; g_mincb = (fl >> 1) & 1; }")

rep("    g_forbid = (argc > 10) ? atoi(argv[10]) : 0;",
    "    { int fl = (argc > 10) ? atoi(argv[10]) : 0; g_forbid = fl & 1; g_mincb = (fl >> 1) & 1; }")

rep('printf("DONE [%d,%d) SAT=%d UNSAT=%d TIMEOUT=%d wall_ms=%.0f forbid=%d\\n",\n           lo, hi, sat, unsat, tmo, (t1 - t0) * 1000.0, g_forbid);',
    'printf("DONE [%d,%d) SAT=%d UNSAT=%d TIMEOUT=%d wall_ms=%.0f forbid=%d mincb=%d\\n",\n           lo, hi, sat, unsat, tmo, (t1 - t0) * 1000.0, g_forbid, g_mincb);')

open(p, 'w', encoding='utf-8').write(s)
print("patched", n)
