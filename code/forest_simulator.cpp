#include <algorithm>
#include <chrono>
#include <cmath>
#include <iostream>
#include <fstream>
#include <numeric>
#include <queue>
#include <random>
#include <string>
#include <tuple>
#include <vector>
using namespace std;

int run(int n,int k,string rule,int m=0,bool verbose=false){
 if(!m)m=n;
 vector<int> parent(n,-1), first(n,-1), sib(n,-1), dep(n), sz(n), active(n);
 vector<int> qfirst(n,-1),qnext(n,-1), ranks(n), finished;
 vector<int> degree(n,0);
 vector<unsigned char> alive(n,1), selected(n,0);
 iota(active.begin(),active.end(),0);iota(ranks.begin(),ranks.end(),0);
 mt19937 gen(1);shuffle(ranks.begin(),ranks.end(),gen);
 if(rule=="transpose"||rule=="snake"||rule=="rotate"||rule=="xor"){
  for(int u=0;u<n;++u){int r=u/k,c=u%k;
   int rr=rule=="snake"?(c%2?k-1-r:r):rule=="rotate"?(r+c)%k:rule=="xor"?(r^c):r;
   ranks[u]=c*k+rr;
  }
 }
 if(rule=="rowmajor")iota(ranks.begin(),ranks.end(),0);
 if(rule=="bitrev"){
  int lg=0;while((1<<lg)<n)++lg;
  for(int u=0;u<n;++u){int x=u,y=0;for(int j=0;j<lg;++j){y=(y<<1)|(x&1);x>>=1;}ranks[u]=y;}
 }
 if(rule=="gray")for(int u=0;u<n;++u)ranks[u]=u^(u>>1);
 if(rule=="blocks"){
  int c=n/k,L=k/c;
  for(int u=0;u<n;++u){int r=u/k,j=u%k;ranks[u]=(j/L)*(c*L)+r*L+(j%L);}
 }
 ofstream trace;
 if(verbose){trace.open("computation_trace_"+rule+"_n"+to_string(n)+"_k"+to_string(k)+".csv");
 trace<<"query,active,roots,selected_roots,selected,depth_min,depth_max,selected_leaves,log_gain,resolved_previous,first_boundary_position,weight_first_boundary,weight_max,psi_drop,degree_entropy_growth,leaf_drop\n";}
 int count=0, final_resolved=0;
 while(true){
  int N=active.size();vector<int> order;order.reserve(N);
  for(int u:active){first[u]=-1;sz[u]=1;}
  for(int u:active){int p=parent[u];if(p>=0&&alive[p]){sib[u]=first[p];first[p]=u;}else order.push_back(u);}
  for(size_t i=0;i<order.size();++i){int u=order[i];int p=parent[u];dep[u]=(p>=0&&alive[p])?dep[p]+1:0;
    for(int v=first[u];v>=0;v=sib[v])order.push_back(v);}
  for(auto it=order.rbegin();it!=order.rend();++it){int u=*it,p=parent[u];if(p>=0&&alive[p])sz[p]+=sz[u];}
  vector<int> resolved;
  for(int u:active)if(dep[u]+sz[u]==N)resolved.push_back(u);
  sort(resolved.begin(),resolved.end(),[&](int a,int b){return dep[a]<dep[b];});
  for(int u:resolved){alive[u]=0;finished.push_back(u);}
  if((int)finished.size()>=m){final_resolved=resolved.size();break;}
  active.erase(remove_if(active.begin(),active.end(),[&](int u){return !alive[u];}),active.end());
  vector<int> query=active;
  auto less=[&](int a,int b){return tie(dep[a],sz[a],a)<tie(dep[b],sz[b],b);};
  if((int)query.size()>k){nth_element(query.begin(),query.begin()+k,query.end(),less);query.resize(k);}
  sort(query.begin(),query.end(),less);
  for(int u:query){selected[u]=1;qfirst[u]=-1;}
  vector<int> weight(n,0);
  for(int u:query)weight[u]=sz[u];
  int selectedroots=0,rootcount=0;
  for(int u:active){int p=parent[u];if(p<0||!alive[p])++rootcount;}
  for(int u:query){int p=parent[u];if(p>=0&&selected[p])weight[p]-=sz[u];else ++selectedroots;}
  vector<int> seq;
  if(rule!="outdesc"&&rule!="outasc"&&rule!="deep"&&rule!="shallow") {seq=query;sort(seq.begin(),seq.end(),[&](int a,int b){return ranks[a]<ranks[b];});}
  else {
   for(int u:query){int p=parent[u];if(p>=0&&selected[p]){qnext[u]=qfirst[p];qfirst[p]=u;}}
   auto cmp=[&](int a,int b){
    if((rule=="deep"||rule=="shallow")&&dep[a]!=dep[b])return rule=="deep"?dep[a]<dep[b]:dep[a]>dep[b];
    if(sz[a]!=sz[b])return rule!="outasc"?sz[a]<sz[b]:sz[a]>sz[b];return a>b;};
   priority_queue<int,vector<int>,decltype(cmp)> ready(cmp);
   for(int u:query){int p=parent[u];if(p<0||!selected[p])ready.push(u);}
   while(!ready.empty()){int u=ready.top();ready.pop();seq.push_back(u);for(int v=qfirst[u];v>=0;v=qnext[v])ready.push(v);}
  }
  for(int u:query)selected[u]=0;
  if(seq.size()!=query.size()){cerr<<"bad query\n";exit(2);}
  long long suffix=0;double gain=0,psidrop=0;int leaves=0,maxw=0,firstboundary=seq.size(),firstw=0;
   for(int i=(int)seq.size()-1;i>=0;--i){int u=seq[i];suffix+=weight[u];gain+=log((double)suffix/sz[u]);psidrop+=1.0/sz[u]-1.0/suffix;maxw=max(maxw,weight[u]);
    if(weight[u]==sz[u])++leaves;if(weight[u]>1){firstboundary=i;firstw=weight[u];}}
  double degrowth=0;int leafdrop=0;
  for(size_t i=1;i<seq.size();++i){int v=seq[i],u=seq[i-1],p=parent[v];
   if(p==u)continue;
   if(p>=0){degrowth-=log((double)degree[p]);--degree[p];if(degree[p]==0)--leafdrop;}
   if(degree[u]==0)++leafdrop;
   ++degree[u];degrowth+=log((double)degree[u]);parent[v]=u;
  }
  if(verbose)trace<<count+1<<","<<active.size()<<","<<rootcount<<","<<selectedroots<<","<<seq.size()<<","<<dep[query.front()]<<","<<dep[query.back()]<<","<<leaves<<","<<gain<<","<<resolved.size()<<","<<firstboundary<<","<<firstw<<","<<maxw<<","<<psidrop<<","<<degrowth<<","<<leafdrop<<"\n";
  ++count;
 }
 if(verbose)trace<<count+1<<",0,0,0,0,0,0,0,0,"<<final_resolved<<",0,0,0,0,0,0\n";
 return count;
}

int main(int argc,char**argv){
 string rule=argc>1?argv[1]:"outdesc";
 for(int ai=2;ai<argc;++ai){string spec=argv[ai];auto sep=spec.find(':');int k=sep==string::npos?stoi(spec):stoi(spec.substr(sep+1));int n=sep==string::npos?k*k:stoi(spec.substr(0,sep));auto t=chrono::steady_clock::now();int q=run(n,k,rule,0,true);
 double seconds=chrono::duration<double>(chrono::steady_clock::now()-t).count();
 double scale=(double)(n-1)/(k-1)*(1+log((double)n)/log((double)k));
 cout<<"n="<<n<<" k="<<k<<" rule="<<rule<<" queries="<<q<<" q/k="<<(double)q/k<<" ratio="<<(double)q/scale<<" seconds="<<seconds<<endl;}
}
