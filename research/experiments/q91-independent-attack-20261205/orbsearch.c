/* orbsearch.c -- exhaustive 0/1 solution of
 *        sum_{chosen orbits O} |O cap L| = M     for every line L
 * which is exactly the set of M-ovoids invariant under a cyclic group whose
 * point orbits are the given ones.
 *
 * DFS over orbits (skip / take) with
 *   - need[l] < 0                    -> prune
 *   - need[l] > supply[i][l]         -> prune
 *   - need[l] == supply[i][l] > 0 and c[i][l] > 0 -> orbit i is forced
 *   - need[l] == 0 and c[i][l] > 0   -> orbit i is forbidden
 * so the enumeration is complete; node counts are reported.
 *
 * Build: gcc -O2 -march=native -o orbsearch orbsearch.c
 * Usage: ./orbsearch <orbinc.txt> <M> [--max-nodes N] [--list]
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAXK 512
#define MAXL 512

static int K, NL, M;
static int c[MAXK][MAXL], sup[MAXK + 1][MAXL], need[MAXL];
static long long nodes, sols, maxnodes = 0;
static int chosen[MAXK], nch, listall = 0;
static int stopflag = 0;
static int total_supply[MAXL];

static int allzero(void){
    for (int l = 0; l < NL; l++) if (need[l]) return 0;
    return 1;
}

static void record(void){
    sols++;
    if (listall && sols <= 20){
        printf("SOL");
        for (int i = 0; i < nch; i++) printf(" %d", chosen[i]);
        printf("\n");
    }
}

static void dfs(int i){
    if (stopflag) return;
    nodes++;
    if (maxnodes && nodes > maxnodes){ stopflag = 1; return; }
    if (allzero()){ record(); return; }
    if (i == K) return;
    int must_take = 0, must_skip = 0;
    for (int l = 0; l < NL; l++){
        int nd = need[l], sp = sup[i][l];
        if (nd < 0 || nd > sp) return;
        if (nd > 0 && nd == sp && c[i][l] > 0) must_take = 1;
        if (nd == 0 && c[i][l] > 0) must_skip = 1;
    }
    if (must_take && must_skip) return;
    if (must_skip){ dfs(i + 1); return; }
    if (must_take){
        for (int l = 0; l < NL; l++) need[l] -= c[i][l];
        chosen[nch++] = i;
        dfs(i + 1);
        nch--;
        for (int l = 0; l < NL; l++) need[l] += c[i][l];
        return;
    }
    dfs(i + 1);
    if (stopflag) return;
    for (int l = 0; l < NL; l++) need[l] -= c[i][l];
    chosen[nch++] = i;
    dfs(i + 1);
    nch--;
    for (int l = 0; l < NL; l++) need[l] += c[i][l];
}

int main(int argc, char **argv){
    if (argc < 3){ fprintf(stderr, "usage: %s orbinc M [--max-nodes N] [--list]\n", argv[0]); return 2; }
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
        else if (!strcmp(argv[i], "--list")) listall = 1;
    }
    for (int l = 0; l < NL; l++) need[l] = M;
    for (int l = 0; l < NL; l++) sup[K][l] = 0;
    for (int i = K - 1; i >= 0; i--) for (int l = 0; l < NL; l++)
        sup[i][l] = sup[i + 1][l] + c[i][l];
    for (int l = 0; l < NL; l++) total_supply[l] = sup[0][l];
    /* quick global check */
    int bad = 0;
    for (int l = 0; l < NL; l++) if (M > total_supply[l] || M < 0) bad = 1;
    nodes = 0; sols = 0; nch = 0;
    if (!bad) dfs(0);
    printf("{\"K\":%d,\"NL\":%d,\"M\":%d,\"nodes\":%lld,\"solutions\":%lld,\"complete\":%s}\n",
           K, NL, M, nodes, sols, (stopflag ? "false" : "true"));
    return 0;
}
