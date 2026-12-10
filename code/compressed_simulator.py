"""Exact compressed-forest BlitzRank simulator for the heavy-first adversary.

After the first n/k disjoint sorts, there are n/k leaves forever. Suppressing
unary paths leaves O(n/k) segment nodes. Segment ID deques retain the fixed-ID
tie break exactly. All queries and answers are consistent with a total order.
"""
from collections import deque
from heapq import heappush,heappop
from math import log
from time import monotonic


class Segment:
    __slots__=('ids','children','size','depth','taken','it','last')
    def __init__(self,ids,children=()):
        self.ids=deque(ids);self.children=list(children)
        self.size=0;self.depth=0;self.taken=0;self.it=None;self.last=None


def run(n,k,m=None,rule='outdesc',ranks=None,trace=False,certificate=False):
    assert n%k==0
    m=n if m is None else m
    roots=[]
    history=[]
    for a in range(0,n,k):
        seq=list(range(a,a+k))
        if ranks is not None:seq.sort(key=ranks.__getitem__)
        roots.append(Segment(seq))
        if trace:history.append(seq)
    count=n//k;finished=0;tailmetrics=[];final_order=[]
    # The first disjoint races are forced by ascending inreach/outreach.
    while roots:
        while len(roots)==1:
            s=roots[0];finished+=len(s.ids);roots=s.children
            if certificate:final_order.extend(s.ids)
            if finished>=m:return dict(count=count,history=history,metrics=tailmetrics,order=final_order)
        order=roots[:]
        for s in roots:s.depth=0
        for s in order:
            s.taken=0;s.it=iter(s.ids);s.last=None
            for c in s.children:c.depth=s.depth+len(s.ids);order.append(c)
        for s in reversed(order):s.size=len(s.ids)+sum(c.size for c in s.children)
        heap=[]
        for s in roots:heappush(heap,(s.depth,s.size,next(s.it),s))
        selected=[];oldsize={};selected_segments=[]
        for _ in range(min(k,n-finished)):
            if not heap:break
            d,size,u,s=heappop(heap)
            if s.taken==0:selected_segments.append(s)
            s.taken+=1;s.last=u;selected.append(u);oldsize[u]=size
            if s.taken<len(s.ids):heappush(heap,(d+1,size-1,next(s.it),s))
            else:
                for c in s.children:heappush(heap,(c.depth,c.size,next(c.it),c))
        hanging={u:[] for u in selected}
        remaining_roots=[s for s in roots if s.taken==0]
        for s in selected_segments:
            taken=s.taken
            if taken<len(s.ids):
                for _ in range(taken):s.ids.popleft()
                hanging[s.last].append(s)
            else:
                hanging[s.last].extend(c for c in s.children if c.taken==0)
        if ranks is not None:seq=sorted(selected,key=ranks.__getitem__)
        elif rule=='outdesc':seq=sorted(selected,key=lambda u:(-oldsize[u],u))
        else:raise ValueError(rule)
        suffix=None
        for u in reversed(seq):
            children=hanging[u]+([] if suffix is None else [suffix])
            if len(children)==1:
                suffix=children[0];suffix.ids.appendleft(u)
            else:suffix=Segment([u],children)
        roots=remaining_roots+[suffix]
        count+=1
        if trace:history.append(seq)
        tailmetrics.append((count,finished,len(order),len(selected_segments)))
    return dict(count=count,history=history,metrics=tailmetrics,order=final_order)


if __name__=='__main__':
    import argparse
    ap=argparse.ArgumentParser();ap.add_argument('sizes',nargs='*',type=int,default=[64,128,256,512,1024,2048]);a=ap.parse_args()
    for k in a.sizes:
        t=monotonic();r=run(k*k,k)
        print(dict(n=k*k,k=k,queries=r['count'],q_over_k=r['count']/k,
                   conjecture_ratio=r['count']/(3*(k+1)),seconds=monotonic()-t,
                   max_segments=max(x[2] for x in r['metrics'])),flush=True)
