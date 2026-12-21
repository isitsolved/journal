import sys; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from selmer2 import selmer_rank
tab={2:2,3:3,4:3,5:3,6:2,7:3,8:3,9:3,10:3,11:3,12:2,13:2,14:3,15:2,16:3,17:3,18:3,19:4,20:3,21:3,22:3,23:2,24:2,25:3,26:2,27:3,28:3,29:3,30:2,31:3}
for kk in list(range(2,32))+[315,582]:
    a,b,c=9*kk+3,25*kk+5,64*kk+16
    s,S=selmer_rank([-b*c,-a*c,-a*b])
    print(kk,'s=',s,'rank(paper)=',tab.get(kk),'OK' if tab.get(kk) is None or (s>=tab[kk] and (s-tab[kk])%2==0) else 'BAD')
