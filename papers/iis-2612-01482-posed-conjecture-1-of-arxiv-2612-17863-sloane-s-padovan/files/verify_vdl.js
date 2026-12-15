// Exact (BigInt) check of counterexamples to Sloane's 2017 conjecture on A000931.
// Van der Laan property: for every window of 4 consecutive terms, max = sum of two smallest.
// Merging with c*Padovan (any shift, any c>=0) implies the tail satisfies a(n)=a(n-2)+a(n-3);
// we exhibit failures of that recurrence in every period / every block, so no tail can merge
// (c=0 excluded because no tail is identically zero).
const N = 30000;
function vdlOK(a){ for(let i=0;i+3<a.length;i++){ const w=a.slice(i,i+4).sort((x,y)=>x<y?-1:x>y?1:0); if(w[3]!==w[0]+w[1]) return [false,i]; } return [true,-1]; }
function padFails(a){ let f=[]; for(let n=3;n<a.length;n++) if(a[n]!==a[n-2]+a[n-3]) f.push(n); return f; }
const seqs = {};
seqs.A177704 = Array.from({length:N},(_,n)=>[1n,1n,1n,2n][n%4]);
seqs.A328943 = Array.from({length:N},(_,n)=>BigInt(2+n%4));
// A321341 (paper's form): blocks of 8 with m=3k+2: m,m,1,m+1,m+1,m+2,1,m+2
seqs.A321341 = []; for(let k=0;seqs.A321341.length<N;k++){ const m=BigInt(3*k+2); seqs.A321341.push(m,m,1n,m+1n,m+1n,m+2n,1n,m+2n); }
// A321664: a(3t)=F(t+2)-1, a(3t+1)=F(t+2), a(3t+2)=F(t+1)
const F=[0n,1n]; for(let i=2;i<N;i++) F.push(F[i-1]+F[i-2]);
seqs.A321664 = []; for(let t=0;seqs.A321664.length<3000;t++) seqs.A321664.push(F[t+2]-1n,F[t+2],F[t+1]);
const oeis = {
 A321341:"1,1,1,2,2,1,3,3,4,1,4,5,5,1,6,6,7,1,7,8,8,1,9,9,10,1,10,11,11,1,12,12,13,1,13,14,14,1,15,15,16,1,16,17,17,1,18,18,19,1,19,20,20,1,21,21,22,1,22,23,23,1,24,24,25,1,25,26,26,1,27,27,28,1,28",
 A321664:"0,1,1,1,2,1,2,3,2,4,5,3,7,8,5,12,13,8,20,21,13,33,34,21,54,55,34,88,89,55,143,144,89,232,233,144,376,377,233,609,610,377,986,987,610,1596,1597,987,2583,2584,1597,4180,4181,2584,6764,6765,4181,10945"};
for(const [k,a] of Object.entries(seqs)){
  const [ok,at]=vdlOK(a); const pf=padFails(a);
  let match='';
  if(oeis[k]){ const o=oeis[k].split(',').map(BigInt); const off = k==='A321341'?3:0; // OEIS A321341 has a 1,1,1 prefix
    match = ' oeis-match:'+o.slice(off).every((v,i)=>v===a[i]); }
  console.log(k,'len',a.length,'VdL holds:',ok,at,'Padovan-recurrence failures:',pf.length,'last failure at n=',pf[pf.length-1],match);
}
// Also: OEIS A321341 itself including its 1,1,1 prefix
const o=("1,1,1,"+seqs.A321341.map(String).join(',')).split(',').map(BigInt); console.log('A321341 with OEIS prefix VdL:',vdlOK(o)[0]);
