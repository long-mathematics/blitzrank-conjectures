"""Verify fixed transitive input certificates using two independent engines.

Default: modest certificates n<=1024. Pass --large for n=4096 as well.
The bitset engine compares every response with the independent forest engine,
not merely the final query count. Python 3 standard library only.
"""
import argparse
import json
from pathlib import Path
from simulator import transitive, conjecture_scale
from forest_verifier import run as forest_run


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--large',action='store_true')
    parser.add_argument('--output',type=Path,default=Path(__file__).resolve().parents[1]/'results/certificates.json')
    args=parser.parse_args()
    results=[]
    for path in sorted((Path(__file__).resolve().parents[1]/'data'/'certificates').glob('*.json')):
        cert=json.loads(path.read_text())
        n,k,m=cert['n'],cert['k'],cert['m']
        if n>1024 and not args.large:continue
        ranks=cert['ranks']
        assert sorted(ranks)==list(range(n)),path.name
        bitset=transitive(ranks,k,m,trace=True)
        forest=forest_run(n,k,m,ranks=ranks,trace=True)
        assert bitset['count']==forest['count']==cert['queries'],path.name
        assert [x['query'] for x in bitset['trace']]==[x['query'] for x in forest['history']],path.name
        assert [x['result'] for x in bitset['trace']]==[x['result'] for x in forest['history']],path.name
        scale=conjecture_scale(n,k,m)
        results.append(dict(file=path.name,n=n,k=k,m=m,queries=bitset['count'],
                            conjecture_scale=scale,ratio=bitset['count']/scale,
                            full_query_and_response_trace_agreement=True))
    report=dict(status='passed',results=results)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':main()
