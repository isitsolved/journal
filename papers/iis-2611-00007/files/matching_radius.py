from collections import Counter,defaultdict
from hashlib import sha256
from itertools import combinations
from pathlib import Path
from sys import argv
d,k=map(int,argv[1:]); raw=Path('cap236.txt').read_bytes()
assert sha256(raw).hexdigest()=='1d6a5c73bd44d4cd99e40cf97644dd4a0c37f1bd39e3f6edfc47fd9756240efe'
C=raw.decode().splitlines(); E=defaultdict(list)
for i,j in combinations(range(len(C)),2):
 z=''.join(str((-int(x)-int(y))%3) for x,y in zip(C[i],C[j])); E[z].append((1<<i)|(1<<j))
O=sorted(z for z in E if len(E[z])<=d); edges=[E[z] for z in O]; n=len(O)
def extend(used,es):
 for e in es:
  if not used&e: used|=e
 return used
M=[sum(es) for es in edges]; N=[0]*n
for i,j in combinations(range(n),2):
 if max(extend(M[i],edges[j]).bit_count(),extend(M[j],edges[i]).bit_count())<=2*d:
  N[i]|=1<<j; N[j]|=1<<i
visits=Counter()
def search(P,T,U):
 visits[len(T)]+=1
 if len(T)==k: return T
 while P.bit_count()+len(T)>=k:
  b=P&-P; P-=b; v=b.bit_length()-1; u=extend(U,edges[v])
  if u.bit_count()>2*d: continue
  result=search(P&N[v],T+(v,),u)
  if result is not None: return result
 return None
print(d,k,n,sum(p.bit_count() for p in N)//2,search((1<<n)-1,(),0),sorted(visits.items()))
