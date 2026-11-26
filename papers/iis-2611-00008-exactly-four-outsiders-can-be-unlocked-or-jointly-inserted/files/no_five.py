from itertools import combinations,permutations
from collections import defaultdict,Counter
from pathlib import Path
from hashlib import sha256
raw=Path('cap236.txt').read_bytes(); assert sha256(raw).hexdigest()=='1d6a5c73bd44d4cd99e40cf97644dd4a0c37f1bd39e3f6edfc47fd9756240efe'
C=raw.decode().splitlines(); E=defaultdict(list); S=set(C)
for i,j in combinations(range(len(C)),2):
 z=''.join(str((-int(a)-int(b))%3) for a,b in zip(C[i],C[j])); E[z].append((1<<i)|(1<<j))
O={z for z in E if len(E[z])<=21}; root={z:z for z in O}
def rep(z):
 while z!=root[z]: z=root[z]
 return z
def merge(f):
 assert {f(x) for x in C}==S
 for z in O:
  a,b=sorted((rep(z),rep(f(z))));root[b]=a
for p in permutations(range(6)):
 for swap in (False,True):
  def f(z):return (str((1-int(z[0]))%3) if swap else z[0])+''.join(z[i+1] for i in p)
  if all(f(z) in S for z in C):merge(f)
for i in range(1,6): merge(lambda z:z[0]+''.join(str(-int(a)%3) if j in (0,i) else a for j,a in enumerate(z[1:])))
classes=sorted(set(map(rep,O)),key=lambda z:(len(E[z]),z)); order=sorted(O,key=lambda z:(classes.index(rep(z)),z)); edges=[E[z] for z in order]; masks=[sum(es) for es in edges]; N=[0]*len(order)
def extend(u,es):
 for e in es:
  if not e&u:u|=e
 return u
for i,j in combinations(range(len(order)),2):
 if max(extend(masks[i],edges[j]).bit_count(),extend(masks[j],edges[i]).bit_count())<=42:N[i]|=1<<j;N[j]|=1<<i
def vc(es,k):
 if not es:return True
 if k<=0 or extend(0,es).bit_count()>2*k:return False
 deg=Counter(v for e in es for v in (e&-e,e^(e&-e))); a=max(deg,key=deg.get); ns=sum(e^a for e in es if e&a)
 return any(D.bit_count()<=k and vc([e for e in es if not e&D],k-D.bit_count()) for D in (a,ns))
hits=Counter()
def scan(t,P,es,u):
 while P.bit_count()+t>=5:
  b=P&-P;P-=b;v=b.bit_length()-1;uu=extend(u,edges[v]);ee=es+edges[v]
  if uu.bit_count()>42 or not vc(ee,21):continue
  hits[t+1]+=1
  if t+1==5 or scan(t+1,P&N[v],ee,uu):return True
 return False
for z in classes:
 i=order.index(z);assert all(rep(y)!=z for y in order[:i]);assert not scan(1,N[i]&(-2<<i),edges[i],masks[i])
print(len(O),len(classes),sorted(hits.items()));assert hits=={2:2136,3:3909,4:155}
