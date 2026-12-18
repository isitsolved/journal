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
def run(*a):
    print('Running',*a,flush=True)
    s=subprocess.run(a,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    out=s.stdout.decode('utf8','replace').replace('\r','')
    print(out,flush=True)
    s.check_returncode()
    return out
manifest()
for p in ['RealBraid.py','ShortWords.py','Nielsen.py','Genus.py']:
    run(sys.executable,'-B',p)
exe=base/('nielsen-replay.exe' if os.name=='nt' else 'nielsen-replay')
run(os.environ.get('CC','clang'),'-O3','-std=c99','Nielsen.c','-o',str(exe))
assert 'final 34512896 labelled 17394499584 residual 20643840' in run(str(exe))
assert 'version 4.33.1,' in run('lean','--version')
src=Path('Triple.lean').read_text('utf8')
assert not re.search(r'\b(sorry|axiom|admit|native_decide|run_tac|implemented_by|unsafe|sorryAx)\b',src)
names=re.findall(r'(?m)^theorem (\w+)',src)
assert len(set(names))==len(names)==14
out=run('lean','-j1','-o','Triple.olean','Triple.lean')
for n in names:
    line=next(s for s in out.splitlines() if s.startswith("'BraidProof."+n+"' "))
    assert 'does not depend on any axioms' in line or set(line.split('[')[1].split(']')[0].split(', '))<={'propext','Quot.sound','Classical.choice'}
assert 'replaying Triple\n' in run('leanchecker','-v','Triple')
manifest()
print('PASS: 14 Lean theorems, two braid computations, orbit and genus checks.')
