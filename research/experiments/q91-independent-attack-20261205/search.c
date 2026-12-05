/* search.c -- independent exact search for m-ovoids of W(3,q).
 *
 * Model: variables x_p in {0,1} for the NP points.  For every line L:
 *        sum_{p in L} x_p = M.
 * Propagation: a line with M points already IN forces the rest OUT; a line
 * with only (M - #IN) points still free forces them all IN.
 * Branching: pick the unsatisfied line minimising C(#free, M-#IN) and branch
 * over all (M-#IN)-subsets of its free points (or binary IN/OUT with --binary).
 * Children partition the model set, so the tree is exhaustive with no
 * duplicates and no omissions: every m-ovoid appears exactly once.
 *
 * Build: gcc -O2 -march=native -o search search.c
 * Usage: ./search <geom.txt> <M> [options]
 *   --fix-point P     force point P into S
 *   --fix-out P       force point P out of S
 *   --max-nodes N     stop after N branch nodes (0 = unlimited)
 *   --time SECS       wall-clock limit in seconds (0 = unlimited)
 *   --first           stop at the first solution
 *   --max-sol N       stop after N solutions
 *   --random SEED     randomise branching (line choice among ties, order)
 *   --binary          binary branching (first free point IN / OUT)
 *   --out FILE        write the first solution's point ids to FILE
 * Prints one JSON object with the run statistics.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#define MAXN 512
#define MAXL 512
#define KMAX 16

static int NP, NL, LSZ, M;
static int lpts[MAXL][KMAX], plines[MAXN][KMAX];
static int pdeg[MAXN];
static signed char val[MAXN];
static int inc[MAXL], fcnt[MAXL];
static int trail[MAXN];
static int tsz, assigned;
static unsigned long long nodes, sols;
static int maxdepth;
static long long maxnodes = 0;
static double timelimit = 0.0;
static int firstonly = 0;
static long long maxsol = -1;
static unsigned long long rngstate = 88172645463325252ULL;
static int randmode = 0, binarymode = 0;
static char outfile[512] = "";
static double t0;
static int stopflag = 0;
static int solution[MAXN];
static int solsize = 0;
static int nsaved = 0;

static double now(void){ return (double)clock()/CLOCKS_PER_SEC; }
static unsigned long long rnd(void){
    rngstate ^= rngstate<<13; rngstate ^= rngstate>>7; rngstate ^= rngstate<<17;
    return rngstate;
}

static int choose_table[17][17];
static unsigned char subsets[9][9][256][8];
static int subcnt[9][9];
static void build_tables(void){
    for (int n=0;n<=16;n++){ choose_table[n][0]=1;
        for (int k=1;k<=n;k++) choose_table[n][k]=choose_table[n-1][k-1]+choose_table[n-1][k]; }
    for (int n=0;n<=8;n++) for (int k=0;k<=n;k++){
        int c=0;
        for (int mask=0; mask<(1<<n); mask++){
            int pc=0; for(int b=0;b<n;b++) if(mask>>b&1) pc++;
            if (pc!=k) continue;
            int t=0; for(int b=0;b<n;b++) if(mask>>b&1) subsets[n][k][c][t++]=b;
            c++;
        }
        subcnt[n][k]=c;
    }
}

static int load(const char *fn){
    FILE *f=fopen(fn,"r"); if(!f){ perror(fn); return 0; }
    if (fscanf(f,"%d %d %d",&NP,&NL,&LSZ)!=3){ fprintf(stderr,"bad header\n"); return 0; }
    if (NP>MAXN||NL>MAXL||LSZ>KMAX){ fprintf(stderr,"too big\n"); return 0; }
    for (int l=0;l<NL;l++) for (int i=0;i<LSZ;i++){
        if (fscanf(f,"%d",&lpts[l][i])!=1){ fprintf(stderr,"bad line %d\n",l); return 0; }
    }
    fclose(f);
    for (int l=0;l<NL;l++) for (int i=0;i<LSZ;i++){
        int p=lpts[l][i];
        if (p<0||p>=NP){ fprintf(stderr,"point out of range\n"); return 0; }
        plines[p][pdeg[p]++]=l;
    }
    fprintf(stderr,"loaded NP=%d NL=%d LSZ=%d maxdeg=%d\n",NP,NL,LSZ,pdeg[0]);
    return 1;
}

/* force_rec: assign p := v and propagate.
 * INVARIANT: every point that ends up in the trail has had ALL of its lines'
 * counters updated, even when the call fails.  That is what makes raw_undo()
 * exactly symmetric.  On failure the markers are simply inconsistent-with-
 * feasibility; the caller rolls back. */
