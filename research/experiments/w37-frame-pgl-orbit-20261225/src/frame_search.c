#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int N, NL, NY;
static int Pc[400][4];
static int Lp[400][8];
static int Y0[100];
static int isY0[400];
static int lop[400][400];
static int inter[400][400];
static int freeThr[400][6];
static int canonIdx[2401];
static int y0th[400][2];
static int inv7[7] = {0,1,4,5,2,3,6};

static inline int md(int x){ x%=7; if(x<0) x+=7; return x; }

static int det4(int A[4][4], int *out){
    // 4x4 determinant mod 7 by elimination (return 1 if invertible), store det
    int M[4][4]; memcpy(M,A,sizeof(M));
    int det=1;
    for(int c=0;c<4;c++){
        int piv=-1;
        for(int r=c;r<4;r++) if(md(M[r][c])!=0){piv=r;break;}
        if(piv<0){ if(out)*out=0; return 0; }
        if(piv!=c){ int tmp; for(int k=0;k<4;k++){tmp=M[c][k];M[c][k]=M[piv][k];M[piv][k]=tmp;} det=md(-det); }
        int pv=md(M[c][c]); det=md(det*pv);
        int ip=inv7[pv];
        for(int r=c+1;r<4;r++){
            int f=md(M[r][c]*ip);
            if(f) for(int k=c;k<4;k++) M[r][k]=md(M[r][k]-f*M[c][k]);
        }
    }
    if(out)*out=det;
    return det!=0;
}

static void inv4(int A[4][4], int Inv[4][4]){
    int M[4][8];
    for(int i=0;i<4;i++){
        for(int j=0;j<4;j++) M[i][j]=md(A[i][j]);
        for(int j=0;j<4;j++) M[i][4+j]=(i==j);
    }
    for(int c=0;c<4;c++){
        int piv=-1;
        for(int r=c;r<4;r++) if(M[r][c]!=0){piv=r;break;}
        if(piv<0){ printf("singular!\n"); exit(1); }
        if(piv!=c) for(int k=0;k<8;k++){int t=M[c][k];M[c][k]=M[piv][k];M[piv][k]=t;}
        int ip=inv7[M[c][c]];
        for(int k=0;k<8;k++) M[c][k]=md(M[c][k]*ip);
        for(int r=0;r<4;r++) if(r!=c && M[r][c]){
            int f=M[r][c];
            for(int k=0;k<8;k++) M[r][k]=md(M[r][k]-f*M[c][k]);
        }
    }
    for(int i=0;i<4;i++) for(int j=0;j<4;j++) Inv[i][j]=M[i][4+j];
}

static int canon_point(const int v[4]){
    int k=-1;
    for(int i=0;i<4;i++) if(md(v[i])!=0){k=i;break;}
    if(k<0) return -1;
    int ip=inv7[md(v[k])];
    int c[4];
    for(int i=0;i<4;i++) c[i]=md(v[i]*ip);
    int code=((c[0]*7+c[1])*7+c[2])*7+c[3];
    return canonIdx[code];
}

static int map_point(const int M[4][4], int pidx){
    int v[4];
    for(int r=0;r<4;r++){
        int s=0;
        for(int c=0;c<4;c++) s += M[r][c]*Pc[pidx][c];
        v[r]=md(s);
    }
    return canon_point(v);
}

