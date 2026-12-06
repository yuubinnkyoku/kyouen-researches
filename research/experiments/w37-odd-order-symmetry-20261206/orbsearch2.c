/* orbsearch2.c -- exhaustive 0/1 solution of
 *        sum_{chosen orbits O} |O cap L| = M   for every constraint L
 *        sum_{chosen orbits O} |O|       = SZ  (optional, --size SZ)
 * DFS over orbits with forced-move pruning and a cardinality bound.
 *
 * The size constraint is logically implied by the line constraints (summing
 * them gives 8|S| = M*NL, i.e. |S| = M(q^2+1)/2 for this geometry) whenever
 * every point lies on the same number of lines, so adding it never changes the
 * solution set; it only prunes.
 *
 * Build: gcc -O2 -o orbsearch2 orbsearch2.c
 * Usage: ./orbsearch2 <orbinc.txt> <M> [--size SZ] [--max-nodes N] [--list]
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAXK 512
#define MAXL 512

static int K, NL, M;
static int c[MAXK][MAXL], sup[MAXK + 1][MAXL], need[MAXL];
static int osize[MAXK], osup[MAXK + 1], SZ = 0, DEG = 8;
static long long nodes, sols, maxnodes = 0;
static int chosen[MAXK], nch, listall = 0;
static int stopflag = 0;

static void record(void){
    sols++;
    if (listall && sols <= 20){
        printf("SOL");
        for (int i = 0; i < nch; i++) printf(" %d", chosen[i]);
        printf("\n");
    }
}

static void dfs(int i, int taken){
    if (stopflag) return;
    nodes++;
    if (maxnodes && nodes > maxnodes){ stopflag = 1; return; }
    if (SZ){
        if (taken > SZ) return;
        if (taken + osup[i] < SZ) return;
    }
    int allz = 1;
    for (int l = 0; l < NL; l++) if (need[l]) { allz = 0; break; }
    if (allz){
        if (!SZ || taken == SZ) record();
        return;
    }
    if (i == K) return;
    int must_take = 0, must_skip = 0;
    for (int l = 0; l < NL; l++){
        int nd = need[l], sp = sup[i][l];
        if (nd < 0 || nd > sp) return;
        if (nd > 0 && nd == sp && c[i][l] > 0) must_take = 1;
        if (nd == 0 && c[i][l] > 0) must_skip = 1;
    }
    if (must_take && must_skip) return;
    if (must_skip){ dfs(i + 1, taken); return; }
    if (must_take){
        for (int l = 0; l < NL; l++) need[l] -= c[i][l];
        chosen[nch++] = i;
        dfs(i + 1, taken + osize[i]);
        nch--;
        for (int l = 0; l < NL; l++) need[l] += c[i][l];
        return;
    }
    dfs(i + 1, taken);
    if (stopflag) return;
    for (int l = 0; l < NL; l++) need[l] -= c[i][l];
    chosen[nch++] = i;
    dfs(i + 1, taken + osize[i]);
    nch--;
    for (int l = 0; l < NL; l++) need[l] += c[i][l];
}

int main(int argc, char **argv){
    if (argc < 3){ fprintf(stderr, "usage: %s orbinc M [--size SZ] [--max-nodes N] [--list]\n", argv[0]); return 2; }
    FILE *f = fopen(argv[1], "r");
    if (!f){ perror(argv[1]); return 1; }
    if (fscanf(f, "%d %d", &K, &NL) != 2) return 1;
    if (K > MAXK || NL > MAXL){ fprintf(stderr, "too big\n"); return 1; }
    for (int i = 0; i < K; i++) for (int l = 0; l < NL; l++)
        if (fscanf(f, "%d", &c[i][l]) != 1) return 1;
    fclose(f);
    M = atoi(argv[2]);
    for (int i = 3; i < argc; i++){
        if (!strcmp(argv[i], "--max-nodes")) maxnodes = atoll(argv[++i]);
        else if (!strcmp(argv[i], "--size")) SZ = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--deg")) DEG = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--list")) listall = 1;
    }
    /* every element lies on exactly DEG constraints, so sum_l c[i][l] = DEG*|orbit|;
       DEG is passed with --deg (default 8 for W(3,7)). */
    for (int i = 0; i < K; i++){
        long long s = 0;
        for (int l = 0; l < NL; l++) s += c[i][l];
        if (s % DEG) {
            fprintf(stderr, "orbit %d: incidence sum %lld not divisible by %d\n", i, s, DEG);
            return 3;
        }
        osize[i] = (int)(s / DEG);
        if (osize[i] <= 0) return 3;
    }
    for (int l = 0; l < NL; l++) need[l] = M;
    for (int l = 0; l < NL; l++) sup[K][l] = 0;
    for (int i = K - 1; i >= 0; i--) for (int l = 0; l < NL; l++)
        sup[i][l] = sup[i + 1][l] + c[i][l];
    osup[K] = 0;
    for (int i = K - 1; i >= 0; i--) osup[i] = osup[i + 1] + osize[i];
    dfs(0, 0);
    printf("{\"K\":%d,\"NL\":%d,\"M\":%d,\"size\":%d,\"nodes\":%lld,\"solutions\":%lld,\"complete\":%s}\n",
           K, NL, M, SZ, nodes, sols, stopflag ? "false" : "true");
    return 0;
}