static int force_rec(int p,int v){
    if (val[p]>=0) return val[p]==v;
    val[p]=(signed char)v; trail[tsz++]=p; assigned++;
    int ok=1;
    for (int i=0;i<pdeg[p];i++){
        int l=plines[p][i];
        fcnt[l]--; if (v) inc[l]++;
        int rem=M-inc[l];
        if (rem<0 || fcnt[l]<rem){ ok=0; continue; }
        if (!ok) continue;
        if (fcnt[l]==0) continue;
        if (rem==0){
            for (int j=0;j<LSZ;j++){ int q=lpts[l][j]; if (val[q]<0) if(!force_rec(q,0)) ok=0; }
        } else if (fcnt[l]==rem){
            for (int j=0;j<LSZ;j++){ int q=lpts[l][j]; if (val[q]<0) if(!force_rec(q,1)) ok=0; }
        }
    }
    return ok;
}

static void raw_undo(int mark){
    while (tsz>mark){
        int p=trail[--tsz]; int v=val[p];
        val[p]=-1; assigned--;
        for (int i=0;i<pdeg[p];i++){ int l=plines[p][i]; fcnt[l]++; if (v) inc[l]--; }
    }
}

static int force(int p,int v){
    if (val[p]>=0) return val[p]==v;
    int mark=tsz;
    if (force_rec(p,v)) return 1;
    raw_undo(mark);
    return 0;
}

static void undo(int mark){
    while (tsz>mark){
        int p=trail[--tsz]; int v=val[p];
#ifdef INV
        if (v<0){ fprintf(stderr,"DOUBLE UNDO of point %d (mark=%d tsz=%d)\n",p,mark,tsz); exit(5); }
#endif
        val[p]=-1; assigned--;
        for (int i=0;i<pdeg[p];i++){ int l=plines[p][i]; fcnt[l]++; if (v) inc[l]--; }
    }
}

static void record_solution(void){
    sols++;
    if (assigned!=M*(NP/LSZ)) fprintf(stderr,"WARN: solution with %d points, expected %d\n",
                                      assigned, M*(NP/LSZ));
    if (nsaved==0){
        int k=0; for (int p=0;p<NP;p++) if (val[p]==1) solution[k++]=p; solsize=k; nsaved=1;
    }
}

#ifdef INV
static void check_inv(const char *where){
    for (int l=0;l<NL;l++){
        int f=0,ic=0;
        for (int j=0;j<LSZ;j++){ int q=lpts[l][j]; if (val[q]<0) f++; else if (val[q]==1) ic++; }
        if (f!=fcnt[l] || ic!=inc[l]){
            fprintf(stderr,"INVARIANT BROKEN at %s line %d: fcnt=%d want %d inc=%d want %d\n",
                    where,l,fcnt[l],f,inc[l],ic);
            for (int j=0;j<LSZ;j++){
                int q=lpts[l][j]; int has=0;
                for (int t=0;t<pdeg[q];t++) if (plines[q][t]==l) has=1;
                fprintf(stderr,"  lpts[%d][%d]=%d val=%d in_plines=%d pdeg=%d\n",
                        l,j,q,(int)val[q],has,pdeg[q]);
            }
            fprintf(stderr,"  LSZ=%d NL=%d NP=%d M=%d tsz=%d assigned=%d\n",
                    LSZ,NL,NP,M,tsz,assigned);
            exit(4);
        }
    }
}
#else
#define check_inv(x) do{}while(0)
#endif

static int dfs(void){
    if (stopflag) return 0;
    check_inv("dfs-entry");
    nodes++;
    if (assigned>maxdepth) maxdepth=assigned;
    if ((nodes & 0x3FFFFULL)==0){
        if (timelimit>0 && now()-t0>timelimit) stopflag=1;
        if (maxnodes>0 && (long long)nodes>maxnodes) stopflag=1;
        if (stopflag) return 0;
    }
    int best=-1, bestscore=1<<30;
    for (int l=0;l<NL;l++){
        if (inc[l]>=M) continue;
        int rem=M-inc[l], f=fcnt[l];
        if (f<rem) return 0;
        int sc=choose_table[f][rem];
        if (sc<bestscore || (randmode && sc==bestscore && (rnd()&3)==0)){ bestscore=sc; best=l; }
    }
    if (best<0){
        record_solution();
        return (firstonly || (maxsol>=0 && (long long)sols>=maxsol)) ? 1 : 0;
    }
    int rem=M-inc[best];
    int free_[KMAX], nf=0;
    for (int j=0;j<LSZ;j++){ int q=lpts[best][j]; if (val[q]<0) free_[nf++]=q; }
    if (nf!=fcnt[best]){ fprintf(stderr,"internal: nf mismatch %d %d\n",nf,fcnt[best]); exit(3); }

    if (binarymode){
        int order[KMAX]; for(int i=0;i<nf;i++) order[i]=i;
        if (randmode) for(int i=nf-1;i>0;i--){int j=(int)(rnd()%(unsigned)(i+1)); int t=order[i];order[i]=order[j];order[j]=t;}
        for (int t=0;t<nf;t++){
            int q=free_[order[t]];
            int mark=tsz;
            if (force(q,1)){ if (dfs()){ undo(mark); return 1; } }
            undo(mark);
            if (stopflag) return 0;
            mark=tsz;
            if (force(q,0)){ if (dfs()){ undo(mark); return 1; } }
            undo(mark);
            if (stopflag) return 0;
        }
        return 0;
    }
    int total=subcnt[nf][rem];
    int perm[256];
    for (int i=0;i<total;i++) perm[i]=i;
    if (randmode) for (int i=total-1;i>0;i--){int j=(int)(rnd()%(unsigned)(i+1)); int t=perm[i];perm[i]=perm[j];perm[j]=t;}
    for (int t=0;t<total;t++){
        int idx=perm[t];
        int mark=tsz; int ok=1;
        for (int i=0;i<rem && ok;i++) ok=force(free_[subsets[nf][rem][idx][i]],1);
        if (ok){
            /* the remaining free points of the line are forced out by propagation */
            int l=best;
            for (int j=0;j<LSZ && ok;j++){ int q=lpts[l][j]; if (val[q]<0) ok=force(q,0); }
        }
        if (ok){ if (dfs()){ undo(mark); return 1; } }
        undo(mark);
        if (stopflag) return 0;
    }
    return 0;
}

