K=bnfinit(y^2-y+433);L=bnfinit(y^2+233);
if(!bnfcertify(K)||!bnfcertify(L),error("class groups"));
print(K.cyc," ",rnfdisc(K,x^2+3)[1]," ",L.cyc," ",rnfdisc(L,x^2+1)[1]);
if(kronecker(-3,5)!=-1||kronecker(-4,3)!=-1,error("twist"));
sqclasses(p,t)=Set([core(2*p+t),core(2*p-t)]);
if(kronecker(-1731,7)!=-1||kronecker(-1731,11)!=-1,error("inert"));
print(setintersect(sqclasses(7,-10),sqclasses(11,2)));
M=mfinit([32*233,2,233],0);
A=mfheckemat(M,3);
B=matker(A^2+matid(mfdim(M)));
V=mfcoefs(M,361)*B;
print("dim ",mfdim(M)," kernel ",matsize(B)[2]);
if(mfdim(M)!=234||matsize(B)[2]!=4||!norml2(V[2,]),error("space"));
forprime(p=17,19,if(kronecker(-932,p)!=-1,error("inert"));w=V[p^2+1,]+p*kronecker(233,p)*V[2,];if(w!=56*kronecker(233,p)*V[2,],error("coefficient"));print(p," ",w," vs ",V[2,]))
print(setintersect(sqclasses(17,-22),sqclasses(19,18)));
quit