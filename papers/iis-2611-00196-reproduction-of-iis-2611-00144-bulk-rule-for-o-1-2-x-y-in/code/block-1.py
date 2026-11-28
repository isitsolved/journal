# Independent reproduction of iis:2611.00144 (misere 0.3123, slice (1,2,x,y)).
# Usage: python3 this.py   (writes P160.npy, then runs the proof check and the rule check)
# ---- solver ----
# Independent misere solver for quaternary octal game 0.3123 on positions (a,b,x,y), a<=1,b<=2.
# Code digits d1..d4 = 3,1,2,3. Digit bit1: may remove k taking whole heap; bit2: may remove k leaving nonempty heap.
import sys
D={1:3,2:1,3:2,4:3}
def opts(n):
    r=[]
    for k,d in D.items():
        if n==k and d&1: r.append(0)
        if n>k and d&2: r.append(n-k)
    return r
N=160
O=[opts(n) for n in range(N+1)]
import numpy as np
# P[a][b][x][y] True if P-position (previous player wins). Misere: terminal (all zero) is N.
P=np.zeros((2,3,N+1,N+1),dtype=bool)
for tot in range(0,3+2*N+1):
  for a in range(2):
    for b in range(3):
      for x in range(N+1):
        y=tot-a-b-x
        if y<0 or y>N: continue
        if tot==0: P[a,b,x,y]=False; continue
        win=False
        for a2 in O[a]:
            if P[a2,b,x,y]: win=True;break
        if not win:
          for b2 in O[b]:
            if P[a,b2,x,y]: win=True;break
        if not win:
          for x2 in O[x]:
            if P[a,b,x2,y]: win=True;break
        if not win:
          for y2 in O[y]:
            if P[a,b,x,y2]: win=True;break
        P[a,b,x,y]= not win
np.save('P%d.npy'%N,P)

# ---- proof check (M=30,L=17) ----
import subprocess
exec(compile("# Self-certifying periodicity proof for o^-(a,b,x,y) in 0.3123, a<=1, b<=2, all x,y>=0.\nimport numpy as np,sys\nP=np.load('P160.npy'); N=P.shape[2]-1\nM=30; L=17\nD={1:3,2:1,3:2,4:3}\ndef opts(n):\n    r=[]\n    for k,d in D.items():\n        if n==k and d&1: r.append(0)\n        if n>k and d&2: r.append(n-k)\n    return r\nfor n in range(5,40): assert opts(n+7)==[o+7 for o in opts(n)]  # move set commutes with +7 for n>=5\ndef red(x,y):\n    if x>y: x,y=y,x\n    if x>=M+7: t=(x-M)//7; x-=7*t; y-=7*t\n    if y-x>=L+7: t=(y-x-L)//7; y-=7*t\n    return x,y\nassert M+7+L+7<=N\ndef C(a,b,x,y):  # candidate: finite table T = computed P on reduced coords, periodic extension\n    x,y=red(x,y); return bool(P[a,b,x,y])\n# Check move equations C(p) == not any C(option) on the box x<=y, x<M+11, y-x<L+11 (plus terminal)\ncnt=0;bad=0\nfor a in range(2):\n  for b in range(3):\n    for x in range(M+11):\n      for y in range(x,x+L+11):\n        o=[(a2,b,x,y) for a2 in opts(a)]+[(a,b2,x,y) for b2 in opts(b)]+[(a,b,x2,y) for x2 in opts(x)]+[(a,b,x,y2) for y2 in opts(y)]\n        want = (len(o)>0) and not any(C(*q) for q in o)   # misere: no options -> N\n        cnt+=1\n        if C(a,b,x,y)!=want: bad+=1\nprint(\"M=%d L=%d equations checked=%d failures=%d\"%(M,L,cnt,bad))\n",'prove','exec'))
# ---- rule check ----
sys.argv=['x','P160.npy']
exec(compile("import numpy as np,sys\nP=np.load(sys.argv[1]); N=P.shape[2]-1\nrows={0:{1},1:{5},2:{0,1},3:{3,4},4:set(),5:{2,3,6},6:set()}\ndef claim(x,y):\n    s=min(x,y); d=abs(x-y)\n    if d==0: return False\n    return (s%7) in rows[d%7]\nbad=[(x,y) for x in range(13,N+1) for y in range(13,N+1) if P[1,2,x,y]!=claim(x,y)]\nprint(\"checked pairs:\",(N-12)**2,\"mismatches:\",len(bad))\nprint(\"P at (12,12):\",P[1,2,12,12])\nfor t in range(25):\n  seen={};c=0\n  for x in range(13,120):\n    for y in range(13,120):\n      k=(x%7,y%7,abs(x-y)<=t); v=bool(P[1,2,x,y])\n      if k in seen and seen[k]!=v: c+=1\n      seen.setdefault(k,v)\n  print('t',t,'conflicts',c)\n",'check','exec'))