int main(){
    FILE *f=fopen("output/frame_data.txt","r");
    if(!f){ printf("no data\n"); return 1; }
    if(fscanf(f,"%d %d %d",&N,&NL,&NY)!=3) return 1;
    for(int i=0;i<N;i++) for(int j=0;j<4;j++) fscanf(f,"%d",&Pc[i][j]);
    for(int i=0;i<NL;i++) for(int j=0;j<8;j++) fscanf(f,"%d",&Lp[i][j]);
    for(int i=0;i<NY;i++) fscanf(f,"%d",&Y0[i]);
    fclose(f);
    memset(isY0,0,sizeof(isY0));
    for(int i=0;i<NY;i++) isY0[Y0[i]]=1;
    memset(canonIdx,-1,sizeof(canonIdx));
    for(int i=0;i<N;i++){
        int c[4];
        for(int j=0;j<4;j++) c[j]=Pc[i][j];
        int code=((c[0]*7+c[1])*7+c[2])*7+c[3];
        canonIdx[code]=i;
    }
    for(int i=0;i<NL;i++) for(int j=0;j<NL;j++){ lop[i][j]=-1; inter[i][j]=-1; }
    // points on line set for inter
    for(int i=0;i<NL;i++){
        for(int a=0;a<8;a++) for(int b=0;b<8;b++) lop[Lp[i][a]][Lp[i][b]]=i;
    }
    for(int i=0;i<NL;i++) for(int j=0;j<NL;j++){
        if(i==j) continue;
        int found=-1;
        for(int a=0;a<8 && found<0;a++){
            int p=Lp[i][a];
            for(int b=0;b<8;b++) if(Lp[j][b]==p){ found=p; break; }
        }
        inter[i][j]=found;
    }
    memset(freeThr,0,sizeof(freeThr));
    int fcnt[400]; memset(fcnt,0,sizeof(fcnt));
    memset(y0th,-1,sizeof(y0th)); int ycnt[400]; memset(ycnt,0,sizeof(ycnt));
    for(int i=0;i<NL;i++){
        for(int a=0;a<8;a++){
            int p=Lp[i][a];
            if(!isY0[i]){ freeThr[p][fcnt[p]++]=i; }
            else { y0th[p][ycnt[p]++]=i; }
        }
    }
    // choose frame p1..p4
    int p1=-1,p2=-1,p3=-1,p4=-1,L0=-1,L1=-1,L2=-1,L3=-1;
    int chosen=0;
    for(p1=0;p1<N && !chosen;p1++){
        for(int t0=0;t0<2 && !chosen;t0++){
            L0=y0th[p1][t0]; L1=y0th[p1][1-t0];
            for(int a0=0;a0<8 && !chosen;a0++){
                p2=Lp[L0][a0]; if(p2==p1) continue;
                L2 = (y0th[p2][0]==L0)? y0th[p2][1] : y0th[p2][0];
                for(int a1=0;a1<8 && !chosen;a1++){
                    p3=Lp[L1][a1]; if(p3==p1) continue;
                    L3 = (y0th[p3][0]==L1)? y0th[p3][1] : y0th[p3][0];
                    if(L2==L3 || L2<0 || L3<0) continue;
                    int q4=inter[L2][L3];
                    if(q4<0 || q4==p1 || q4==p2 || q4==p3) continue;
                    int A[4][4],dd;
                    for(int j=0;j<4;j++){ A[j][0]=Pc[p1][j]; A[j][1]=Pc[p2][j]; A[j][2]=Pc[p3][j]; A[j][3]=Pc[q4][j]; }
                    if(!det4(A,&dd)) continue;
                    p4=q4; chosen=1;
                }
            }
        }
    }
    if(!chosen){ printf("no frame\n"); return 1; }
    p1--;
    printf("frame p1=%d p2=%d p3=%d p4=%d L0=%d L1=%d L2=%d L3=%d\n",p1,p2,p3,p4,L0,L1,L2,L3);
    fflush(stdout);
    int P[4][4], Pinv[4][4];
    for(int j=0;j<4;j++){ P[j][0]=Pc[p1][j]; P[j][1]=Pc[p2][j]; P[j][2]=Pc[p3][j]; P[j][3]=Pc[p4][j]; }
    inv4(P,Pinv);

    long long cand=0, tested=0;
    FILE *out=fopen("output/frame_search_result.txt","w");
    for(int F0=0; F0<NL; F0++){
        if(isY0[F0]) continue;
        for(int ai=0; ai<8; ai++) for(int bi=0; bi<8; bi++){
            if(ai==bi) continue;
            int q1=Lp[F0][ai], q2=Lp[F0][bi];
            for(int i1=0;i1<6;i1++){
                int F1=freeThr[q1][i1]; if(F1==F0) continue;
                for(int ci=0; ci<8; ci++){
                    int q3=Lp[F1][ci]; if(q3==q1) continue;
                    for(int i2=0;i2<6;i2++){
                        int F2=freeThr[q2][i2]; if(F2==F0 || F2==F1) continue;
                        for(int i3=0;i3<6;i3++){
                            int F3=freeThr[q3][i3]; if(F3==F1 || F3==F2) continue;
                            int q4=inter[F2][F3]; if(q4<0) continue;
                            if(q4==q1||q4==q2||q4==q3) continue;
                            cand++;
                            int Q[4][4];
                            for(int j=0;j<4;j++){ Q[j][0]=Pc[q1][j]; Q[j][1]=Pc[q2][j]; Q[j][2]=Pc[q3][j]; Q[j][3]=Pc[q4][j]; }
                            int dd;
                            if(!det4(Q,&dd)) continue;
                            tested++;
                            int M[4][4];
                            for(int a=0;a<4;a++) for(int b=0;b<4;b++){
                                int s=0; for(int k=0;k<4;k++) s+=Q[a][k]*Pinv[k][b];
                                M[a][b]=md(s);
                            }
                            int ok=1;
                            for(int t=0;t<NY;t++){
                                int li=Y0[t];
                                int u=Lp[li][0], v=Lp[li][1];
                                int iu=map_point(M,u), iv=map_point(M,v);
                                int im = (iu>=0&&iv>=0)? lop[iu][iv] : -1;
                                if(im<0 || isY0[im]){ ok=0; break; }
                            }
                            if(ok){
                                fprintf(out,"FOUND\n");
                                for(int a=0;a<4;a++){ for(int b=0;b<4;b++) fprintf(out,"%d ",M[a][b]); fprintf(out,"\n"); }
                                fclose(out);
                                printf("FOUND after cand=%lld tested=%lld\n",cand,tested);
                                return 0;
                            }
                        }
                    }
                }
            }
        }
        if(F0%50==0){ printf("F0=%d cand=%lld tested=%lld\n",F0,cand,tested); fflush(stdout); }
    }
    fprintf(out,"NONE\n");
    fclose(out);
    printf("NONE cand=%lld tested=%lld\n",cand,tested);
    return 0;
}
