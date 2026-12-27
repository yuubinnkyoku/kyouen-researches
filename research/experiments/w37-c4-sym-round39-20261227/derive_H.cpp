// Derive H = setwise stabilizer of anchor C4 in PSp(4,7) from five tracked
// line-permutation generators, via BFS orbit of the sorted anchor tuple and
// random Schreier generators. Verified closure size == 144 and |orbit|=960400.
#include <bits/stdc++.h>
using namespace std;
static uint16_t G[5][400];
static inline uint64_t enc4(const array<int,4>&t){return (uint64_t)t[0]|((uint64_t)t[1]<<10)|((uint64_t)t[2]<<20)|((uint64_t)t[3]<<30);}
static array<int,4> sort4(array<int,4> t){sort(t.begin(),t.end());return t;}
static uint64_t rngstate=0x123456789abcdefULL;
static uint64_t rnd(){rngstate^=rngstate<<13;rngstate^=rngstate>>7;rngstate^=rngstate<<17;return rngstate;}
int main(){
  FILE*f=fopen("generators_5x400.u16","rb"); if(!f){perror("gen");return 1;}
  if(fread(G,2,5*400,f)!=5*400){perror("read");return 1;} fclose(f);
  for(int g=0;g<5;g++){ vector<int> seen(400,0); for(int l=0;l<400;l++){ if(G[g][l]>=400) {fprintf(stderr,"bad perm\n");return 2;} seen[G[g][l]]++; } for(int l=0;l<400;l++) if(seen[l]!=1){fprintf(stderr,"not perm\n");return 2;} }
  array<int,4> root={0,7,329,16}; root=sort4(root);
  vector<array<int,4>> states; states.reserve(1000000);
  vector<int> parent, pgen;
  unordered_map<uint64_t,int> idx; idx.reserve(2000000); idx.max_load_factor(0.5);
  states.push_back(root); parent.push_back(-1); pgen.push_back(-1); idx[enc4(root)]=0;
  for(size_t qi=0; qi<states.size(); qi++){
    auto T=states[qi];
    for(int s=0;s<5;s++){
      array<int,4> U; for(int i=0;i<4;i++) U[i]=G[s][T[i]]; U=sort4(U);
      uint64_t k=enc4(U);
      auto it=idx.find(k);
      if(it==idx.end()){ int ni=states.size(); idx.emplace(k,ni); states.push_back(U); parent.push_back((int)qi); pgen.push_back(s); }
    }
  }
  fprintf(stderr,"orbit size %zu\n",states.size());
  if(states.size()!=960400){fprintf(stderr,"EXPECTED 960400\n");return 3;}
  // reconstruct word root->state: returns perm w with w[l] = image of line l
  auto reconstruct=[&](int id)->vector<uint16_t>{
    vector<int> path; for(int x=id; parent[x]>=0; x=parent[x]) path.push_back(pgen[x]);
    vector<uint16_t> w(400); for(int l=0;l<400;l++) w[l]=l;
    for(int i=(int)path.size()-1;i>=0;i--){ int s=path[i]; vector<uint16_t> nw(400); for(int l=0;l<400;l++) nw[l]=G[s][w[l]]; w.swap(nw); }
    return w;
  };
  // closure of generated subgroup H
  auto closure=[&](const vector<vector<uint16_t>>& gens)->vector<vector<uint16_t>>{
    vector<vector<uint16_t>> H; H.reserve(144);
    set<vector<uint16_t>> seen;
    vector<uint16_t> id(400); for(int l=0;l<400;l++) id[l]=l;
    H.push_back(id); seen.insert(id);
    for(size_t qi=0; qi<H.size(); qi++){
      auto a=H[qi];
      for(auto &g:gens){
        vector<uint16_t> b(400); for(int l=0;l<400;l++) b[l]=g[a[l]];
        if(seen.find(b)==seen.end()){ seen.insert(b); H.push_back(b); if(H.size()>200) return H; }
      }
    }
    return H;
  };
  vector<vector<uint16_t>> hgens;
  fprintf(stderr,"sampling Schreier generators...\n");
  for(int trial=0; trial<400; trial++){
    int ti=rnd()%states.size(); int s=rnd()%5;
    auto T=states[ti];
    array<int,4> U; for(int i=0;i<4;i++) U[i]=G[s][T[i]]; U=sort4(U);
    int ui=idx[enc4(U)];
    auto wT=reconstruct(ti); auto wU=reconstruct(ui);
    vector<uint16_t> invU(400); for(int l=0;l<400;l++) invU[wU[l]]=l;
    vector<uint16_t> h(400);
    for(int l=0;l<400;l++) h[l]=invU[G[s][wT[l]]];
    // check h fixes root setwise
    array<int,4> R; for(int i=0;i<4;i++) R[i]=h[root[i]]; R=sort4(R);
    if(R!=root){fprintf(stderr,"BAD schreier not in stabilizer\n");return 4;}
    // check h is perm
    // add if not already in current closure
    auto H=closure(hgens);
    bool have=false;
    for(auto &x:H) if(x==h){have=true;break;}
    if(have) continue;
    hgens.push_back(h);
    H=closure(hgens);
    fprintf(stderr,"trial %d added gen #%zu closure %zu\n",trial,hgens.size(),H.size());
    if(H.size()>=144) break;
  }
  auto H=closure(hgens);
  fprintf(stderr,"final closure %zu generators %zu\n",H.size(),hgens.size());
  if(H.size()!=144){fprintf(stderr,"FAIL expected144\n");return 5;}
  // verify all setwise stabilize anchor and are distinct perms
  for(auto &h:H){ array<int,4> R; for(int i=0;i<4;i++) R[i]=h[root[i]]; R=sort4(R); if(R!=root){fprintf(stderr,"BAD H elem\n");return 6;} }
  // write binary Hx400 u16 and text summary of action on lines/candidates
  FILE*o=fopen("H_144x400.u16","wb"); if(!o){perror("H");return 1;}
  for(auto &h:H) if(fwrite(h.data(),2,400,o)!=400) return 1;
  fclose(o);
  // read enum input candidates to report orbits on candidates
  FILE*fi=fopen("enum_input.txt","r"); int N,nC4; if(!fi){perror("enum");return 1;} fscanf(fi,"%d %d",&N,&nC4); vector<int>C4(nC4),cand(N); for(int i=0;i<nC4;i++)fscanf(fi,"%d",&C4[i]); for(int i=0;i<N;i++)fscanf(fi,"%d",&cand[i]); fclose(fi);
  map<int,int> line2j; for(int j=0;j<N;j++) line2j[cand[j]]=j;
  // check H maps candidate set to itself
  vector<int> orbitOf(N,-1); vector<vector<int>> orbits;
  for(int j=0;j<N;j++) if(orbitOf[j]<0){
    set<int> orb; set<int> pts;
    int rep=cand[j];
    for(auto &h:H){ int l=h[rep]; auto it=line2j.find(l); if(it==line2j.end()){fprintf(stderr,"H maps candidate to noncandidate %d->%d\n",rep,l);return 7;} if(orb.insert(it->second).second) pts.insert(l); }
    int id=orbits.size(); orbits.push_back(vector<int>(orb.begin(),orb.end()));
    for(int x:orb) orbitOf[x]=id;
  }
  printf("H order=144 orbit=%zu candidates=%d\n",states.size(),N);
  printf("candidate orbits: %zu\n",orbits.size());
  for(auto &o:orbits) printf("  size %zu rep line=%d j=%d\n",o.size(),cand[o[0]],o[0]);
  // action of H on anchor lines and saturated? just print line orbits of anchor
  map<int,set<int>> lineOrb; for(int l=0;l<400;l++){ set<int> s; for(auto &h:H) s.insert(h[l]); for(int x:s) lineOrb[x].insert(l); }
  printf("all-line orbit representatives (size40?):\n"); set<int> done;
  for(int l=0;l<400;l++) if(!done.count(l)){ set<int> orb; for(auto &h:H) orb.insert(h[l]); for(int x:orb) done.insert(x); printf("  size %zu contains 0:%d 1:%d 7:%d 8:%d\n",orb.size(),(int)orb.count(0),(int)orb.count(1),(int)orb.count(7),(int)orb.count(8)); }
  return 0;
}
