"""Targeted SCC checks of the epoch bound.

The checked M is the total number of prefinal contractions, a safe
overestimate of the prefix-specific M in the theorem.
"""
from pathlib import Path
import sys,itertools,math,json,time
from general_scc_verifier import run

c=1+1/math.log2(1.5)
start=time.time();instances=0;local_checks=0;worst_ratio=0.0
n=5;edges=list(itertools.combinations(range(n),2))
for mask in range(1<<len(edges)):
    oracle=[0]*n
    for i,(u,v) in enumerate(edges):
        if mask>>i&1: oracle[u]|=1<<v
        else: oracle[v]|=1<<u
    for k in (2,3,4):
        for m in (1,3,5):
            q,tr=run(oracle,k,m,True)
            last=tr[-1]
            s=sum(x==n-1 for x in last['kappa'])
            M=n-len(set(last['reach_before']))
            q0=math.ceil((n-1)/(k-1))
            bound=q0+s*(2+(c*math.log2(n)-2)/(k-1))+M*(1+math.log(min(k,s+1))/math.log(1.5))/(k-1)
            assert q<=bound+1e-10,(mask,k,m,q,bound,s,M)
            if k==2:
                sharper=n-1+s*(c*math.log2(n)-1)
                assert q<=sharper+1e-10
                assert M==0
            if m==1:assert q==q0,(mask,k,m,q,q0)
            for before,after in zip(tr,tr[1:]):
                base=min(a for a,b,v in before['active'])
                rho=sum(a==base for a,b,v in before['active'])
                newbase=min(a for a,b,v in after['active'])
                newrho=sum(a==newbase for a,b,v in after['active'])
                outputs=sum(x==n-1 for x in after['kappa'])-sum(x==n-1 for x in before['kappa'])
                if rho>k:
                    assert newrho==rho-(k-1),(mask,k,m,before['q'],rho,newrho)
                    assert outputs==0
                else:
                    assert outputs>0,(mask,k,m,before['q'],rho,outputs)
                local_checks+=1
            instances+=1
            worst_ratio=max(worst_ratio,q/bound)
result={'passed':True,'instances':instances,'local_epoch_checks':local_checks,'grid':'all 1024 tournaments on n=5; k=2,3,4; m=1,3,5','bound':'q0+s[2+(c log2 n-2)/(k-1)]+M[1+ln min(k,s+1)/ln(3/2)]/(k-1)','M_checked':'Total prefinal contractions; safe overestimate of the theorem prefix count','c':c,'max_q_div_bound':worst_ratio,'seconds':time.time()-start}
(Path(__file__).resolve().parents[1]/'results/epoch_bound.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
