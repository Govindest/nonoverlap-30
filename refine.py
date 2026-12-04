#!/usr/bin/env python3
import argparse, subprocess, tempfile
from pathlib import Path

CPP = r'''
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <vector>
using V=uint64_t;
constexpr int N=30;
constexpr V LB=7555935;
V incumbent=LB;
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
struct Root{std::array<V,11> left,right;V ub;};
std::vector<Root> roots;
Row visited{},cut{},keep{},strictcut{},maxkeep{},maxcut{};
void seed(int d){
 const V ub=cap(d);
 if(ub<LB){++cut[d];return;}
 if(d==10){Root p{};std::copy_n(l.begin(),11,p.left.begin());std::copy_n(r.begin(),11,p.right.begin());p.ub=ub;roots.push_back(p);return;}
 const V s=b[d+1];
 for(V x=0;;x++){push(d+1,x,s-x);seed(d+1);pop(d+1);if(x==s)break;}
}
int depth;
V improve_or_tie(int d,V objective){
 if(objective<incumbent)return objective;
 if(objective>incumbent){
  Row sides{};if(cap(d,&sides)!=objective)throw std::logic_error("replay");
  for(int i=d+1;i<N;i++) {V s=b[i];if(sides[i])push(i,s,0);else push(i,0,s);}
  if(b[N]!=objective)throw std::logic_error("witness");
  incumbent=objective;
  std::cout<<"NEW "<<incumbent<<" left";for(int i=1;i<N;i++)std::cout<<' '<<l[i];std::cout<<std::endl;
  for(int i=N-1;i>d;i--)pop(i);
 }
 return objective;
}
V dfs(int d){
 ++visited[d];
 V ub=cap(d);
 if(ub<=LB){++cut[d];if(ub<LB)++strictcut[d];maxcut[d]=std::max(maxcut[d],ub);return ub;}
 if(d==15){++keep[d];maxkeep[d]=std::max(maxkeep[d],ub);return improve_or_tie(d,ub);}
 if(d==depth){++keep[d];maxkeep[d]=std::max(maxkeep[d],ub);return ub;}
 const V s=b[d+1];V result=0;
 for(V k=0;;k++){
  // Endpoints first, then the interior, alternating from both ends.
  V x=k%2?s-k/2:k/2;
  push(d+1,x,s-x);result=std::max(result,dfs(d+1));pop(d+1);if(k==s)break;
 }
 return std::min(ub,result);
}
int main(int argc,char**argv){
 if(argc!=4)return 1;
 depth=std::stoi(argv[1]);if(depth<11||depth>15)return 1;
 push(1,1,1);seed(1);
 std::stable_sort(roots.begin(),roots.end(),[](const Root&a,const Root&b){return a.ub>b.ub;});
 std::cout<<"roots "<<roots.size()<<" max "<<roots.at(0).ub<<" first_cuts";for(int i=1;i<=10;i++)std::cout<<' '<<cut[i];std::cout<<std::endl;
 cut.fill(0);
 size_t start=std::stoull(argv[2]),end=std::stoull(argv[3]);if(end==0)end=roots.size();
 if(start>=end||end>roots.size())return 1;
 V ub=0,remaining=0,eliminated=0,reduced=0;
 for(size_t t=start;t<end;t++){
  const auto& p=roots[t];for(int j=2;j<=10;j++)push(j,p.left[j],p.right[j]);
  V a=dfs(10);ub=std::max(ub,a);eliminated+=a<=LB;reduced+=a<p.ub;
  for(int j=10;j>=2;j--)pop(j);
 }
 if(start>0)remaining=roots[0].ub;
 if(end<roots.size())remaining=std::max(remaining,roots[end].ub);
 std::cout<<"ranks ["<<start<<","<<end<<") depth "<<depth<<" incumbent "<<incumbent<<" scoped_ceiling "<<ub<<" unscanned_ceiling "<<remaining<<" eliminated_roots "<<eliminated<<" reduced_roots "<<reduced<<'\n';
 std::cout<<"depth visited cut_le strict_cut max_cut kept max_kept\n";
 for(int i=10;i<=depth;i++)std::cout<<i<<' '<<visited[i]<<' '<<cut[i]<<' '<<strictcut[i]<<' '<<maxcut[i]<<' '<<keep[i]<<' '<<maxkeep[i]<<'\n';
}
'''

if __name__ == '__main__':
    p = argparse.ArgumentParser(description='Exact refinement; ranks zero-based; end=0 means all')
    p.add_argument('depth', type=int, choices=range(11,16))
    p.add_argument('start', type=int, nargs='?', default=0)
    p.add_argument('end', type=int, nargs='?', default=0)
    a = p.parse_args()
    with tempfile.TemporaryDirectory() as td:
        src = Path(td)/'refine.cpp'
        exe = Path(td)/'refine'
        src.write_text(CPP)
        subprocess.run(['g++','-O3','-std=c++17','-Wall','-Wextra',str(src),'-o',str(exe)],check=True)
        subprocess.run([str(exe),str(a.depth),str(a.start),str(a.end)],check=True)
