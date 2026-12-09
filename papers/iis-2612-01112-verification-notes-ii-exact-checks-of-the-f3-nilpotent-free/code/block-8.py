import networkx as nx, numpy as np, random
from networkx.generators.atlas import graph_atlas_g
worst=(1e9,None); cnt=0
def test(G):
    global worst,cnt
    if G.number_of_nodes()<2 or not nx.is_connected(G): return
    A=nx.to_numpy_array(G); L=np.diag(A.sum(1))-A
    la=np.sort(np.linalg.eigvalsh(A))[::-1]; mu=np.sort(np.linalg.eigvalsh(L))[::-1]
    s=mu[1]**2-4*la[1]-1; cnt+=1
    if s<worst[0]: worst=(s,nx.to_graph6_bytes(G,header=False).strip(),G.number_of_nodes())
for G in graph_atlas_g(): test(G)
print('atlas (<=7 vertices) connected graphs:',cnt,'min slack',worst)
import subprocess
rng=random.Random(1)
for n in range(8,40):
    for _ in range(400):
        p=rng.uniform(0.05,0.9); test(nx.gnp_random_graph(n,p,seed=rng.randrange(10**9)))
    for _ in range(50): test(nx.random_tree(n,seed=rng.randrange(10**9)) if hasattr(nx,'random_tree') else nx.random_labeled_tree(n,seed=rng.randrange(10**9)))
print('total',cnt,'min slack',worst)
