"""Reproducible numerical probe for four points in three dimensions."""
import numpy as np
from itertools import combinations
def ratios(points):
    edge = np.zeros((len(points),4,4))
    for i,j in combinations(range(4),2):
        edge[:,j,i] = edge[:,i,j] = np.linalg.norm(points[:,i]-points[:,j],axis=1)
    total=0.
    for i,j,k in combinations(range(4),3):
        a,b,c = np.sort(edge[:,[i,i,j],[j,k,k]],axis=1).T
        twice_area=np.linalg.norm(np.cross(points[:,i]-points[:,j],points[:,i]-points[:,k]),axis=1)
        total+=np.where(c*c>=a*a+b*b+a*b,a+b,
                        np.sqrt((a*a+b*b+c*c+2*np.sqrt(3)*twice_area)/2))
    width=0.
    for i,j in combinations(range(4),2):
        k,l=sorted(set(range(4))-{i,j})
        axis = points[:,j]-points[:,i]
        u=np.cross(axis,points[:,k]-points[:,i])
        v=np.cross(axis,points[:,l]-points[:,i])
        angle=np.arctan2(np.linalg.norm(np.cross(u,v),axis=1),-(u*v).sum(axis=1))
        width+=edge[:,i,j]*angle/(2*np.pi)
    return total/(4*width)
if __name__=='__main__':
    rng=np.random.default_rng(1729)
    tetra=np.array([[[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]]],dtype=float)
    assert np.isclose(ratios(tetra)[0],np.pi/(np.sqrt(3)*np.arccos(-1/3)))
    for mode in ('Gaussian','thin','two pairs'):
        best=0.
        for _ in range(10):
            p=rng.normal(size=(10000,4,3))
            if mode=='thin':
                p*=np.exp(rng.uniform(-6,0,(10000,1,3)))
            if mode=='two pairs':
                p*=np.exp(rng.uniform(-9,-1,(10000,1,1)))
                p[:,2:,0]+=1
            vals=ratios(p)
            assert np.isfinite(vals).all()
            best=max(best,vals.max())
        print(mode,100000,'max ratio',f'{best:.10f}')
