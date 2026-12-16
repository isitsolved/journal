from pathlib import Path
import os,sys,hashlib,subprocess,re
if not __debug__: raise SystemExit('Run without -O')
os.chdir(Path(__file__).resolve().parent)
os.environ['LEAN_PATH']=str(Path.cwd())
for line in Path('SHA256SUMS').read_text().splitlines():
    d,p=line.split('  ')
    assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==d,p
def run(*a):
    print(*a,flush=True)
    s=subprocess.check_output(a,stderr=subprocess.STDOUT).decode("utf8").replace("\r","")
    print(s,flush=True)
    return s
import Certificate as C
assert C.make().encode()==Path('Cubic.lean').read_bytes()
src=Path('Cubic.lean').read_text(encoding="utf-8")
body=Path('NoThree.md').read_text(encoding="utf-8")
ind=run(sys.executable,'-B','IndependentCD.py')
for n,dims in [(7,[0,2,0,0,0,0,0,0]),(9,[0,1,0,2,0,1,0,0])]:
    lines=[x for x in ind.splitlines() if re.fullmatch(str(n)+r'( [0-7]{7}){7}',x)]
    assert len(lines)==2
    for i,m in enumerate(C.blocks(n)):
        rows=' '.join(''.join(map(str,row)) for row in m)
        assert lines[i]==str(n)+' '+rows
        assert 'T'+str(i)+' '+rows in body
    for i,dim in enumerate([0]+dims):
        line=next(l for l in src.splitlines() if l.startswith('theorem proof'+str(n)+str(i)+' '))
        mask=int(line.split(' := by')[0].split()[-1])
        assert 0<=mask<128 and mask.bit_count()==dim
    assert sum(dims)<6
print('All four matrices, both nullity bounds and both sets of Lean witnesses agree.',flush=True)
assert 'version 4.33.1,' in run('lean','--version')
for t in ('Field8','Cubic'):
    s=run('lean','-j1','-M1800','-o',t+'.olean',t+'.lean')
    assert 'sorry' not in s
for n in [7,9]:
    for j in range(9):
        key="\'Cubic.proof"+str(n)+str(j)+"\' depends on axioms: ["
        m=re.search(re.escape(key)+r'([^\]]*)\]',s)
        assert m and set(m[1].split(', '))<={'Classical.choice','Quot.sound','propext'}
r=run('leanchecker','-v','Field8','Cubic')
assert all('replaying '+n+'\n' in r for n in ('Field8','Cubic'))
print("Both modules replayed. All 18 witnesses audited.")
