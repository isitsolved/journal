K=bnfinit(y^2-y+46);a=Mod(y,K.pol);R=idealprimedec(K,3)[1];
if(rnfdisc(K,x^2+3)[1]!=1,error("unramified"));
for(i=1,2,P=idealprimedec(K,2)[i];d=if(idealval(K,1+a,P)==0,1+a,2-a);if(rnfdisc(K,x^2-d)[1]!=idealmul(K,R,idealpow(K,P,2)),error("conductor"));print(idealpow(K,P,4)," ",idealmul(K,R,idealpow(K,P,4))))
if(kronecker(-3,11)!=-1,error("twist"));
if(kronecker(-183,5)!=-1||kronecker(-183,7)!=-1,error("inert"));
print(setintersect(Set([core(10-5),core(10+5)]),Set([core(14-1),core(14+1)])));
if(kronecker(1-44,3)!=-1,error("line"));
quit