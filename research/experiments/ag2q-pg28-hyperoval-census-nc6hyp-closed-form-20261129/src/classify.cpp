#include "common.hpp"
#include <unordered_map>
#include <unordered_set>
#include <ctime>
#include <string>
// ---------- helpers ----------
static PG& P=pg();
static int sq8[8];
struct Key10 { uint64_t a=0,b=0; bool operator==(const Key10&o)const{return a==o.a&&b==o.b;} };
struct H10 { size_t operator()(const Key10&k)const{return std::hash<uint64_t>()(k.a*0x9E3779B97F4A7C15ULL ^ k.b);} };
static Key10 key10(const int*pts){ Key10 k; for(int i=0;i<9;i++) k.a |= (uint64_t)pts[i]<<(7*i); k.b=pts[9]; return k; }
static uint64_t key6(const int*pts){ uint64_t k=0; for(int i=0;i<6;i++) k |= (uint64_t)pts[i]<<(6*i); return k; } // affine ids < 64
// point id lookup
static int idOf[8][8][8]; // by (x,y,z) normalized (first nonzero = 1)
static void buildIdOf(){
  memset(idOf,-1,sizeof idOf);
  for(int p=0;p<73;p++) idOf[P.px[p]][P.py[p]][P.pz[p]]=p;
}
static inline int normId(int x,int y,int z){
  // canonical representatives: z!=0 -> (x/z, y/z, 1); z==0,y!=0 -> (1, y/x, 0) or (0,1,0); z==0,y==0 -> (1,0,0)
  if(z){ int iz=gf::inv(z); return idOf[gf::mul(x,iz)][gf::mul(y,iz)][1]; }
  if(y){ if(x){ int ix=gf::inv(x); return idOf[1][gf::mul(y,ix)][0]; } return idOf[0][1][0]; }
  if(x) return idOf[1][0][0];
  return -1;
}
// ---------- main ----------
int main(int argc,char**argv){
  for(int i=0;i<8;i++) sq8[i]=gf::mul(i,i);
  buildIdOf();
  // ---- load census hyperovals ----
  FILE* f=fopen(argv[1],"rb");
  std::vector<int> hyps; unsigned char buf[10]; long long H=0;
  std::unordered_set<Key10,H10> censusSet;
  while(fread(buf,1,10,f)==10){ H++; int q10[10]; for(int i=0;i<10;i++){ hyps.push_back(buf[i]); q10[i]=buf[i]; } censusSet.insert(key10(q10)); }
  fclose(f);
  fprintf(stdout,"census_hyperovals=%lld\n",H);
  // ---- enumerate quadratic forms up to scalar -> conics ----
  int coef[6]; // a x^2 + b y^2 + c z^2 + d xy + e xz + g yz
  std::vector<std::array<int,9>> conicPts; // zero points
  std::vector<int> conicNuc;
  long long nForms=0, nConics=0;
  long long cntK[10]={0}; long long nucAffineByK[10]={0}, nucInfByK[10]={0};
  for(coef[0]=0;coef[0]<8;coef[0]++)for(coef[1]=0;coef[1]<8;coef[1]++)for(coef[2]=0;coef[2]<8;coef[2]++)
  for(coef[3]=0;coef[3]<8;coef[3]++)for(coef[4]=0;coef[4]<8;coef[4]++)for(coef[5]=0;coef[5]<8;coef[5]++){
    int first=0; while(first<6 && coef[first]==0) first++;
    if(first==6) continue;
    if(coef[first]!=1) continue; // canonical representative up to scalar
    nForms++;
    int a=coef[0],b=coef[1],c=coef[2],d=coef[3],e=coef[4],g=coef[5];
    int zs[16], nz=0;
    for(int p=0;p<73;p++){
      int x=P.px[p],y=P.py[p],z=P.pz[p];
      int v = gf::add(gf::add(gf::add(gf::mul(a,sq8[x]),gf::mul(b,sq8[y])),gf::add(gf::mul(c,sq8[z]),gf::mul(d,gf::mul(x,y)))),
                      gf::add(gf::mul(e,gf::mul(x,z)),gf::mul(g,gf::mul(y,z))));
      if(v==0 && nz<16) zs[nz++]=p;
    }
    if(nz!=9) continue;
    // exclude double line: all 9 zeros collinear?
    int L=P.pairLine[zs[0]][zs[1]]; bool collin=true;
    for(int i=2;i<9;i++) if(L!=P.pairLine[zs[0]][zs[i]]) {collin=false;break;}
    if(collin) continue; // degenerate (double line)
    nConics++;
    // nucleus: tangent at zs[0] and zs[1]
    int nuc=-1; bool nucOK=false;
    {
      int x1=P.px[zs[0]],y1=P.py[zs[0]],z1=P.pz[zs[0]];
      int l1x=gf::add(gf::mul(d,y1),gf::mul(e,z1));
      int l1y=gf::add(gf::mul(d,x1),gf::mul(g,z1));
      int l1z=gf::add(gf::mul(e,x1),gf::mul(g,y1));
      int x2=P.px[zs[1]],y2=P.py[zs[1]],z2=P.pz[zs[1]];
      int l2x=gf::add(gf::mul(d,y2),gf::mul(e,z2));
      int l2y=gf::add(gf::mul(d,x2),gf::mul(g,z2));
      int l2z=gf::add(gf::mul(e,x2),gf::mul(g,y2));
      // cross product
      int nx=gf::add(gf::mul(l1y,l2z),gf::mul(l1z,l2y));
      int ny=gf::add(gf::mul(l1z,l2x),gf::mul(l1x,l2z));
      int nz2=gf::add(gf::mul(l1x,l2y),gf::mul(l1y,l2x));
      if(nx||ny||nz2){ nuc=normId(nx,ny,nz2); if(nuc>=0) nucOK=true; }
    }
    if(!nucOK){ fprintf(stdout,"FAIL nucleus conic %lld\n",nConics); return 1; }
    // verify nucleus on tangent at zs[2]
    {
      int x3=P.px[zs[2]],y3=P.py[zs[2]],z3=P.pz[zs[2]];
      int l3x=gf::add(gf::mul(d,y3),gf::mul(e,z3));
      int l3y=gf::add(gf::mul(d,x3),gf::mul(g,z3));
      int l3z=gf::add(gf::mul(e,x3),gf::mul(g,y3));
      int v=gf::add(gf::add(gf::mul(l3x,P.px[nuc]),gf::mul(l3y,P.py[nuc])),gf::mul(l3z,P.pz[nuc]));
      if(v!=0){ fprintf(stdout,"FAIL nucleus tangency conic %lld\n",nConics); return 1; }
      // nucleus not on conic
      int x=P.px[nuc],y=P.py[nuc],z=P.pz[nuc];
      int fv = gf::add(gf::add(gf::add(gf::mul(a,sq8[x]),gf::mul(b,sq8[y])),gf::add(gf::mul(c,sq8[z]),gf::mul(d,gf::mul(x,y)))),
                      gf::add(gf::mul(e,gf::mul(x,z)),gf::mul(g,gf::mul(y,z))));
      if(fv==0){ fprintf(stdout,"FAIL nucleus on conic %lld\n",nConics); return 1; }
    }
    int k=0; for(int i=0;i<9;i++) if(zs[i]<64) k++;
    cntK[k]++;
    if(nuc<64) nucAffineByK[k]++; else nucInfByK[k]++;
    std::array<int,9> arr; for(int i=0;i<9;i++) arr[i]=zs[i];
    conicPts.push_back(arr); conicNuc.push_back(nuc);
  }
  fprintf(stdout,"forms_up_to_scalar=%lld\nconics=%lld\n",nForms,nConics);
  fprintf(stdout,"conics_by_affine_k: k7=%lld k8=%lld k9=%lld\n",cntK[7],cntK[8],cntK[9]);
  fprintf(stdout,"nucleus_affine_by_k: k7=%lld k8=%lld k9=%lld\n",nucAffineByK[7],nucAffineByK[8],nucAffineByK[9]);
  fprintf(stdout,"nucleus_inf_by_k:    k7=%lld k8=%lld k9=%lld\n",nucInfByK[7],nucInfByK[8],nucInfByK[9]);
  if(nConics!=H){ fprintf(stdout,"FAIL conics(%lld) != hyperovals(%lld)\n",nConics,H); return 1; }
  // ---- regular hyperoval construction set ----
  std::unordered_map<Key10,int,H10> regMap;
  for(size_t i=0;i<conicPts.size();i++){
    int pts[10]; for(int j=0;j<9;j++) pts[j]=conicPts[i][j]; pts[9]=conicNuc[i];
    // sort 10
    for(int a2=0;a2<10;a2++)for(int b2=a2+1;b2<10;b2++) if(pts[b2]<pts[a2]){int t=pts[a2];pts[a2]=pts[b2];pts[b2]=t;}
    // arc check
    for(int a2=0;a2<10;a2++)for(int b2=a2+1;b2<10;b2++){int L=P.pairLine[pts[a2]][pts[b2]];
      for(int c2=b2+1;c2<10;c2++) if(L==P.pairLine[pts[a2]][pts[c2]]){fprintf(stdout,"FAIL regular hyperoval not arc conic %zu\n",i);return 1;}}
    regMap[key10(pts)]++;
  }
  fprintf(stdout,"regular_hyperovals_distinct=%zu\n",regMap.size());
  if(regMap.size()!=censusSet.size()){ fprintf(stdout,"FAIL regular(%zu) != census(%zu)\n",regMap.size(),censusSet.size()); return 1; }
  bool setEq = true;
  for(auto&kv:regMap) if(kv.second!=1){fprintf(stdout,"FAIL regular conic multiplicity %d\n",kv.second);return 1;}
  for(auto&k:censusSet) if(regMap.find(k)==regMap.end()){setEq=false;break;}
  if(!setEq){ fprintf(stdout,"FAIL set equality\n"); return 1; }
  fprintf(stdout,"ALL_REGULAR=PASS (census set == conic+nucleus construction)\n");
  // ---- S_conic and S_nuc dicts ----
  std::unordered_set<uint64_t> sConic; std::unordered_set<uint64_t> sNuc;
  long long sConicEntries=0, sNucEntries=0;
  int tmp[6];
  for(size_t i=0;i<conicPts.size();i++){
    int aff[9], na=0; for(int j=0;j<9;j++) if(conicPts[i][j]<64) aff[na++]=conicPts[i][j];
    // 6-subsets of affine conic points
    for(int a=0;a<na;a++)for(int b=a+1;b<na;b++)for(int c=b+1;c<na;c++)
    for(int d=c+1;d<na;d++)for(int e=d+1;e<na;e++)for(int g2=e+1;g2<na;g2++){
      int t6[6]={aff[a],aff[b],aff[c],aff[d],aff[e],aff[g2]};
      for(int x=0;x<6;x++)for(int y=x+1;y<6;y++) if(t6[y]<t6[x]){int t=t6[x];t6[x]=t6[y];t6[y]=t;}
      uint64_t kk=key6(t6); sConicEntries++;
      if(!sConic.insert(kk).second){ fprintf(stdout,"FAIL conic 6-subset dup\n"); return 1; }
    }
    if(conicNuc[i]<64){
      for(int a=0;a<na;a++)for(int b=a+1;b<na;b++)for(int c=b+1;c<na;c++)
      for(int d=c+1;d<na;d++)for(int e=d+1;e<na;e++){
        int t6[6]={conicNuc[i],aff[a],aff[b],aff[c],aff[d],aff[e]};
        for(int x=0;x<6;x++)for(int y=x+1;y<6;y++) if(t6[y]<t6[x]){int t=t6[x];t6[x]=t6[y];t6[y]=t;}
        sNucEntries++;
        if(!sNuc.insert(key6(t6)).second){ fprintf(stdout,"FAIL nucleus 6-set dup conic %zu\n",i); return 1; }
      }
    }
  }
  fprintf(stdout,"s_conic=%lld (unique %zu)\ns_nuc=%lld (unique %zu)\n",sConicEntries,sConic.size(),sNucEntries,sNuc.size());
  // disjoint?
  for(auto&k:sNuc) if(sConic.count(k)){ fprintf(stdout,"FAIL sNuc intersects sConic\n"); return 1; }
  fprintf(stdout,"S_DISJOINT=PASS\n");
  // identity
  long long identity = cntK[9]*126 + cntK[7]*21;
  fprintf(stdout,"identity = k9*126 + k7*21 = %lld*126 + %lld*21 = %lld\n",cntK[9],cntK[7],identity);
  if(identity!=1919232){ fprintf(stdout,"FAIL identity\n"); return 1; }
  if((long long)sNuc.size()!=identity){ fprintf(stdout,"FAIL sNuc size vs identity\n"); return 1; }
  // ---- multiplicity from census hyperovals ----
  std::unordered_map<uint64_t,int> hyp6;
  long long hyp6Entries=0;
  for(long long h=0;h<H;h++){
    int pts[10]; for(int i=0;i<10;i++) pts[i]=hyps[h*10+i];
    int aff[10],na=0; for(int i=0;i<10;i++) if(pts[i]<64) aff[na++]=pts[i];
    if(na<6) { fprintf(stdout,"FAIL hyperoval with <6 affine\n"); return 1; }
    for(int a=0;a<na;a++)for(int b=a+1;b<na;b++)for(int c=b+1;c<na;c++)
    for(int d=c+1;d<na;d++)for(int e=d+1;e<na;e++)for(int g2=e+1;g2<na;g2++){
      int t6[6]={aff[a],aff[b],aff[c],aff[d],aff[e],aff[g2]};
      for(int x=0;x<6;x++)for(int y=x+1;y<6;y++) if(t6[y]<t6[x]){int t=t6[x];t6[x]=t6[y];t6[y]=t;}
      hyp6[key6(t6)]++; hyp6Entries++;
    }
  }
  long long maxMult=0; size_t uniq=hyp6.size();
  for(auto&kv:hyp6) if(kv.second>maxMult) maxMult=kv.second;
  fprintf(stdout,"hyp6_entries=%lld unique=%zu max_multiplicity=%lld\n",hyp6Entries,uniq,maxMult);
  // check hyp6 keys == sConic ∪ sNuc
  bool covOK=true; long long nCon=0,nNuc=0,nOther=0;
  for(auto&kv:hyp6){ if(sConic.count(kv.first)) nCon++; else if(sNuc.count(kv.first)) nNuc++; else {nOther++; covOK=false;} }
  fprintf(stdout,"hyp6 class: conic=%lld nucleus=%lld other=%lld\n",nCon,nNuc,nOther);
  if(!covOK || maxMult!=1){ fprintf(stdout,"FAIL multiplicity/coverage\n"); return 1; }
  if(uniq != sConic.size()+sNuc.size()){ fprintf(stdout,"FAIL union size %zu vs %zu\n",uniq,sConic.size()+sNuc.size()); return 1; }
  fprintf(stdout,"HYPEROVAL_6SUBSET_UNIQUENESS=PASS\n");
  // ---- AG(2,8) 6-cap DFS census ----
  // blocked mask over 64 affine points using PG lines (affine part)
  int chosen6[8]; uint64_t blk[8];
  long long tot=0,clsConic=0,clsHyp=0,clsComplete=0,clsMiddle=0,completeButPgExt=0;
  auto dfs6=[&](auto&&self,int depth)->void{
    if(depth==6){
      tot++;
      int t6[6]; for(int i=0;i<6;i++) t6[i]=chosen6[i];
      uint64_t kk=key6(t6);
      if(sConic.count(kk)){clsConic++;return;}
      if(sNuc.count(kk)){clsHyp++;return;}
      if((blk[6] & 0xFFFFFFFFFFFFFFFFULL)==~0ULL){ clsComplete++;
        // PG-extendability: any infinity point (64..72) not collinear with any two chosen
        for(int q=64;q<73;q++){
          bool ok=true;
          for(int i=0;i<6&&ok;i++)for(int j=i+1;j<6;j++){ if(P.pairLine[t6[i]][t6[j]]==P.pairLine[t6[i]][q] && P.pairLine[t6[i]][t6[j]]==P.pairLine[t6[j]][q]) { ok=false; break; } }
          if(ok){ completeButPgExt++; break; }
        }
        return;
      }
      clsMiddle++; return;
    }
    int start = depth? chosen6[depth-1]+1:0;
    for(int p=start;p<64;p++){
      if((blk[depth]>>p)&1) continue;
      uint64_t nb = blk[depth] | (1ULL<<p);
      for(int i=0;i<depth;i++){ int L=P.pairLine[p][chosen6[i]];
        for(int k2=0;k2<9;k2++){ int q=P.linePts[L][k2]; if(q<64) nb |= 1ULL<<q; } }
      blk[depth+1]=nb; chosen6[depth]=p; self(self,depth+1);
    }
  };
  blk[0]=0;
  clock_t t0=clock();
  dfs6(dfs6,0);
  fprintf(stdout,"ag6_total=%lld conic=%lld hyperoval_nuc=%lld complete=%lld middle=%lld complete_but_pg_ext=%lld\n",
    tot,clsConic,clsHyp,clsComplete,clsMiddle,completeButPgExt);
  fprintf(stdout,"ag6_dfs_wall_s=%.1f\n",(double)(clock()-t0)/CLOCKS_PER_SEC);
  if(tot!=4158336||clsConic!=1279488||clsHyp!=1919232||clsComplete!=959616||clsMiddle!=0||completeButPgExt!=0){
    fprintf(stdout,"FAIL census\n"); return 1; }
  fprintf(stdout,"AG6_CENSUS=PASS (4,158,336 = 1,279,488 + 1,919,232 + 959,616 + 0, all complete are PG-complete u=0)\n");
  // ---- PGL(3,8) orbit of first hyperoval ----
  // generators: diag(lambda,1,1) with lambda primitive (2); 3-cycle perm; transvection I+E12 (row action on column vectors)
  int lam=2;
  int G[3][3][3];
  // g1
  memset(G[0],0,sizeof G[0]); G[0][0][0]=lam; G[0][1][1]=1; G[0][2][2]=1;
  // g2: e1->e2->e3->e1 : M columns: images: e1|->e2 means column1 = e2
  memset(G[1],0,sizeof G[1]); G[1][1][0]=1; G[1][2][1]=1; G[1][0][2]=1;
  // g3: x -> x, y -> y + x? transvection: (x,y,z)->(x, y+x, z)
  memset(G[2],0,sizeof G[2]); G[2][0][0]=1; G[2][1][0]=1; G[2][1][1]=1; G[2][2][2]=1;
  auto applyMat=[&](const int M[3][3], int p){
    int x=P.px[p],y=P.py[p],z=P.pz[p];
    int nx=gf::add(gf::add(gf::mul(M[0][0],x),gf::mul(M[0][1],y)),gf::mul(M[0][2],z));
    int ny=gf::add(gf::add(gf::mul(M[1][0],x),gf::mul(M[1][1],y)),gf::mul(M[1][2],z));
    int nz=gf::add(gf::add(gf::mul(M[2][0],x),gf::mul(M[2][1],y)),gf::mul(M[2][2],z));
    return normId(nx,ny,nz);
  };
  // BFS
  std::vector<int> first10(hyps.begin(),hyps.begin()+10);
  Key10 k0=key10(first10.data());
  std::unordered_set<Key10,H10> visited; visited.insert(k0);
  std::vector<Key10> queue{k0}; std::vector<std::array<int,10>> qpts; qpts.push_back({});
  for(int i=0;i<10;i++) qpts[0][i]=first10[i];
  size_t qi=0; long long orbitEdges=0;
  while(qi<queue.size()){
    auto pts=qpts[qi]; qi++;
    for(int gi=0;gi<3;gi++){
      std::array<int,10> np;
      for(int i=0;i<10;i++) np[i]=applyMat(G[gi],pts[i]);
      for(int a2=0;a2<10;a2++)for(int b2=a2+1;b2<10;b2++) if(np[b2]<np[a2]){int t=np[a2];np[a2]=np[b2];np[b2]=t;}
      Key10 kk=key10(np.data());
      orbitEdges++;
      if(visited.insert(kk).second){ queue.push_back(kk); qpts.push_back(np); }
    }
    if(visited.size()>17000000){ fprintf(stdout,"FAIL orbit explosion\n"); return 1; }
  }
  // orbit closure under generators must be checked: also verify orbit subset of census
  bool sub=true; for(auto&k:visited) if(!censusSet.count(k)){sub=false;break;}
  fprintf(stdout,"orbit_size=%zu orbit_edges=%lld subset_of_census=%s\n",visited.size(),orbitEdges,sub?"yes":"NO");
  long long pgl = 511LL*504*448/7;
  fprintf(stdout,"PGL(3,8)_order=%lld stabilizer=%lld (expect 504)\n",pgl,pgl/(long long)visited.size());
  if(visited.size()!=32704 || pgl/(long long)visited.size()!=504 || !sub){ fprintf(stdout,"FAIL orbit\n"); return 1; }
  fprintf(stdout,"ORBIT=PASS single orbit, stabilizer 504 = PGL(2,8)\n");
  fprintf(stdout,"ALL=PASS\n");
  return 0;
}
