
#include <algorithm>
#include <array>
#include <cstdint>
#include <chrono>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <vector>
using V=uint64_t;

#ifndef CODE_LENGTH
#define CODE_LENGTH 31
#endif
constexpr int N=CODE_LENGTH, MID=N/2;
using Signed = __int128_t;
V marker_bound() {
 V best=0;
 for(int run=2;run<N-1;++run) {
  std::array<V,N+1> f{};f[0]=1;
  for(int i=1;i<=N-run-1;++i)
   for(int j=1;j<=run&&j<=i;++j)f[i]+=f[i-j];
  best=std::max(best,f[N-run-1]);
 }
 return best;
}
V incumbent=marker_bound();

using Row=std::array<V,N+1>;
V add(V a,V b){V c;if(__builtin_add_overflow(a,b,&c))throw std::overflow_error("add");return c;}
V mul(V a,V b){V c;if(__builtin_mul_overflow(a,b,&c))throw std::overflow_error("mul");return c;}
void mac(V& a,V b,V c){a=add(a,mul(b,c));}
Row l{},r{},b{};
struct Child{V x,y;};
void push(int d,V x,V y){
 l[d]=x;r[d]=y;
 for(int j=1;j<d&&j+d<=N;j++){mac(b[j+d],l[j],y);mac(b[j+d],r[j],x);}
 if(2*d<=N)mac(b[2*d],x,y);
}
void sub(V& x,V y){if(x<y)throw std::overflow_error("sub");x-=y;}
void pop(int d){
 for(int j=1;j<d&&j+d<=N;j++){sub(b[j+d],mul(l[j],r[d]));sub(b[j+d],mul(r[j],l[d]));}
 if(2*d<=N)sub(b[2*d],mul(l[d],r[d]));
}
V cap(int d,Row* sides=nullptr){
 Row u{},g{},m{};
 for(int j=1;j<=d;j++)m[j]=std::max(l[j],r[j]);
 V ans=b[N];
 for(int i=N-1;i>d;i--){
  V cl=0,cr=0;
  if(N-i<=d){cl=r[N-i];cr=l[N-i];}
  for(int j=1;j<=d&&i+j<N;j++) {mac(cl,r[j],g[i+j]);mac(cr,l[j],g[i+j]);}
  g[i]=std::max(cl,cr);
  if(sides)(*sides)[i]=(cl>=cr);
  mac(ans,g[i],b[i]);
 }
 for(int i=d+1;i<N-d;i++){
  u[i]=b[i];
  for(int j=1;j<=d&&i-j>d;j++)mac(u[i],m[j],u[i-j]);
  for(int j=d+1;2*j<i;j++)mac(u[i],u[j],u[i-j]);
  if(i%2==0&&i/2>d)u[i]=add(u[i],mul(u[i/2]/2,add(u[i/2]/2,u[i/2]%2)));
 }
 for(int j=d+1;2*j<=N;j++)for(int k=j;j+k<=N;k++){
  V p=j==k?mul(u[j]/2,add(u[j]/2,u[j]%2)):mul(u[j],u[k]);
  mac(ans,p,j+k==N?1:g[j+k]);
 }
 return ans;
}

// Last unresolved split can be optimized without enumerating its values.
std::vector<std::pair<V,V>> midpoint() {
 constexpr int odd=N%2;
 constexpr int d=MID-1;
 Row g{};
 g[N]=1;
 auto coeff = [&](int i, const Row& side) {
  V out=0;
  for(int j=1;j<=d&&i+j<=N;++j)mac(out,side[j],g[i+j]);
  return out;
 };
 V constant=b[N];
 for(int i=N-1;i>MID+odd;--i){g[i]=std::max(coeff(i,l),coeff(i,r));mac(constant,b[i],g[i]);}
 V avail=b[MID];
 Signed slope=Signed(avail)+coeff(MID,r)-coeff(MID,l);
 Signed base=Signed(constant)+Signed(coeff(MID,l))*avail;
 std::vector<std::pair<V,V>> best;
 auto add_quadratic = [&](Signed p,Signed q) {
  Signed x=std::max(Signed(0),std::min(Signed(avail),q/2));
  for(Signed i=x;i<=std::min(Signed(avail),x+1);++i){
   Signed f=p+i*(q-i);
   if(f<0||f>Signed(UINT64_MAX))throw std::overflow_error("parabola");
   V value=V(f), at=V(i);
   if(best.empty()||value>best.back().first){
    best.clear();
    best.emplace_back(value,at);
   }else if(value==best.back().first&&std::find(best.begin(),best.end(),std::pair{value,at})==best.end()){
    best.emplace_back(value,at);
   }
  }
 };
 if(!odd) add_quadratic(base,slope);
 else {
  // Binary alphabet: S_(m+1) is independent of l_m, and g_(2m)=1.
  V following=add(b[MID+1],avail);
  add_quadratic(base+Signed(following)*(coeff(MID+1,r)+avail),slope-following);
  add_quadratic(base+Signed(following)*coeff(MID+1,l),slope+following);
 }
 return best;
}

Row visited{},cuts{};
V total_steps=0, limit=100000000;
int seconds=60;
const auto started=std::chrono::steady_clock::now();
bool dfs(int d,bool still_symmetric){
 if(total_steps==limit||((total_steps&65535)==0&&std::chrono::steady_clock::now()-started>std::chrono::seconds(seconds)))return false;
 ++total_steps;
 ++visited[d];
 V ub=cap(d);
 if(ub<incumbent){++cuts[d];return true;}
 if(d==MID-1){
  auto opt=midpoint();
  if(opt[0].first>ub)throw std::logic_error("quadratic outgrew upper bound");
  if(opt[0].first<incumbent){++cuts[d];return true;}
  for(auto [value,x]:opt){
   if(still_symmetric&&x<b[MID]-x)continue;
   push(MID,x,b[MID]-x);
   if(cap(MID)!=value)throw std::logic_error("midpoint disagrees with exact continuation");
   pop(MID);
   incumbent=value;
   std::cout<<"AT LEAST "<<value<<" midpoint left";
   for(int j=1;j<=d;++j)std::cout<<' '<<l[j];
   std::cout<<' '<<x<<std::endl;
  }
  return true;
 }
 V s=b[d+1], sz=still_symmetric ? s/2 : s;
 for(V j=0;j<=sz;++j){
  V x=still_symmetric ? s-j : (j%2 ? s-j/2 : j/2);
  push(d+1,x,s-x);
  bool done=dfs(d+1,still_symmetric&&x==s-x);
  pop(d+1);
  if(!done)return false;
 }
 return true;
}
int main(int argc,char **argv){
 if(argc>3)throw std::invalid_argument("expected optional node limit and seconds");
 if(argc>=2)limit=std::stoull(argv[1]);
 if(argc>=3)seconds=std::stoi(argv[2]);
 std::cout<<"Length "<<N<<", marker lower bound "<<incumbent<<std::endl;
 push(1,1,1);
 bool covered=dfs(1,true);
 std::cout<<"depth visited cut\n";
 for(int i=1;i<MID;++i)std::cout<<i<<' '<<visited[i]<<' '<<cuts[i]<<'\n';
 std::cout<<(covered?"EXHAUSTED ":"INCOMPLETE ")<<"visited "<<total_steps<<", incumbent "<<incumbent<<'\n';
 return covered?0:2;
}
