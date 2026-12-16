"""Run in the unzipped directory with Python >= 3.10, Lean 4.33.1 on PATH."""
import os,re,sys,hashlib,subprocess
from pathlib import Path
if not __debug__: raise SystemExit("Use Python without -O")
os.chdir(Path(__file__).resolve().parent)
os.environ["LEAN_PATH"]=str(Path.cwd())
for line in Path("SHA256SUMS").read_text().splitlines():
    d,p=line.split("  ")
    assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==d,p
def run(*a):
    print(*a,flush=True)
    s=subprocess.check_output(a,stderr=subprocess.STDOUT).decode("utf8").replace("\r","")
    print(s,flush=True)
    return s
assert '4.33.1' in run("lean","--version")
src=Path('Six.lean').read_text(encoding="utf8")
def bits(name):
    return re.search(r'def '+name+r' : Nat := 0b([01]{36})\n',src)[1]
tables=[bits(t) for t in ('T0','S0','T2','S2')]
def product(m,n):
    return [sum(int(m[6*i+k])*int(n[6*k+j]) for k in range(6))%2 for i in range(6) for j in range(6)]
def block(t,s,u,v):
    return [t,s,u,v,''.join(str(a^b) for a,b in zip(product(s,t),product(v,u)))]
a,b,c,d=tables
want=[block(a,b,c,d),block(b,a,d,c)]
def rows(s):
    x=[m.replace(' ','') for m in re.findall(r'(?<![01])(?:[01]{6} ){5}[01]{6}(?![01])',s)]
    assert len(x)==10
    return [x[:5],x[5:]]
h=run(sys.executable,'-B','Hecke.py')
assert rows(h)==want and h.count('charpoly = X^6 + 1')==2
i=run(sys.executable,'-B','Independent.py')
assert rows(i)==want[::-1] and i.count('polynomial 0b1000001')==2
assert 'Characteristic-zero identities and both reductions passed.' in run(sys.executable,'-B','CrossCheck.py')
print("Both orientations and all matrix entries agree with Six.lean.",flush=True)
for t in ('Field8','Six'):
    s=run('lean','-j1','-M2048','-o',t+'.olean',t+'.lean')
    assert 'sorry' not in s
for t in ('ThreeAB.coefficients','ThreeAB.no_three'):
    if "'"+t+"' does not depend on any axioms" in s:continue
    m=re.search(re.escape("'"+t+"' depends on axioms: [")+r'([^\]]*)\]',s)
    assert m and set(m[1].split(', '))<={'Classical.choice','Quot.sound','propext'}
r=run('leanchecker','-v','Field8','Six')
assert all('replaying '+n+'\n' in r for n in ('Field8','Six'))
print("Both modules replayed.")
