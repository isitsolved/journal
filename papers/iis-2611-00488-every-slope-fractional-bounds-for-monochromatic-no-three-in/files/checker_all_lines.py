"""Optimize fractional no-three-in-line packings with exact separation on odd grids."""
import argparse
import json
import subprocess
from collections import Counter
from itertools import product
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

def poi(x,y):
    return tuple(sorted((abs(x),abs(y))))

def normals(a,b):
    return sorted({(u,v) for u,v in [(a,b),(b,a),(a,-b),(b,-a)] if u>0 or (u==0 and v>0)})

def run(n,color):
    radius=n//2
    assert n==2*radius+1
    sites=[(x,y) for x,y in product(range(-radius,radius+1), repeat=2) if (x+y)%2==color]
    counts=Counter(poi(*p) for p in sites)
    pts=list(counts)
    ids={p:i for i,p in enumerate(pts)}
    groups={(0,1),(1,1)}
    active={(a,b,abs(u*x+v*y)) for a,b in groups for u,v in normals(a,b) for x,y in sites}
    denom=10**8
    for iteration in range(300):
        rows,cols=[],[]
        linevars=sorted(active)
        columns={line:i for i,line in enumerate(linevars)}
        for i,(x,y) in enumerate(pts):
            for a,b in groups:
                for u,v in normals(a,b):
                    j=columns.get((a,b,abs(u*x+v*y)))
                    if j is not None:
                        rows.append(i)
                        cols.append(j)
            rows.append(i)
            cols.append(len(columns)+i)
        weights=[2*len(normals(a,b))*(1+(c!=0)) for a,b,c in linevars] + list(counts.values())
        mat=coo_matrix((np.ones(len(rows)),(rows,cols)),shape=(len(pts),len(weights))).tocsr()
        result=linprog(weights,A_ub=-mat,b_ub=-np.ones(len(pts)),bounds=(0,None),method='highs')
        assert result.success,result.message
        mass=np.maximum(0,np.floor(-result.ineqlin.marginals*denom/np.array(list(counts.values())))).astype('int64')
        assert min(mass)>=0 and max(mass)<=denom
        dual=np.maximum(0,np.ceil(result.x*denom)).astype('int64')
        assert np.min(mat @ dual)>=denom
        upper=sum(int(x)*y for x,y in zip(dual,weights))
        positive=[(x,y,int(mass[ids[poi(x,y)]])) for x,y in sites if mass[ids[poi(x,y)]]]
        inp=f'{len(positive)} {denom}\n' + ''.join(f'{x} {y} {w}\n' for x,y,w in positive)
        out=subprocess.run(['./checker_separate'],input=inp,text=True,capture_output=True,check=True).stdout.splitlines()
        highest=int(out[0])
        cuts={tuple(map(int,line.split())) for line in out[1:]}
        total=sum(p[2] for p in positive)
        print(n,color,iteration,len(cuts),f'objective={result.fun:.10f}',f'certified_lower={total/max(denom,highest/2):.9f}',flush=True)
        if iteration==0:
            four_upper=upper
            four_lines=[(a,b,c,int(dual[i])) for i,(a,b,c) in enumerate(linevars) if dual[i]]
            four_points=[(p,int(dual[len(columns)+i])) for i,p in enumerate(pts) if dual[len(columns)+i]]
        if not cuts:
            data={'n':n,'color':color,'denominator':denom,'upper_numerator':upper,'lower_numerator':total,'point_masses':positive,'line_dual':[(a,b,c,int(dual[i])) for i,(a,b,c) in enumerate(linevars) if dual[i]],'point_dual':[(p,int(dual[len(columns)+i])) for i,p in enumerate(pts) if dual[len(columns)+i]]}
            data.update(four_upper_numerator=four_upper, four_line_dual=four_lines, four_point_dual=four_points)
            Path(f'checker-full-{n}-{color}.json').write_text(json.dumps(data))
            return
        assert cuts-active
        active.update(cuts)
        groups.update((a,b) for a,b,c in cuts)
    raise RuntimeError('cutting plane iteration limit')
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('sizes',type=int,nargs='+')
    args=p.parse_args()
    for n in args.sizes:
        for color in [0,1]:
            run(n,color)
