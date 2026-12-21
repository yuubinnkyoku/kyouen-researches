/* flavor12_distinct.c — distinct octad-flavored 12-caps (K1377 open item, 2026-11-28).
 * Loads the 759 octads, the 2,576 dodecads, the 30,912 maximal 13-caps (Agent A
 * experiment outputs) and the max/nonmax 12-cap mask lists; computes f(C) =
 * #{octads meeting C in exactly 7} for every safe 12-cap, and closes the
 * identity sum_{12-caps} f(C) = 759*8*2688 = 16,329,216.
 * Usage: flavor12_distinct <board> <dodecads.txt> <max13caps.txt> <max12.bin> <nonmax12.bin> <out.json>
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int popcnt(uint32_t v){int c=0;while(v){v&=v-1;c++;}return c;}
static uint32_t oc[760]; static int n_oc=0;

static int load_text_masks(const char*path,uint32_t**out,int want_pc,int want_n,const char*tag){
    FILE*f=fopen(path,"r"); if(!f){fprintf(stderr,"open %s failed\n",path);exit(1);}
    int cap=1<<20,n=0; uint32_t*a=malloc(cap*4); char line[256];
    while(fgets(line,sizeof line,f)){
        uint32_t v=(uint32_t)strtoul(line,NULL,10);
        if(!v && line[0]!='0') continue;
        if(popcnt(v)!=want_pc){fprintf(stderr,"%s: popcount %d != %d\n",tag,popcnt(v),want_pc);exit(1);}
        if(n==cap){cap*=2;a=realloc(a,cap*4);}
        a[n++]=v;
    } fclose(f);
    if(want_n>=0 && n!=want_n){fprintf(stderr,"%s: count %d != %d\n",tag,n,want_n);exit(1);}
    *out=a; return n;
}

int main(int argc,char**argv){
    if(argc!=7){fprintf(stderr,"usage: %s board dodecads max13 max12.bin nonmax12.bin out.json\n",argv[0]);return 1;}
    /* octads */
    FILE*f=fopen(argv[1],"r"); char line[512]; fgets(line,sizeof line,f);
    while(fgets(line,sizeof line,f)){
        int sz,p[8]; if(sscanf(line,"%d %d %d %d %d %d %d %d %d",&sz,&p[0],&p[1],&p[2],&p[3],&p[4],&p[5],&p[6],&p[7])!=9) continue;
        if(sz!=8) continue;
        uint32_t m=0; for(int i=0;i<8;i++) m|=1u<<p[i];
        oc[n_oc++]=m;
    } fclose(f);
    if(n_oc!=759){fprintf(stderr,"octads %d != 759\n",n_oc);return 1;}
    uint32_t *dod,*m13,*mx12,*nm12;
    int n_dod=load_text_masks(argv[2],&dod,12,2576,"dodecads");
    int n_m13=load_text_masks(argv[3],&m13,13,30912,"max13");
    int n_mx; FILE*g=fopen(argv[4],"rb"); fseek(g,0,SEEK_END); n_mx=ftell(g)/4; fseek(g,0,SEEK_SET);
    mx12=malloc((size_t)n_mx*4); fread(mx12,4,n_mx,g); fclose(g);
    int n_nm; g=fopen(argv[5],"rb"); fseek(g,0,SEEK_END); n_nm=ftell(g)/4; fseek(g,0,SEEK_SET);
    nm12=malloc((size_t)n_nm*4); fread(nm12,4,n_nm,g); fclose(g);
    fprintf(stderr,"octads %d, dodecads %d, max13 %d, max12 %d, nonmax12 %d\n",n_oc,n_dod,n_m13,n_mx,n_nm);
    if(n_mx+n_nm!=1393616){fprintf(stderr,"12-cap total %d != 1393616\n",n_mx+n_nm);return 1;}
    long long sum_all=0; int flav_mx=0,flav_nm=0; int dodecad_flav=0;
    /* histogram keyed by (class, f) */
    #define FMAX 64
    static long long hist[3][FMAX]; memset(hist,0,sizeof hist);
    for(int i=0;i<n_mx;i++){uint32_t C=mx12[i];int fc=0;
        for(int j=0;j<n_oc;j++){int t=popcnt(C&oc[j]); if(t>=8){fprintf(stderr,"UNSAFE max12 %u\n",C);return 1;} if(t==7)fc++;}
        if(fc){flav_mx++; hist[0][fc]++;} sum_all+=fc;
    }
    for(int i=0;i<n_nm;i++){uint32_t C=nm12[i];int fc=0; int isdod=0;
        for(int j=0;j<n_oc;j++){int t=popcnt(C&oc[j]); if(t>=8){fprintf(stderr,"UNSAFE nonmax12 %u\n",C);return 1;} if(t==7)fc++;}
        for(int j=0;j<n_dod;j++) if(dod[j]==C){isdod=1;break;}
        if(isdod){ if(fc){dodecad_flav++;} hist[2][fc]++; }
        else { if(fc){flav_nm++; hist[1][fc]++;} }
        sum_all+=fc;
    }
    long long expect=759LL*8*2688;
    FILE*o=fopen(argv[6],"w");
    fprintf(o,"{\n \"octads\": %d,\n \"max12\": %d,\n \"nonmax12\": %d,\n \"nonmax12_dodecads\": %d,\n",n_oc,n_mx,n_nm,n_dod);
    fprintf(o," \"flavored_max12\": %d,\n \"flavored_nonmax12_non_dodecad\": %d,\n \"dodecad_flavored_should_be_zero\": %d,\n",flav_mx,flav_nm,dodecad_flav);
    fprintf(o," \"sum_f_all_12caps\": %lld,\n \"expected_759_8_2688\": %lld,\n \"identity_match\": %s,\n",sum_all,expect,sum_all==expect?"true":"false");
    fprintf(o," \"hist_max12\": {");
    { int first=1; for(int i=0;i<FMAX;i++) if(hist[0][i]){ fprintf(o,"%s\"%d\": %lld",first?"":",",i,hist[0][i]); first=0; } }
    fprintf(o,"},\n \"hist_nonmax12_nondodecad\": {");
    { int first=1; for(int i=0;i<FMAX;i++) if(hist[1][i]){ fprintf(o,"%s\"%d\": %lld",first?"":",",i,hist[1][i]); first=0; } }
    fprintf(o,"}\n}\n");
    fclose(o);
    printf("sum_f=%lld expected=%lld match=%s flavored_max=%d flavored_nonmax_nondod=%d dodecad_flav=%d\n",
           sum_all,expect,sum_all==expect?"YES":"NO",flav_mx,flav_nm,dodecad_flav);
    return 0;
}
