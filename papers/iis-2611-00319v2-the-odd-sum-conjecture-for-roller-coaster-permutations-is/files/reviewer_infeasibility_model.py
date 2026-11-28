# Independent pure-boolean model. No symmetry breaking. Mode 'feas': assert t >= target; mode 'max': maximize.
import sys, time, itertools
from ortools.sat.python import cp_model
n=int(sys.argv[1]); mode=sys.argv[2]; target=int(sys.argv[3]); tl=float(sys.argv[4]); nw=int(sys.argv[5])
m=cp_model.CpModel()
# lt[a][b] true iff p[a] < p[b], for all ordered pairs; lt[b][a] = not lt[a][b]
lt={}
for a in range(n):
    for b in range(a+1,n):
        v=m.NewBoolVar(f'l{a}_{b}'); lt[a,b]=v; lt[b,a]=v.Not()
# no directed 3-cycles => tournament is transitive => a linear order
for a,b,c in itertools.combinations(range(n),3):
    m.AddBoolOr([lt[b,a],lt[c,b],lt[a,c]])   # not (a<b<c<a)
    m.AddBoolOr([lt[a,b],lt[b,c],lt[c,a]])   # not (a>b>c>a)
terms=[]
for i,j,k in itertools.combinations(range(n),3):
    # j is a turning point of triple iff (p_i<p_j and p_k<p_j) or (p_i>p_j and p_k>p_j)
    tp=m.NewBoolVar('')
    # exact equivalence: tp <=> (lt[i,j] == lt[k,j])
    m.AddBoolOr([lt[i,j],lt[k,j]]).OnlyEnforceIf(tp.Not()) if False else None
    m.Add(lt[i,j]==lt[k,j]).OnlyEnforceIf(tp)
    m.Add(lt[i,j]!=lt[k,j]).OnlyEnforceIf(tp.Not())
    terms.append((1<<(n-(k-i+1)))*tp)
const=2**n-1-n-n*(n-1)//2
if mode=='feas': m.Add(sum(terms)>=target-const)
else: m.Maximize(sum(terms))
s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=tl; s.parameters.num_workers=nw
t0=time.time(); r=s.Solve(m)
out=[n,mode,target,s.StatusName(r),'time %.0f'%(time.time()-t0)]
if r in (cp_model.OPTIMAL,cp_model.FEASIBLE):
    perm=[1+sum(s.BooleanValue(lt[b,a]) for b in range(n) if b!=a) for a in range(n)]
    out+=[perm]
    if mode=='max': out+=['obj',int(s.ObjectiveValue())+const,'bound',int(s.BestObjectiveBound())+const]
print(*out,flush=True)
