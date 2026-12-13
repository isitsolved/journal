from itertools import product
def mv(m,v):return tuple(sum(a*b for a,b in zip(row,v)) for row in m)
def tr(m):return tuple(zip(*m))
def mul(m,n):return tr([mv(m,v) for v in tr(n)])
def sub(m,n):return tuple(tuple(a-b for a,b in zip(x,y)) for x,y in zip(m,n))
def dot(x,y):return sum(i*j for i,j in zip(x,y))
A=((7,4,11),(10,6,15),(9,5,15))
B=((97,56,153),(133,77,209),(132,76,209))
Y=((26,15,41),(36,21,56),(35,20,56))
Q=sub(mul(Y,Y),Y)
J=((1,0,1),(0,0,1),(1,1,1))
Z=[(1,1,1),(2,3,3),(8,11,11)]
if __name__=='__main__':
 for m,x in [(A,Z[1]),(B,Z[0])]:
  for g in [Y,Q]:
   d=mv(J,mv(sub(mul(g,m),mul(m,g)),x))
   print('slide',d, [dot(d,z) for z in Z])
   for v in (Y,A,B):print([dot(d,mv(v,z)) for z in Z+list(tr(A)+tr(B)+tr(Y))])
 D=((2,1),(1,1));X=((3,1),(2,1));q=((2,1),(2,0));I=((1,0),(0,1))
 for U,V,W in product((I,q),repeat=3):
  def word(x,ls):
   for m in ls:x=mv(m,x)
   return x
  print([[dot((k,1),word(x,[X,X,X,U,V,W]))-dot((k,1),word(x,[D,U,D,V,D,W,D])) for k in (1,4)] for x in [(1,1),(2,1)]])
