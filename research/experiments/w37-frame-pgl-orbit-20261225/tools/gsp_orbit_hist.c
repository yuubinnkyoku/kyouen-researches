/*
 * gsp_orbit_hist.c -- exhaustive overlap histogram of the GSp(4,7) orbit of Y0.
 *
 * Independent clean-room audit code (does not include or call prior C code).
 * Reads input/frame_data.txt (400 points, 400 isotropic lines, 100-line
 * two-cover Y0) and enumerates every g in GSp(4,7) (projectively), i.e. every
 * projective map g with g^T J g a nonzero scalar multiple of J.
 *
 * Fact used (proved in README and checked by tools/twist_classification.py):
 * every PGL map g with g(Y0) consisting of isotropic lines lies in GSp(4,7).
 * Hence this histogram is the exact distribution of |Y0 cap g(Y0)| over all
 * projective 2-cover images g(Y0) of Y0.
 *
 * Enumeration without duplicates:
 *   P=(p1,p2,p3,p4) is the fixed frame selected by the prior programs
 *   (0,2,104,360), with P=(p1p2),... four sides isotropic.
 *   Q ranges over all ordered frames (q1,q2,q3,q4) whose four sides
 *   q1q2, q1q3, q2q4, q3q4 are isotropic.  There are 7,683,200 such Q.
 *   For every Q a symplectic h_Q is constructed by h_Q = Q D_mu P^{-1}
 *   with mu=(1,1,mu3,mu4), mu3=G23/H23, mu4=G14/H14, where
 *   H=Q^T J Q and G=P^T J P; then D_mu H D_mu = G and h_Q^T J h_Q = J.
 *   K = GSp(4,7) cap T (T = diagonal torus P diag(lambda) P^{-1}, order 216)
 *   has order 36; GSp = disjoint union over Q of h_Q K.
 *   For k in K let Z_k = k(Y0).  Then
 *     |Y0 cap (h_Q k)(Y0)| = |h_Q^{-1}(Y0) cap Z_k|.
 *   We compute A_Q=h_Q^{-1}(Y0) as a 400-bit bitset and intersect with the 36
 *   precomputed bitsets Z_k.
 *
 * Build: gcc -O3 -march=native -fopenmp -std=c11 -o output/gsp_orbit_hist.exe tools/gsp_orbit_hist.c
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#ifdef _OPENMP
#include <omp.h>
#endif

#define N 400
#define NL 400
#define NY 100
#define NW 7

static int Pc[N][4];
static int Lp[NL][8];
static int Y0[NY];
static int isY0[NL];
static int lop[N][N];
static int inter[NL][NL];
static int allThr[N][8];
static int canonIdx[2401];
static const int inv7[7] = {0,1,4,5,2,3,6}; /* 1^-1=1,2^-1=4,3^-1=5,4^-1=2,5^-1=3,6^-1=6 */

