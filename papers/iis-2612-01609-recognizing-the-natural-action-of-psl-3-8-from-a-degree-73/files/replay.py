from pathlib import Path
import hashlib,os,re,subprocess,sys
if not __debug__:raise SystemExit('enable assertions')
base=Path(__file__).resolve().parent
os.chdir(base)
os.environ['LEAN_NUM_THREADS']='1'
os.environ['LEAN_PATH']=str(base)
def manifest():
    for line in Path('SHA256SUMS').read_text('ascii').splitlines():
        h,n=line.split('  ',1)
        assert hashlib.sha256(Path(n).read_bytes()).hexdigest()==h,n
def run(*a,folder=base):
    print('Running',*a,flush=True)
    s=subprocess.run(a,cwd=folder,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    out=s.stdout.decode('utf8','replace').replace('\r','')
    print(out,flush=True)
    s.check_returncode()
    return out
manifest()
assert 'version 4.33.1,' in run('lean','--version')
for name,ns,count in [('PlaneBounds','Orbit73',10),('RatioTest','Cross73',15)]:
    src=Path(name+'.lean').read_text('utf8')
    assert not re.search(r'\b(sorry|axiom|admit|native_decide|run_tac|implemented_by|unsafe|sorryAx)\b',src)
    names=re.findall(r'(?m)^theorem (\w+)',src)
    assert len(set(names))==len(names)==count
    out=run('lean','-j1','-o',name+'.olean',name+'.lean')
    for n in names:
        line=next(s for s in out.splitlines() if s.startswith("'"+ns+'.'+n+"' "))
        assert 'does not depend on any axioms' in line or set(line.split('[')[1].split(']')[0].split(', '))<={'propext','Quot.sound','Classical.choice'}
    assert 'replaying '+name+'\n' in run('leanchecker','-v',name)
def check(path):
    p=Path(path)
    run(sys.executable,'-B',p.name,folder=p.parent)
check('candidate18/Ratio.py')
check('compact73/Test.py')
manifest()
check('compact73/Orbit.py')
check('compact73/Negative.py')
from json import loads,dumps
p=Path('compact73')
c=loads((p/'control1u1.json').read_bytes())
(p/'example.json').write_bytes(dumps(c['f']).encode())
run(sys.executable,'-B','Identify.py','example.json','result.json',folder=p)
r=loads((p/'result.json').read_bytes())
assert r['group_test']=='C73' and r['plane'].pop('general') and r['plane']==c
manifest()
print('PASS: 25 Lean theorems, cyclic and negative controls and general identification.')