int main(int argc,char **argv){
    if (argc<3){ fprintf(stderr,"usage: %s geom M [opts]\n",argv[0]); return 2; }
    build_tables();
    if (!load(argv[1])) return 1;
    M=atoi(argv[2]);
    int fixpt=-1, fixout=-1;
    int fin[KMAX+2], nfin=0, fout[KMAX+2], nfout=0;
    for (int i=3;i<argc;i++){
        if (!strcmp(argv[i],"--fix-point")) fixpt=atoi(argv[++i]);
        else if (!strcmp(argv[i],"--fix-out")) fixout=atoi(argv[++i]);
        else if (!strcmp(argv[i],"--max-nodes")) maxnodes=atoll(argv[++i]);
        else if (!strcmp(argv[i],"--time")) timelimit=atof(argv[++i]);
        else if (!strcmp(argv[i],"--first")) firstonly=1;
        else if (!strcmp(argv[i],"--max-sol")) maxsol=atoll(argv[++i]);
        else if (!strcmp(argv[i],"--random")){ rngstate=0x9E3779B97F4A7C15ULL^(unsigned long long)atoll(argv[++i]); randmode=1; }
        else if (!strcmp(argv[i],"--binary")) binarymode=1;
        else if (!strcmp(argv[i],"--out")) strncpy(outfile,argv[++i],500);
        else if (!strcmp(argv[i],"--fix-in")){ char *t=strtok(argv[++i],","); while(t){ fin[nfin++]=atoi(t); t=strtok(NULL,","); } }
        else if (!strcmp(argv[i],"--fix-out2")){ char *t=strtok(argv[++i],","); while(t){ fout[nfout++]=atoi(t); t=strtok(NULL,","); } }
        else { fprintf(stderr,"unknown option %s\n",argv[i]); return 2; }
    }
    for (int p=0;p<NP;p++) val[p]=-1;
    for (int l=0;l<NL;l++){ inc[l]=0; fcnt[l]=LSZ; }
    tsz=0; assigned=0; nodes=0; sols=0; maxdepth=0;
    t0=now();
    int ok=1;
    if (fixout>=0) ok=force(fixout,0);
    if (ok && fixpt>=0) ok=force(fixpt,1);
    for (int i=0;i<nfin && ok;i++) ok=force(fin[i],1);
    for (int i=0;i<nfout && ok;i++) ok=force(fout[i],0);
    if (ok) dfs();
    double el=now()-t0;
    printf("{\"M\":%d,\"NP\":%d,\"NL\":%d,\"LSZ\":%d,\"nodes\":%llu,\"solutions\":%llu,"
           "\"maxdepth\":%d,\"complete\":%s,\"seconds\":%.3f,\"fix_point\":%d,\"fix_out\":%d,"
           "\"random\":%d,\"binary\":%d,\"max_nodes\":%lld}\n",
           M,NP,NL,LSZ,nodes,sols,maxdepth,
           (stopflag?"false":"true"),el,fixpt,fixout,randmode,binarymode,maxnodes);
    if (outfile[0] && nsaved>0){
        FILE *f=fopen(outfile,"w");
        fprintf(f,"[");
        for (int i=0;i<solsize;i++) fprintf(f,"%s%d",i?",":"",solution[i]);
        fprintf(f,"]\n"); fclose(f);
        fprintf(stderr,"wrote %s (%d points)\n",outfile,solsize);
    }
    return 0;
}
