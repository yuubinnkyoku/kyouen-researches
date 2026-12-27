/* classify_walk.c -- positive PSp orbit classification of candidate 2-covers.
 * Random walk in symplectic transvections (Sp(4,7), acts as PSp on lines).
 * Targets: literal known10080 masks each labeled with its exhaustive round36 PSp orbit O1..O6.
 * A hit proves the candidate lies in that target's PSp orbit (walk product is invertible).
 * No hit in max_steps is only bounded evidence, not proof of a new orbit. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <omp.h>
#define NL 400
#define NTR 2400
#define NW 7
#define HTS 65536
static uint16_t P[NTR][NL];
static uint64_t KW[HTS][NW];
static unsigned char KL[HTS];
static double now_s(void){ return omp_get_wtime(); }
static inline uint64_t rnd64(uint64_t *s){ uint64_t x=*s; x^=x>>12; x^=x<<25; x^=x>>27; *s=x; return x*2685821657736338717ULL; }
static inline uint64_t mix64(uint64_t z){ z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL; z=(z^(z>>27))*0x94d049bb133111ebULL; return z^(z>>31); }
static inline uint64_t hashw(const uint64_t *w){ uint64_t h=0x9e3779b97f4a7c15ULL; for(int i=0;i<NW;i++) h=mix64(h^w[i]); return h; }
static inline int mask_member(const uint64_t *w, unsigned char *lab){
  uint64_t h=hashw(w); int slot=(int)(h&(HTS-1));
  for(int probe=0;probe<HTS;probe++){ int j=(slot+probe)&(HTS-1); if(!KW[j][0]&&!KW[j][1]&&!KW[j][2]&&!KL[j]) return 0; int ok=1; for(int i=0;i<NW;i++) if(KW[j][i]!=w[i]){ok=0;break;} if(ok){*lab=KL[j];return 1;} }
  return 0;
}
static int parse_hex(const char *p, uint64_t w[NW]){
  memset(w,0,sizeof(uint64_t)*NW); int L=0; while(p[L]&&p[L]!='\n'&&p[L]!='\r'&&p[L]!=' '&&p[L]!='\t') L++;
  if(L!=100) return 0;
  for(int pos=0;pos<L;pos++){ char c=p[L-1-pos]; int v; if(c>='0'&&c<='9')v=c-'0'; else if(c>='a'&&c<='f')v=c-'a'+10; else if(c>='A'&&c<='F')v=c-'A'+10; else return 0; for(int b=0;b<4;b++) if((v>>b)&1){int idx=pos*4+b; if(idx<NL) w[idx>>6]|=1ULL<<(idx&63);} }
  return 1;
}
static int pcl(const uint64_t w[NW]){ int n=0; for(int i=0;i<NW;i++) n+=__builtin_popcountll(w[i]); return n; }
int main(int argc,char**argv){
  if(argc<7){ fprintf(stderr,"usage: %s transvections.bin targets_labeled.txt covers_hex.txt max_steps seed0 threads [out]\n",argv[0]); return 2; }
  FILE *f=fopen(argv[1],"rb"); if(!f){perror(argv[1]);return 2;} if(fread(P,sizeof(uint16_t),(size_t)NTR*NL,f)!=(size_t)NTR*NL){fprintf(stderr,"short transvection file\n");return 2;} fclose(f);
  memset(KW,0,sizeof(KW)); memset(KL,0,sizeof(KL));
  f=fopen(argv[2],"r"); if(!f){perror(argv[2]);return 2;} char buf[8192]; int nk=0;
  while(fgets(buf,sizeof(buf),f)){
    char *p=buf; while(*p==' '||*p=='\t')p++; if(*p=='\n'||*p=='\r'||*p=='#'||!*p)continue;
    uint64_t w[NW]; if(!parse_hex(p,w)||pcl(w)!=100){fprintf(stderr,"bad target line\n");return 2;}
    char *q=p+100; while(*q==' '||*q=='\t')q++; if(q[0]!='O'||q[1]<'1'||q[1]>'6'){fprintf(stderr,"bad label\n");return 2;} unsigned char lab=(unsigned char)(q[1]-'1');
    int slot=(int)(hashw(w)&(HTS-1)); while(KL[slot]) slot=(slot+1)&(HTS-1); memcpy(KW[slot],w,sizeof(w)); KL[slot]=lab+1; nk++;
  } fclose(f); fprintf(stderr,"loaded targets n=%d\n",nk);
  uint64_t CW[8192][NW]; int nc=0; f=fopen(argv[3],"r"); if(!f){perror(argv[3]);return 2;}
  while(fgets(buf,sizeof(buf),f)){
    char *p=buf; while(*p==' '||*p=='\t')p++; if(*p=='\n'||*p=='\r'||*p=='#'||!*p)continue;
    uint64_t w[NW]; if(!parse_hex(p,w)||pcl(w)!=100){fprintf(stderr,"bad cover line nc=%d\n",nc);return 2;} memcpy(CW[nc],w,sizeof(w)); nc++; if(nc>=8192){fprintf(stderr,"too many covers\n");return 2;}
  } fclose(f); fprintf(stderr,"loaded covers n=%d\n",nc);
  long long max_steps=atoll(argv[4]); unsigned long long seed0=strtoull(argv[5],NULL,10); int threads=atoi(argv[6]);
  long long *hits=(long long*)calloc(nc,sizeof(long long)); unsigned char *labs=(unsigned char*)calloc(nc,1); uint64_t (*terms)[NW]=(uint64_t(*)[NW])calloc(nc,sizeof(uint64_t[NW]));
  omp_set_num_threads(threads); double T0=now_s();
  #pragma omp parallel for schedule(dynamic,1)
  for(int ci=0;ci<nc;ci++){
    uint64_t rng=seed0+0x9E3779B97F4A7C15ULL*(uint64_t)(ci+1); int cur[100]; int k=0;
    for(int l=0;l<NL&&k<100;l++) if((CW[ci][l>>6]>>(l&63))&1) cur[k++]=l;
    for(long long step=1;step<=max_steps;step++){
      int r=(int)((rnd64(&rng)>>32)%NTR); const uint16_t *row=P[r]; for(int i=0;i<100;i++) cur[i]=row[cur[i]];
      uint64_t w[NW]; memset(w,0,sizeof(w)); for(int i=0;i<100;i++){int l=cur[i]; w[l>>6]|=1ULL<<(l&63);}
      unsigned char lab=0; if(mask_member(w,&lab)){ hits[ci]=step; labs[ci]=lab; memcpy(terms[ci],w,sizeof(w)); break; }
    }
  }
  double el=now_s()-T0;
  FILE *of=argc>7?fopen(argv[7],"w"):stdout;
  for(int ci=0;ci<nc;ci++){
    fprintf(of,"%d\t%lld\t%llu\t",ci,hits[ci],(unsigned long long)max_steps);
    if(hits[ci]>0) fprintf(of,"O%d\t",(int)labs[ci]); else fprintf(of,"MISS\t");
    for(int i=0;i<100;i++){int l=0; for(int k=0;k<100;k++) if((CW[ci][l>>6]>>(l&63))&1){ } }
    // print original candidate hex for record
    for(int i=99;i>=0;i--){ int nib=0; for(int b=0;b<4;b++){int idx=i*4+b; if((CW[ci][idx>>6]>>(idx&63))&1) nib|=1<<b;} fprintf(of,"%c",nib<10?'0'+nib:'a'+nib-10); }
    fprintf(of,"\n");
  }
  if(of!=stdout) fclose(of);
  fprintf(stderr,"CLASSIFY_DONE covers=%d wall=%.3f\n",nc,el);
  return 0;
}

