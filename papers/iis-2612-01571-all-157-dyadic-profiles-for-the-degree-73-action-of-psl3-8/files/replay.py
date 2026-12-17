"""Rebuild profiles, polynomial data, global cuts and kernel certificates."""
from pathlib import Path
import tempfile,subprocess,hashlib,sys,os,re,shutil,time
if not __debug__:raise SystemExit('enable assertions')
base=Path(__file__).resolve().parent
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def run(cmd):
    print(time.asctime(),*cmd,flush=True)
    p=subprocess.run(cmd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,env=env)
    s=p.stdout.decode('utf-8','replace').replace('\r','')
    print(s,flush=True)
    p.check_returncode()
    return s
def check():
    assert 'version 4.33.1,'in run(['lean','--version'])
    names=[]
    for stem in ('Profiles','Rounding'):
        src=Path(stem+'.lean').read_text(encoding='utf8')
        assert not re.search(r'\b(sorry|axiom|admit|native_decide|run_tac|implemented_by|unsafe|sorryAx)\b',src)
        names+=['Profiles.'+n for n in re.findall(r'(?m)^theorem (\w+)',src)]
        run(['lean','-j1','-M1800','-o',stem+'.olean',stem+'.lean'])
    assert len(set(names))==len(names)==17
    Path('Audit.lean').write_bytes(('import Rounding\n'+''.join('#print axioms '+n+'\n' for n in names)).encode())
    s=run(['lean','-j1','Audit.lean'])
    for n in names:
        assert f"'{n}' does not depend on any axioms"in s or f"'{n}' depends on axioms: [propext]"in s,n
    s=run(['leanchecker','-v','Profiles','Rounding'])
    for m in ['Profiles','Rounding']:assert 'replaying '+m+'\n'in s
    print('Kernel verification passed for both modules and 17 theorem declarations.')
if __name__=='__main__':
    assert set(sys.argv[1:])<=set(['--lean-only','--data-only']) and len(sys.argv)<=2
    for line in (base/'SHA256SUMS').read_text(encoding='utf8').splitlines():
        h,k=line.split('  ')
        assert sha(base/k)==h,k
    with tempfile.TemporaryDirectory(dir=base)as tmp:
        for f in base.glob('*.py'):
            if f.name!='replay.py':shutil.copyfile(f,Path(tmp)/f.name)
        for k in ['alltwo.json','Rounding.lean']:
            shutil.copyfile(base/k,Path(tmp)/k)
        os.chdir(tmp)
        env=dict(os.environ,LEAN_PATH=str(Path.cwd()),LEAN_NUM_THREADS='1')
        try:
            if '--lean-only'in sys.argv:shutil.copyfile(base/'Profiles.lean','Profiles.lean')
            else:
                for s in ['Irred','Profiles','Global','MakeGlobal']:run([sys.executable,'-B',s+'.py'])
                for k in ['irred.json','tame14.json','profiles.json','global.json','Profiles.lean']:
                    assert sha(Path(k))==sha(base/k),k
                print('Four output files and Lean profile source match byte for byte.',flush=True)
            if '--data-only'not in sys.argv:check()
        finally:os.chdir(base)
