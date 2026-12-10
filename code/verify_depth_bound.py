"""Verify the depth/comparability amortization for the exact SCC scheduler.

Run from repository root: python3 code/verify_depth_bound.py
Exhaustively checks all 32,768 tournaments at n=6,k=3,m=6, then a seeded
random grid. The saved run checked 33,416 inputs and 96,633 nonfinal queries.
This is a falsification check of local inequalities, not an asymptotic proof.
"""
from general_scc_verifier import run,random_tournament
from pathlib import Path
import itertools,random,json,time,math

def check(o,k):
 n=len(o);q,tr=run(o,k,n,True);count=0
 for before,after in zip(tr,tr[1:]):
  Q=before['chosen'];assert len(Q)==k
  lev={v:a for a,b,v in before['active']}
  D=max(lev[v] for v in Q)-min(lev.values())
  r=sum(x==n-1 for x in after['kappa'])-sum(x==n-1 for x in before['kappa'])
  reach=before['reach_before']
  a=sum(not((reach[u]>>v&1) or (reach[v]>>u&1)) for u,v in itertools.combinations(Q,2))
  assert r>=D,(n,k,q,before['q'],'r,D',r,D)
  assert a+k*r>=k*(k-1)//2,(n,k,q,before['q'],'a,r,D',a,r,D)
  count+=1
 return count

start=time.time();checks=0;instances=0
n=6;k=3;edges=list(itertools.combinations(range(n),2))
for mask in range(1<<len(edges)):
 o=[0]*n
 for i,(u,v) in enumerate(edges):
  if mask>>i&1:o[u]|=1<<v
  else:o[v]|=1<<u
 checks+=check(o,k);instances+=1
rng=random.Random(618)
for n in [3,4,5,7,8,12,20,30]:
 for k in range(2,n+1):
  for _ in range(8):
   checks+=check(random_tournament(n,rng),k);instances+=1
result={'instances':instances,'nonfinal_queries_checked':checks,'exhaustive':'all 32768 tournaments on n=6,k=3,m=6','random':'8 random tournaments for each n in [3,4,5,7,8,12,20,30], k=2..n','checks':['r>=D','a+k*r>=binomial(k,2)'],'passed':True,'seconds':time.time()-start}
print(json.dumps(result,indent=2))
with (Path(__file__).resolve().parents[1]/'results/depth_bound.json').open('w') as f:json.dump(result,f,indent=2)
