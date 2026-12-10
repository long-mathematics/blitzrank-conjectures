"""Independent exact SCC/bitset simulator of the Conjecture 63 scheduler. Used by verify_depth_bound.py; standard-library Python only."""
import math,random,json,time

def run(oracle,k,m,trace=False,maxq=None):
    n=len(oracle); allmask=(1<<n)-1
    reach=[1<<i for i in range(n)]
    records=[]; q=0
    while True:
        incoming=[1<<i for i in range(n)]
        for i,r in enumerate(reach):
            b=r
            while b:
                t=b&-b; j=t.bit_length()-1
                incoming[j]|=1<<i;b-=t
        kappas=[(reach[i]|incoming[i]).bit_count()-1 for i in range(n)]
        ins=[incoming[i].bit_count()-1 for i in range(n)]
        top=sorted(range(n),key=lambda i:(ins[i],i))[:m]
        if all(kappas[i]==n-1 for i in top):
            return (q,records) if trace else q
        comps={}
        for i,r in enumerate(reach):comps.setdefault(r,[]).append(i)
        groups=list(comps.values())
        owner={v:i for i,C in enumerate(groups) for v in C}
        active=[]
        for C in groups:
            rep=C[0]
            if kappas[rep]==n-1:continue
            creach={owner[v] for v in range(n) if reach[rep]>>v&1}
            cin={owner[v] for v in range(n) if incoming[rep]>>v&1}
            active.append((len(cin)-1,len(creach)-1,rep))
        active.sort(); chosen=[a[2] for a in active[:k]]
        if len(chosen)<2:raise RuntimeError((q,chosen,top))
        mask=sum(1<<i for i in chosen)
        old=reach[:]
        for i in chosen:reach[i]|=oracle[i]&mask
        for j in range(n):
            b=1<<j;r=reach[j]
            for i in range(n):
                if reach[i]&b:reach[i]|=r
        q+=1
        if reach==old:raise RuntimeError(("no progress",q,chosen))
        if trace:records.append({'q':q,'chosen':chosen,'scc_sizes':sorted(map(len,groups),reverse=True),'active':active,'in':ins,'kappa':kappas,'reach_before':old})
        if maxq and q>=maxq:return q

def from_perm(p):
    o=[0]*len(p); mask=0
    for v in reversed(p):o[v]=mask;mask|=1<<v
    return o

def random_tournament(n,rng,p=.5):
    o=[0]*n
    for i in range(n):
        for j in range(i+1,n):
            if rng.random()<p:o[i]|=1<<j
            else:o[j]|=1<<i
    return o

def denominator(n,k,m):return (n-1)/(k-1)+(m-1)/(k-1)*math.log(max(m,1),k)

