# Independent check: Cay(Z_12; 2,3,8) is a 3-diregular oriented graph on 12 vertices with no Hamilton cycle
S=[2,3,8]; n=12
adj={i:[(i+s)%n for s in S] for i in range(n)}
oriented=all(((-s)%n) not in S for s in S)
indeg=[sum(i in adj[j] for j in adj) for i in range(n)]; outdeg=[len(set(adj[i])) for i in range(n)]
found=False
def dfs(v,seen,path):
    global found
    if found: return
    if len(path)==n:
        found = 0 in adj[v]; return
    for w in adj[v]:
        if w not in seen:
            seen.add(w); path.append(w); dfs(w,seen,path); path.pop(); seen.discard(w)
dfs(0,{0},[0])
print('oriented:',oriented,'| in-degrees:',set(indeg),'| out-degrees:',set(outdeg),'| n <= 4*3+1:',n<=13,'| Hamilton cycle exists:',found)
