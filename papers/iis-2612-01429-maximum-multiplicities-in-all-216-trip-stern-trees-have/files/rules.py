"""Permutation conventions and labels from iis:2612.01422."""
from itertools import product
perms={'e':(0,1,2),'12':(1,0,2),'13':(2,1,0),'23':(0,2,1),'123':(2,0,1),'132':(1,2,0)}
def perm(p,v): return tuple(v[i] for i in perms[p])
def compose(a,b): return next(p for p,r in perms.items() if r==perm(b,perms[a]))
def step(t,v,b,mask=False):
    s,a,c=t
    x,y,z=perm(s,v)
    return perm(c if b else a,(x if b else y,y if b else z,0 if mask else x+z))
pairs=list(product(perms,repeat=2))
def maximum(a,b):
    if a=='12' or b=='13' or (a,b)==('123','e'):return 'Fibonacci'
    if a=='e' or b=='123' or (a,b)==('13','12'):return 'Narayana'
    if a in ('23','132') and b in ('23','132'):return 'Padovan'
    for i,rs in enumerate([(('13','e'),('123','12')),(('13','23'),('23','12')),
            (('13','132'),('132','12')),(('23','e'),('123','23')),(('123','132'),('132','e'))]):
        if (a,b) in rs:return 'A27148'+str(i+5)
    raise ValueError((a,b))
