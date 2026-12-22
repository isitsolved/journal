\\ Independent check in PARI/GP. Run from the extracted certificate directory:
\\ gp -fq -s 512M ../audit273.gp
default(nbthreads,2);
check273(M,d,c,name)={
  my(n=273,e=matid(n)[,1],w=e,v=Mod(1,13)*e,L=Mod(1,13)*M,K=matid(n),s=1);
  if(#c!=274||c[1]!=1||matsize(M)!=[n,n],error("shape"));
  for(j=1,n,K[,j]=lift(v);v=L*v);
  if(matrank(Mod(1,13)*K)!=n,error("not cyclic at 13"));
  print(name," cyclic rank 273 at 13");
  for(j=1,n,s*=d;w=M*w;w[1]+=c[j+1]*s);
  if(w!=0*e,error("Horner residual"));
  print(name," exact integer Horner residual zero, denominator ",d);
}
degrees273(c,p)={
  my(f=Mod(1,p)*Pol(c),g,F,v);
  g=gcd(f,deriv(f)); if(poldegree(g)!=0,error("multiple root"));
  F=factor(f);v=vector(matsize(F)[1],i,poldegree(F[i,1]));
  if(vecsum(v)!=273,error("degrees"));
  print("p=",p," gcd degree 0, degrees ",v);
  vecsort(v)
}
run273()={
  my(A=read("A.dat"),Y=read("Y.dat"),P=readvec("candidate273_x2.txt"),Q=readvec("small273.txt"),h=read("den.txt"));
  if(h!=8448,error("denominator"));
  for(i=1,2,my(c=if(i==1,P,Q));
    if(degrees273(c,13)!=[91,91,91],error("13"));
    if(degrees273(c,29)!=concat([1],vector(16,j,17)),error("29"));
  );
  if(A*Y!=Y*A,error("commutator"));
  print("integer commutator zero");
  check273(A,192,P,"P");
  check273(Y,h,Q,"Q");
  print("PASS independent check");
}
run273()
quit
