#!/usr/bin/env python3
"""Independent brute-force check (mr_auditor) of remarks on Gyori & Hama Karim, arXiv:2604.25829v1 (induced planar Turan numbers).
ex_P(n, F^ind) = max edges of a planar graph on n vertices with no induced copy of F."""
import itertools
import networkx as nx
from networkx.algorithms.isomorphism import GraphMatcher

def induced(G, F):  # GraphMatcher.subgraph_is_isomorphic tests induced subgraphs
    return GraphMatcher(G, F).subgraph_is_isomorphic()

def ex_planar(n, F):
    best = -1
    E = list(itertools.combinations(range(n), 2))
    for m in range(len(E), -1, -1):
        if m <= best: break
        for es in itertools.combinations(E, m):
            G = nx.Graph(); G.add_nodes_from(range(n)); G.add_edges_from(es)
            if nx.check_planarity(G)[0] and not induced(G, F):
                return m
    return best

K4 = nx.complete_graph(4)
print('(1) Prop 1.2(i) at small n: ex_P(4,K4^ind) =', ex_planar(4, K4), '(3n-6 = 6);  ex_P(5,K4^ind) =', ex_planar(5, K4), '(3n-6 = 9)')

def K2P(n):
    G = nx.path_graph(range(2, n)); G.add_nodes_from(range(n)); G.add_edge(0, 1)
    for a in (0, 1):
        for v in range(2, n): G.add_edge(a, v)
    return G

Fs = {'Bull': [(0,1),(0,2),(1,2),(1,3),(0,4)], 'Paw+leaf': [(1,2),(2,3),(1,3),(0,1),(0,4)],
      'Diamond+leaf': [(0,1),(0,2),(1,2),(1,3),(2,3),(0,4)], 'K3+2K1': [(0,1),(1,2),(0,2)], 'Diamond+K1': [(0,1),(0,2),(1,2),(1,3),(2,3)],
      'K3+K1': [(0,1),(1,2),(0,2)]}
nverts = {'K3+2K1': 5, 'Diamond+K1': 5, 'K3+K1': 4}
claw = nx.star_graph(3); twoK3 = nx.disjoint_union(nx.complete_graph(3), nx.complete_graph(3))
print('(2) converse conjecture: F satisfies none of (i)-(iv), yet K2+P_{n-2} (3n-6 edges, planar) has no induced F')
for name, es in Fs.items():
    F = nx.Graph(); F.add_nodes_from(range(nverts.get(name, 5))); F.add_edges_from(es)
    conds = dict(K4=any(len(c) >= 4 for c in nx.find_cliques(F)), nonchordal=not nx.is_chordal(F),
                 claw=induced(F, claw) if F.number_of_nodes() >= 4 else False, twoK3=induced(F, twoK3) if F.number_of_nodes() >= 6 else False)
    ok = all(not induced(K2P(n), F) for n in range(3, 31))
    print(f'  {name:13s} connected={nx.is_connected(F)} conditions(i-iv)={conds} -> K2+P free for n=3..30: {ok}')

def c52():
    G = nx.cycle_graph(5); G.add_edges_from([(0, 2), (0, 3)]); return G
C52 = c52()
print('(3) C_{5,2} conjecture  ex <= 48/17 (n-2) for every n >= 5:')
K5e = nx.complete_graph(5); K5e.remove_edge(3, 4)
octa = nx.complete_multipartite_graph(2, 2, 2)
two = nx.complete_graph(5); two.remove_edge(3, 4)
H = nx.relabel_nodes(two.copy(), {0: 0, 1: 1, 2: 5, 3: 6, 4: 7}); two = nx.compose(two, H)
for name, G in (('K5-e', K5e), ('octahedron', octa), ('two K5-e sharing an edge', two)):
    n = G.number_of_nodes()
    print(f'  {name:26s} n={n} edges={G.number_of_edges()} planar={nx.check_planarity(G)[0]} induced C52 free={not induced(G, C52)} bound={48 / 17 * (n - 2):.3f}')
