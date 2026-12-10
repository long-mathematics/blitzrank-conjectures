"""Exact fast transitive simulator via the ancestor-closed forest invariant."""
from collections import deque
from heapq import nsmallest
from random import Random
from simulator import transitive, conjecture_scale


def run(n,k,m=None,ranks=None,rule='fixed',trace=False):
    m=n if m is None else m
    if ranks is None:
        ranks=list(range(n));Random(1).shuffle(ranks)
    order=sorted(range(n),key=lambda u:ranks[u])
    parent=[-1]*n;count=0;history=[]
    while True:
        if rule!='fixed':
            children=[[] for _ in range(n)];roots=[]
            for u,p in enumerate(parent):
                if p>=0:children[p].append(u)
                else:roots.append(u)
            order=roots[:]
            for u in order:order.extend(children[u])
        size=[1]*n;depth=[0]*n
        for u in reversed(order):
            p=parent[u]
            if p>=0:size[p]+=size[u]
        for u in order:
            p=parent[u]
            if p>=0:depth[u]=depth[p]+1
        resolved=[depth[u]+size[u]==n for u in range(n)]
        if sum(resolved)>=m:break
        query=nsmallest(k,(u for u in range(n) if not resolved[u]),
                        key=lambda u:(depth[u],size[u],u))
        if rule=='fixed':seq=sorted(query,key=lambda u:ranks[u])
        else:
            qset=set(query);seq=[]
            while qset:
                src=[u for u in qset if parent[u] not in qset]
                if rule=='outdesc': v=min(src,key=lambda u:(-size[u],u))
                elif rule=='outasc':v=min(src,key=lambda u:(size[u],u))
                elif rule=='id':v=min(src)
                else:raise ValueError(rule)
                seq.append(v);qset.remove(v)
        assert all(parent[u] in query or parent[u]==-1 or resolved[parent[u]] for u in query)
        if trace:history.append(dict(query=query,result=seq,size=[size[u] for u in seq],
                                    depth=[depth[u] for u in seq],resolved=sum(resolved)))
        for u,v in zip(seq,seq[1:]):parent[v]=u
        count+=1
    if rule!='fixed':
        children=[[] for _ in range(n)];roots=[]
        for u,p in enumerate(parent):
            if p>=0:children[p].append(u)
            else:roots.append(u)
        order=roots[:]
        for u in order:order.extend(children[u])
        ranks=[0]*n
        for r,u in enumerate(order):ranks[u]=r
    return dict(count=count,parent=parent,ranks=ranks,history=history)


if __name__=='__main__':
    from time import monotonic
    for n in range(2,80):
        p=list(range(n));Random(n).shuffle(p)
        for k in [2,3,5,10]:
            if k>n:continue
            for m in {1,min(3,n),n}:
                a=transitive(p,k,m)['count'];b=run(n,k,m,ranks=p)['count']
                assert a==b,(n,k,m,a,b)
    print('Forest/bitset count agreement n2..79, k2/3/5/10, m1/3/n.',flush=True)
    for k in [16,32,64,128,256]:
        n=k*k
        for rule in ['fixed','outdesc']:
            t=monotonic();r=run(n,k,rule=rule)
            print(n,k,rule,r['count'],round(r['count']/conjecture_scale(n,k,n),3),
                  round(monotonic()-t,2),flush=True)
