/* spread_orbit.c -- how many of the group elements preserve the fixed spread, and
 * how many distinct images the spread has.  Decisive consistency test. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

#define NP 400
#define NL 400
#define DEG 8
#define NCLS 50
#define MAXDIST 8192

int main(void) {
    static int L[NL][DEG], lineOf[NP][NP], SP[NCLS], isSp[NL];
    FILE *f = fopen("board_w37.txt", "r");
    if (!f) return 1;
    int n, m;
    if (fscanf(f, "%d %d", &n, &m) != 2) return 1;
    for (int l = 0; l < NL; l++) for (int j = 0; j < DEG; j++) if (fscanf(f, "%d", &L[l][j]) != 1) return 1;
    fclose(f);
    for (int p = 0; p < NP; p++) for (int q = 0; q < NP; q++) lineOf[p][q] = -1;
    for (int l = 0; l < NL; l++)
        for (int a = 0; a < DEG; a++) for (int b = 0; b < DEG; b++) if (a != b) lineOf[L[l][a]][L[l][b]] = l;
    f = fopen("spread_w37.txt", "r");
    if (!f) return 1;
    for (int i = 0; i < NCLS; i++) if (fscanf(f, "%d", &SP[i]) != 1) return 1;
    fclose(f);
    for (int l = 0; l < NL; l++) isSp[l] = 0;
    for (int i = 0; i < NCLS; i++) isSp[SP[i]] = 1;

    f = fopen("group_q7.bin", "rb");
    if (!f) return 1;
    int32_t cnt;
    if (fread(&cnt, 4, 1, f) != 1) return 1;
    uint16_t *G = malloc((size_t)cnt * NP * sizeof(uint16_t));
    if (fread(G, NP * sizeof(uint16_t), cnt, f) != (size_t)cnt) return 1;
    fclose(f);
    printf("group elements: %d\n", cnt);

    static int seenList[MAXDIST][NCLS];
    static unsigned char seenIdx[NL];
    int ndist = 0, preset = 0, identityImages = 0;
    for (int i = 0; i < cnt; i++) {
        const uint16_t *p = G + (size_t)i * NP;
        int img[NCLS], ok = 1;
        for (int c = 0; c < NCLS; c++) {
            int a = p[L[SP[c]][0]], b = p[L[SP[c]][1]];
            int li = lineOf[a][b];
            if (li < 0) { ok = 0; break; }
            img[c] = li;
        }
        if (!ok) continue;
        int pres = 1;
        for (int c = 0; c < NCLS; c++) if (!isSp[img[c]]) { pres = 0; break; }
        if (pres) preset++;
        for (int x = 0; x < NCLS; x++) for (int y = x + 1; y < NCLS; y++) if (img[x] > img[y]) { int t = img[x]; img[x] = img[y]; img[y] = t; }
        int isId = 1;
        for (int c = 0; c < NCLS; c++) if (img[c] != SP[c]) { isId = 0; break; }
        if (isId) identityImages++;
        int found = 0;
        for (int s = 0; s < ndist; s++) if (memcmp(seenList[s], img, NCLS * sizeof(int)) == 0) { found = 1; break; }
        if (!found && ndist < MAXDIST) { memcpy(seenList[ndist], img, NCLS * sizeof(int)); ndist++; }
    }
    printf("elements mapping the spread INTO the spread (preserving it): %d\n", preset);
    printf("distinct images of the spread: %d\n", ndist);
    printf("elements mapping the spread onto itself as a set: %d  -> orbit size %d\n",
           preset, preset ? cnt / preset : -1);
    (void)seenIdx; (void)identityImages;
    return 0;
}
