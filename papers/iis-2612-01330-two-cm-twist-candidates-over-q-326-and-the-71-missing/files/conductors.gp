K=bnfinit(y^2+326);a=Mod(y,K.pol);
forstep(s=1,-1,-2,d=163+s*10*a;E=ellinit([-2174420*d^2,4936546769*d^3/4],K);print(ellglobalred(E)[1]," expected ",idealhnf(K,9,a+s*4));if(ellglobalred(E)[1]!=idealhnf(K,9,a+s*4),error("wrong conductor")))
quit