static inline int md(int x){ x %= 7; if(x < 0) x += 7; return x; }
static inline int dot4(const int x[4], const int y[4]){
    return md(x[0]*y[2] - x[2]*y[0] + x[1]*y[3] - x[3]*y[1]);
}
static int det4(const int A[4][4]){
    int M[4][4];
    memcpy(M, A, sizeof(M));
    for(int c=0;c<4;c++){
        int piv=-1;
        for(int r=c;r<4;r++) if(md(M[r][c])!=0){ piv=r; break; }
        if(piv<0) return 0;
        if(piv!=c) for(int k=0;k<4;k++){ int t=M[c][k]; M[c][k]=M[piv][k]; M[piv][k]=t; }
        int ip=inv7[md(M[c][c])];
        for(int r=c+1;r<4;r++){
            int f=md(M[r][c]*ip);
            if(f) for(int k=c;k<4;k++) M[r][k]=md(M[r][k]-f*M[c][k]);
        }
    }
    return 1;
}
static void inv4(const int A[4][4], int Inv[4][4]){
    int M[4][8];
    for(int i=0;i<4;i++){
        for(int j=0;j<4;j++) M[i][j]=md(A[i][j]);
        for(int j=0;j<4;j++) M[i][4+j]=(i==j);
    }
    for(int c=0;c<4;c++){
        int piv=-1;
        for(int r=c;r<4;r++) if(M[r][c]!=0){ piv=r; break; }
        if(piv<0){ fprintf(stderr,"singular matrix in inv4\n"); exit(2); }
        if(piv!=c) for(int k=0;k<8;k++){ int t=M[c][k]; M[c][k]=M[piv][k]; M[piv][k]=t; }
        int ip=inv7[M[c][c]];
        for(int k=0;k<8;k++) M[c][k]=md(M[c][k]*ip);
        for(int r=0;r<4;r++) if(r!=c && M[r][c]){
            int f=M[r][c];
            for(int k=0;k<8;k++) M[r][k]=md(M[r][k]-f*M[c][k]);
        }
    }
    for(int i=0;i<4;i++) for(int j=0;j<4;j++) Inv[i][j]=M[i][4+j];
}
static inline int point_index_vec(const int v[4]){
    int k=-1;
    for(int i=0;i<4;i++) if(md(v[i])!=0){ k=i; break; }
    if(k<0) return -1;
    int ip=inv7[md(v[k])];
    int c[4];
    for(int i=0;i<4;i++) c[i]=md(v[i]*ip);
    int code=((c[0]*7+c[1])*7+c[2])*7+c[3];
    return canonIdx[code];
}
static inline int apply_pt(const int M[4][4], int pidx, int out[4]){
    for(int r=0;r<4;r++)
        out[r]=md(M[r][0]*Pc[pidx][0]+M[r][1]*Pc[pidx][1]+M[r][2]*Pc[pidx][2]+M[r][3]*Pc[pidx][3]);
    return point_index_vec(out);
}
/* test whether M is a projective similitude; return scalar c in F7^* with
 * M^T J M = c J, or 0 if not. */
static int symp_scalar(const int M[4][4]){
    int G[4][4];
    for(int i=0;i<4;i++) for(int j=0;j<4;j++){
        int s=0;
        for(int a=0;a<4;a++) for(int b=0;b<4;b++) s += M[a][i]*M[b][j]*((a==0&&b==2)||(a==1&&b==3)?1:(a==2&&b==0)||(a==3&&b==1)?6:0);
        G[i][j]=md(s);
    }
    int c=G[0][2];
    if(c==0) return 0;
    for(int i=0;i<4;i++) for(int j=0;j<4;j++){
        int jj=((i==0&&j==2)||(i==1&&j==3))?1:((i==2&&j==0)||(i==3&&j==1))?6:0;
        if(G[i][j]!=md(c*jj)) return 0;
    }
    return c;
}
static int is_square7(int c){ return c==1||c==2||c==4; }
/* image of Y0 line li under M: line index or -1 if image not an isotropic line */
static inline int image_line(const int M[4][4], int li, int *iu_out, int *iv_out){
    int tu[4], tv[4];
    int iu=apply_pt(M, Lp[li][0], tu);
    int iv=apply_pt(M, Lp[li][1], tv);
    if(iu_out) *iu_out=iu;
    if(iv_out) *iv_out=iv;
    if(iu<0||iv<0||iu==iv) return -1;
    return lop[iu][iv];
}
/* Evaluate a map on all 100 Y0 lines.  Returns 1 iff all images isotropic,
 * stores overlap (number landing in Y0) and optionally maps each line. */
static int eval_map(const int M[4][4], int *ov_out, int *img_out){
    int ov=0;
    for(int t=0;t<NY;t++){
        int im=image_line(M, Y0[t], 0, 0);
        if(im<0) return 0;
        if(img_out) img_out[t]=im;
        if(isY0[im]) ov++;
    }
    if(ov_out)*ov_out=ov;
    return 1;
}

