# Independent check of Yang-Zeng's 37-vertex graph G* (arXiv:2610.09649, Sec. 4.1)
import itertools, math
A=[-9,-8,2,4,5,6,7,9]; B=[-6,-5,-2,-1,0,1,2,3,6,8]; C=[-8,-7,-6,-4,-3,-2,-1,0]+[1]*8+[4,5,7]
V=[('A',w) for w in A]+[('B',w) for w in B]+[('C',w) for w in C]
n=len(V)
adj=[[False]*n for _ in range(n)]
for i,j in itertools.combinations(range(n),2):
    if V[i][0]!=V[j][0] and V[i][1]+V[j][1]>=0: adj[i][j]=adj[j][i]=True
deg=[sum(r) for r in adj]
w=len(set(deg))
print('n =',n,'| degree set == {0..29}:',sorted(set(deg))==list(range(30)),'| w =',w)
# chromatic number: exact search for a 2-colouring (fails) and the 3-colouring by parts
def colourable(k):
    order=sorted(range(n),key=lambda v:-deg[v]); col=[-1]*n
    def go(t):
        if t==n: return True
        v=order[t]
        for c in range(k):
            if all(not(adj[v][u] and col[u]==c) for u in range(n)):
                col[v]=c
                if go(t+1): return True
        col[v]=-1
        return False
    return go(0)
print('2-colourable:',colourable(2),'| 3-colourable:',colourable(3))
chi=3 if (colourable(3) and not colourable(2)) else None
bound=math.ceil((w//2)/(n-w))
print('chi =',chi,'| ceil(floor(w/2)/(n-w)) =',bound,'| Melnikov strict inequality chi > bound holds:',chi>bound)