typedef struct { int la,lb,lc; int ov; int c; int is_psp; } Twist;
static Twist K[36];
static uint64_t Zk[36][NW];
static int Pmat[4][4];
static int invP[4][4];
#define MAXSMALL 4096
static int smallM[MAXSMALL][4][4];
static int smallOv[MAXSMALL], smallClass[MAXSMALL], nsmall=0;

static void matmul4(const int A[4][4], const int B[4][4], int C[4][4]){
    for(int i=0;i<4;i++) for(int j=0;j<4;j++){
        int s=0;
        for(int k=0;k<4;k++) s += A[i][k]*B[k][j];
        C[i][j]=md(s);
    }
}

int main(int argc, char **argv){
    const char *datafile = argc>1 ? argv[1] : "input/frame_data.txt";
    const char *outfile  = argc>2 ? argv[2] : "output/gsp_orbit_histogram.txt";
    FILE *f=fopen(datafile,"r");
    if(!f){ fprintf(stderr,"cannot open %s\n",datafile); return 1; }
    int n,nl,ny;
    if(fscanf(f,"%d %d %d",&n,&nl,&ny)!=3 || n!=N || nl!=NL || ny!=NY){
        fprintf(stderr,"bad header\n"); return 1;
    }
    for(int i=0;i<N;i++) for(int j=0;j<4;j++) if(fscanf(f,"%d",&Pc[i][j])!=1) return 1;
    for(int i=0;i<NL;i++) for(int j=0;j<8;j++) if(fscanf(f,"%d",&Lp[i][j])!=1) return 1;
    for(int i=0;i<NY;i++) if(fscanf(f,"%d",&Y0[i])!=1) return 1;
    fclose(f);
    memset(isY0,0,sizeof(isY0));
    for(int i=0;i<NY;i++){
        if(Y0[i]<0||Y0[i]>=NL){ fprintf(stderr,"bad Y0 index\n"); return 1; }
        if(isY0[Y0[i]]){ fprintf(stderr,"duplicate Y0 line\n"); return 1; }
        isY0[Y0[i]]=1;
    }
    memset(canonIdx,-1,sizeof(canonIdx));
    for(int i=0;i<N;i++){
        int code=((Pc[i][0]*7+Pc[i][1])*7+Pc[i][2])*7+Pc[i][3];
        if(canonIdx[code]!=-1){ fprintf(stderr,"duplicate canonical point\n"); return 1; }
        canonIdx[code]=i;
    }
    /* geometry cross-checks */
    memset(allThr,0,sizeof(allThr));
    {
        int cnt[N]; memset(cnt,0,sizeof(cnt));
        for(int i=0;i<NL;i++) for(int a=0;a<8;a++){
            int p=Lp[i][a];
            if(cnt[p]>=8){ fprintf(stderr,"point on too many lines\n"); return 1; }
            allThr[p][cnt[p]++]=i;
        }
        for(int p=0;p<N;p++) if(cnt[p]!=8){ fprintf(stderr,"point degree %d != 8\n",cnt[p]); return 1; }
        int ycnt[N]; memset(ycnt,0,sizeof(ycnt));
        for(int t=0;t<NY;t++) for(int a=0;a<8;a++) ycnt[Lp[Y0[t]][a]]++;
        for(int p=0;p<N;p++) if(ycnt[p]!=2){ fprintf(stderr,"Y0 point degree %d != 2\n",ycnt[p]); return 1; }
    }
    for(int i=0;i<NL;i++) for(int j=0;j<NL;j++){ lop[i][j]=-1; inter[i][j]=-1; }
    for(int i=0;i<NL;i++) for(int a=0;a<8;a++) for(int b=0;b<8;b++) lop[Lp[i][a]][Lp[i][b]]=i;
    for(int i=0;i<NL;i++){
        for(int j=0;j<NL;j++){
            if(i==j) continue;
            int found=-1;
            for(int a=0;a<8 && found<0;a++){
                int p=Lp[i][a];
                for(int b=0;b<8;b++) if(Lp[j][b]==p){ found=p; break; }
            }
            inter[i][j]=found;
        }
    }
    /* Verify each line is isotropic via the form and lop is consistent. */
    for(int i=0;i<NL;i++){
        for(int a=0;a<8;a++) for(int b=0;b<8;b++){
            if(dot4(Pc[Lp[i][a]],Pc[Lp[i][b]])!=0){ fprintf(stderr,"non-isotropic line %d\n",i); return 1; }
            if(a!=b && lop[Lp[i][a]][Lp[i][b]]!=i){ fprintf(stderr,"lop inconsistent\n"); return 1; }
        }
    }
    /* Fixed frame P=(0,2,104,360), verified to be the prior programs' frame. */
    const int fp[4]={0,2,104,360};
    for(int j=0;j<4;j++) for(int i=0;i<4;i++) Pmat[i][j]=Pc[fp[j]][i];
    if(!det4(Pmat)){ fprintf(stderr,"P singular\n"); return 1; }
    inv4(Pmat,invP);
    /* Check the four frame lines are in Y0: 0,7,16,329. */
    {
        int fl[4]={0,7,16,329};
        for(int j=0;j<4;j++) if(!isY0[fl[j]]){ fprintf(stderr,"frame line %d not in Y0\n",fl[j]); return 1; }
        int exp[4][2]={{0,2},{0,104},{2,360},{104,360}};
        (void)exp;
    }
    int G[4][4];
    for(int i=0;i<4;i++) for(int j=0;j<4;j++) G[i][j]=dot4(Pc[fp[i]],Pc[fp[j]]);
    /* Expected Gram shape: only G03 and G12 nonzero. */
    if(G[0][3]==0||G[1][2]==0){ fprintf(stderr,"unexpected Gram G\n"); return 1; }
    for(int i=0;i<4;i++) for(int j=0;j<4;j++){
        int expect_nonzero = (i==0&&j==3)||(i==1&&j==2)||(i==3&&j==0)||(i==2&&j==1);
        if((G[i][j]!=0)!=expect_nonzero){ fprintf(stderr,"unexpected Gram shape G[%d][%d]=%d\n",i,j,G[i][j]); return 1; }
    }
    /* Classify all 216 diagonal twists T = P diag(1,la,lb,lc) P^{-1}. */
    Twist allT[216];
    int nT=0, validT=0, nK=0;
    for(int la=1;la<=6;la++) for(int lb=1;lb<=6;lb++) for(int lc=1;lc<=6;lc++){
        int lam[4]={1,la,lb,lc};
        int PD[4][4], T[4][4];
        for(int i=0;i<4;i++) for(int k=0;k<4;k++) PD[i][k]=md(Pmat[i][k]*lam[k]);
        matmul4(PD,invP,T);
        int ov=-1;
        int ok=eval_map(T,&ov,0);
        int c=symp_scalar(T);
        Twist tw={la,lb,lc,ov,c,c && is_square7(c)};
        allT[nT++]=tw;
        if(ok){
            validT++;
            if(c==0){ fprintf(stderr,"valid twist not a similitude!\n"); return 1; }
            if(nK>=36){ fprintf(stderr,"too many valid twists\n"); return 1; }
            K[nK++]=tw;
            int img[NY];
            if(!eval_map(T,&ov,img)){ fprintf(stderr,"internal eval\n"); return 1; }
            memset(Zk[nK-1],0,sizeof(Zk[nK-1]));
            for(int t=0;t<NY;t++){
                int im=img[t];
                if(im<0||im>=NL){ fprintf(stderr,"bad twist image\n"); return 1; }
                Zk[nK-1][im>>6] |= (uint64_t)1 << (im&63);
            }
        }
    }
    if(nT!=216 || validT!=36 || nK!=36){
        fprintf(stderr,"twist table unexpected: nT=%d validT=%d nK=%d\n",nT,validT,nK);
        return 1;
    }
    int nGSpT=0,nPSpT=0,nValidPSp=0,nValidOuter=0;
    for(int i=0;i<216;i++){
        if(allT[i].c){ nGSpT++; if(allT[i].is_psp) nPSpT++; }
        if(allT[i].ov>=0){ if(allT[i].is_psp) nValidPSp++; else nValidOuter++; }
    }
    if(nGSpT!=36||nPSpT!=18||nValidPSp!=18||nValidOuter!=18){
        fprintf(stderr,"twist classification unexpected GSp=%d PSp=%d validPSp=%d validOuter=%d\n",nGSpT,nPSpT,nValidPSp,nValidOuter);
        return 1;
    }
    fprintf(stdout,"twists: total=216 GSp_in_T=%d PSp_in_T=%d outer_GSp_in_T=%d valid=%d valid_PSp=%d valid_outer=%d\n",
            nGSpT,nPSpT,nGSpT-nPSpT,validT,nValidPSp,nValidOuter);
    fprintf(stdout,"valid twists (la,lb,lc,c,class,overlap_of_k(Y0) with Y0):\n");
    for(int i=0;i<36;i++)
        fprintf(stdout,"  (%d,%d,%d) c=%d %s ov=%d\n",K[i].la,K[i].lb,K[i].lc,K[i].c,K[i].is_psp?"PSp":"outer",K[i].ov);
    fflush(stdout);

    int nthr=1;
#ifdef _OPENMP
    nthr=omp_get_max_threads();
#endif
    long long *hists[64], *hpsp[64], *hout[64];
    long long frames_tls[64], detbad_tls[64], grambad_tls[64], invbad_tls[64], linebad_tls[64];
    int min_tls[64], min_psp_tls[64], min_out_tls[64];
    if(nthr>64) nthr=64;
    for(int t=0;t<nthr;t++){
        hists[t]=(long long*)calloc(101,sizeof(long long));
        hpsp[t]=(long long*)calloc(101,sizeof(long long));
        hout[t]=(long long*)calloc(101,sizeof(long long));
        frames_tls[t]=0; detbad_tls[t]=0; grambad_tls[t]=0; invbad_tls[t]=0; linebad_tls[t]=0;
        min_tls[t]=1000; min_psp_tls[t]=1000; min_out_tls[t]=1000;
    }
    long long hist_psp[101], hist_out[101];
    memset(hist_psp,0,sizeof(hist_psp)); memset(hist_out,0,sizeof(hist_out));
    /* Witness matrices for overlaps 0,1,2,3,4,100 (first found per category is
       stored globally for small overlaps; we report one per value and class). */
    int witM[101][4][4], witClass[101]; int witSet[101];
    memset(witSet,0,sizeof(witSet));

    double t0=0;
#ifdef _OPENMP
    t0=omp_get_wtime();
#endif
    int F0;
#pragma omp parallel for schedule(dynamic,1)
    for(F0=0; F0<NL; F0++){
        int tid=0;
#ifdef _OPENMP
        tid=omp_get_thread_num();
#endif
        long long *hist=hists[tid];
        long long *lhpsp=hpsp[tid], *lhout=hout[tid];
        long long frames=0, detbad=0, grambad=0, invbad=0, linebad=0;
        int minov=1000, minpsp=1000, minout=1000;
        for(int ai=0; ai<8; ai++) for(int bi=0; bi<8; bi++){
            if(ai==bi) continue;
            int q1=Lp[F0][ai], q2=Lp[F0][bi];
            for(int i1=0;i1<8;i1++){
                int F1=allThr[q1][i1]; if(F1==F0) continue;
                for(int ci=0;ci<8;ci++){
                    int q3=Lp[F1][ci]; if(q3==q1) continue;
                    for(int i2=0;i2<8;i2++){
                        int F2=allThr[q2][i2]; if(F2==F0||F2==F1) continue;
                        for(int i3=0;i3<8;i3++){
                            int F3=allThr[q3][i3]; if(F3==F1||F3==F2) continue;
                            int q4=inter[F2][F3]; if(q4<0) continue;
                            if(q4==q1||q4==q2||q4==q3) continue;
                            int Q[4][4];
                            int qs[4]={q1,q2,q3,q4};
                            for(int j=0;j<4;j++) for(int i=0;i<4;i++) Q[i][j]=Pc[qs[j]][i];
                            frames++;
                            if(!det4(Q)){ detbad++; continue; }
                            /* H=Q^T J Q */
                            int H[4][4];
                            for(int i=0;i<4;i++) for(int j=0;j<4;j++) H[i][j]=dot4(Pc[qs[i]],Pc[qs[j]]);
                            /* Verify H has only the two nonzero Gram entries. */
                            int gok = (H[0][3]!=0 && H[1][2]!=0);
                            for(int i=0;i<4;i++) for(int j=0;j<4;j++){
                                int nz=(i==0&&j==3)||(i==1&&j==2)||(i==3&&j==0)||(i==2&&j==1);
                                if((H[i][j]!=0)!=nz) gok=0;
                            }
                            if(!gok){ grambad++; continue; }
                            int mu3=md(G[1][2]*inv7[H[1][2]]);
                            int mu4=md(G[0][3]*inv7[H[0][3]]);
                            int mu[4]={1,1,mu3,mu4};
                            int DH[4][4];
                            for(int i=0;i<4;i++) for(int j=0;j<4;j++) DH[i][j]=md(mu[i]*H[i][j]*mu[j]);
                            int dok=1;
                            for(int i=0;i<4;i++) for(int j=0;j<4;j++) if(DH[i][j]!=G[i][j]) dok=0;
                            if(!dok){ grambad++; continue; }
                            int Qinv[4][4];
                            inv4(Q,Qinv);
                            int muinv[4]={1,1,inv7[mu3],inv7[mu4]};
                            /* R = h_Q^{-1} = P D_mu^{-1} Q^{-1} */
                            int R[4][4];
                            for(int a=0;a<4;a++) for(int b=0;b<4;b++){
                                int s=0;
                                for(int k=0;k<4;k++) s += Pmat[a][k]*muinv[k]*Qinv[k][b];
                                R[a][b]=md(s);
                            }
                            /* Check R is inverse of h_Q: R * (Q D_mu) = P. */
                            int rok=1;
                            for(int a=0;a<4;a++) for(int b=0;b<4;b++){
                                int s=0;
                                for(int k=0;k<4;k++) s += R[a][k]*Q[k][b]*mu[b];
                                if(md(s)!=Pmat[a][b]) rok=0;
                            }
                            if(!rok){ invbad++; continue; }
                            /* A_Q = h_Q^{-1}(Y0) as bitset over 400 lines */
                            uint64_t A[NW]; memset(A,0,sizeof(A));
                            int bad=0;
                            for(int t=0;t<NY;t++){
                                int li=Y0[t];
                                int u=Lp[li][0], v=Lp[li][1];
                                int xu[4], xv[4];
                                for(int r=0;r<4;r++){
                                    xu[r]=md(R[r][0]*Pc[u][0]+R[r][1]*Pc[u][1]+R[r][2]*Pc[u][2]+R[r][3]*Pc[u][3]);
                                    xv[r]=md(R[r][0]*Pc[v][0]+R[r][1]*Pc[v][1]+R[r][2]*Pc[v][2]+R[r][3]*Pc[v][3]);
                                }
                                int iu=point_index_vec(xu), iv=point_index_vec(xv);
                                if(iu<0||iv<0||iu==iv){ bad=1; break; }
                                int im=lop[iu][iv];
                                if(im<0){ bad=1; break; }
                                A[im>>6] |= (uint64_t)1 << (im&63);
                            }
                            if(bad){ linebad++; continue; }
                            /* Intersect A with Z_k for all 36 valid twists k. */
                            for(int kk=0;kk<36;kk++){
                                int ov=0;
                                for(int w=0;w<NW;w++) ov += __builtin_popcountll(A[w]&Zk[kk][w]);
                                hist[ov]++;
                                if(K[kk].is_psp){
                                    lhpsp[ov]++;
                                    if(ov<minpsp) minpsp=ov;
                                }else{
                                    lhout[ov]++;
                                    if(ov<minout) minout=ov;
                                }
                                if(ov<minov) minov=ov;
                                if(ov<=4 || ov==100){
                                    #pragma omp critical
                                    {
                                        int mu2[4];
                                        /* g = h_Q k = Q diag(mu_i*lambda_i) P^{-1},
                                           lambda = (1, la, lb, lc) */
                                        for(int i=0;i<4;i++) mu2[i]=md(mu[i]*((i==0)?1:(i==1)?K[kk].la:(i==2)?K[kk].lb:K[kk].lc));
                                        int QD[4][4], GM[4][4];
                                        for(int i=0;i<4;i++) for(int j=0;j<4;j++) QD[i][j]=md(Q[i][j]*mu2[j]);
                                        matmul4(QD,invP,GM);
                                        if(nsmall<MAXSMALL){
                                            memcpy(smallM[nsmall],GM,sizeof(GM));
                                            smallOv[nsmall]=ov;
                                            smallClass[nsmall]=K[kk].is_psp?1:0;
                                            nsmall++;
                                        }
                                        if(!witSet[ov]){
                                            witSet[ov]=1;
                                            witClass[ov]=K[kk].is_psp?1:0;
                                            memcpy(witM[ov],GM,sizeof(GM));
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
        frames_tls[tid]+=frames; detbad_tls[tid]+=detbad; grambad_tls[tid]+=grambad;
        invbad_tls[tid]+=invbad; linebad_tls[tid]+=linebad;
        if(minov<min_tls[tid]) min_tls[tid]=minov;
        if(minpsp<min_psp_tls[tid]) min_psp_tls[tid]=minpsp;
        if(minout<min_out_tls[tid]) min_out_tls[tid]=minout;
    }
    double wall=0;
#ifdef _OPENMP
    wall=omp_get_wtime()-t0;
#endif
    long long hist[101]; memset(hist,0,sizeof(hist));
    long long frames=0, detbad=0, grambad=0, invbad=0, linebad=0;
    for(int t=0;t<nthr;t++){
        for(int v=0;v<=100;v++) hist[v]+=hists[t][v];
        for(int v=0;v<=100;v++){ hist_psp[v]+=hpsp[t][v]; hist_out[v]+=hout[t][v]; }
        frames+=frames_tls[t]; detbad+=detbad_tls[t]; grambad+=grambad_tls[t];
        invbad+=invbad_tls[t]; linebad+=linebad_tls[t];
    }
    if(frames!=7683200LL || detbad||grambad||invbad||linebad){
        fprintf(stderr,"AUDIT FAILURE frames=%lld detbad=%lld grambad=%lld invbad=%lld linebad=%lld\n",
                frames,detbad,grambad,invbad,linebad);
        return 3;
    }
    long long total=0, sumov=0;
    int minov=1000;
    for(int v=0;v<=100;v++){
        total+=hist[v]; sumov+=hist[v]*v;
        if(hist[v]&&v<minov) minov=v;
    }
    FILE *out=fopen(outfile,"w");
    if(!out){ fprintf(stderr,"cannot write %s\n",outfile); return 1; }
    fprintf(out,"# exhaustive GSp(4,7) orbit overlap histogram of Y0\n");
    fprintf(out,"# threads=%d wall_s=%.3f\n",nthr,wall);
    fprintf(out,"# frames_Q=%lld detbad=%lld grambad=%lld invbad=%lld linebad=%lld\n",frames,detbad,grambad,invbad,linebad);
    fprintf(out,"# |K|=36, |GSp image|=frames*36=%lld, total_pairs=%lld, min_overlap=%d, sum_overlap=%lld\n",frames*36,total,minov,sumov);
    fprintf(out,"histogram_all:\n");
    for(int v=0;v<=100;v++) if(hist[v]) fprintf(out,"%d %lld\n",v,hist[v]);
    fprintf(out,"histogram_PSp:\n");
    for(int v=0;v<=100;v++) if(hist_psp[v]) fprintf(out,"%d %lld\n",v,hist_psp[v]);
    fprintf(out,"histogram_outer_GSp:\n");
    for(int v=0;v<=100;v++) if(hist_out[v]) fprintf(out,"%d %lld\n",v,hist_out[v]);
    fclose(out);
    fprintf(stdout,"FRAMES frames=%lld detbad=%lld grambad=%lld invbad=%lld linebad=%lld\n",frames,detbad,grambad,invbad,linebad);
    fprintf(stdout,"TOTAL pairs=%lld sum_overlap=%lld min_overlap=%d wall_s=%.3f threads=%d\n",total,sumov,minov,wall,nthr);
    fprintf(stdout,"HIST_ALL:");
    for(int v=0;v<=100;v++) if(hist[v]) fprintf(stdout," %d:%lld",v,hist[v]);
    fprintf(stdout,"\nHIST_PSp:");
    for(int v=0;v<=100;v++) if(hist_psp[v]) fprintf(stdout," %d:%lld",v,hist_psp[v]);
    fprintf(stdout,"\nHIST_OUTER:");
    for(int v=0;v<=100;v++) if(hist_out[v]) fprintf(stdout," %d:%lld",v,hist_out[v]);
    fprintf(stdout,"\n");
    /* Print witnesses for all overlaps <=10 plus 100. */
    for(int v=0;v<=10;v++) if(witSet[v]){
        fprintf(stdout,"WITNESS ov=%d class=%s M:",v,witClass[v]?"PSp":"outer");
        for(int a=0;a<4;a++) for(int b=0;b<4;b++) fprintf(stdout," %d",witM[v][a][b]);
        fprintf(stdout,"\n");
    }
    if(witSet[100]){
        fprintf(stdout,"WITNESS ov=100 class=%s M:",witClass[100]?"PSp":"outer");
        for(int a=0;a<4;a++) for(int b=0;b<4;b++) fprintf(stdout," %d",witM[100][a][b]);
        fprintf(stdout,"\n");
    }
    {
        int cnt2=0,cnt3=0,cnt4=0,cnt100=0;
        for(int i=0;i<nsmall;i++){
            if(smallOv[i]==2) cnt2++;
            if(smallOv[i]==3) cnt3++;
            if(smallOv[i]==4) cnt4++;
            if(smallOv[i]==100) cnt100++;
        }
        fprintf(stdout,"SMALL_COLLECTED n=%d ov2=%d ov3=%d ov4=%d ov100=%d\n",nsmall,cnt2,cnt3,cnt4,cnt100);
        char smallfile[512];
        snprintf(smallfile,sizeof(smallfile),"%s.small",outfile);
        FILE *sf=fopen(smallfile,"w");
        if(sf){
            fprintf(sf,"# all GSp elements with overlap 2, 3, 4, or 100: ov class(1=PSp,0=outer) M16\n");
            for(int i=0;i<nsmall;i++){
                fprintf(sf,"%d %d",smallOv[i],smallClass[i]);
                for(int a=0;a<4;a++) for(int b=0;b<4;b++) fprintf(sf," %d",smallM[i][a][b]);
                fprintf(sf,"\n");
            }
            fclose(sf);
        }
    }
    return 0;
}
