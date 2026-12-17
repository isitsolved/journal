"""Recompute the seven data files from scratch, verify them and check the Lean proofs."""
from pathlib import Path
import hashlib,json,re,subprocess,sys,os,tempfile,shutil,time
if not __debug__:raise SystemExit('enable assertions')
base=Path(__file__).resolve().parent
os.chdir(base)
def sha(f):return hashlib.sha256(Path(f).read_bytes()).hexdigest()
def run(cmd):
    print(time.asctime(),*cmd,flush=True)
    p=subprocess.run(cmd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,env=env)
    s=p.stdout.decode('utf-8','replace').replace('\r','')
    print(s,flush=True)
    p.check_returncode()
    return s
def lean():
    assert 'version 4.33.1,'in run(['lean','--version'])
    names=[]
    for stem,ns in [('Field8','Fano8.F'),('Dyadic','Dyadic')]:
        src=Path(stem+'.lean').read_text(encoding="utf8")
        assert not re.search(r'\b(sorry|axiom|admit|native_decide|run_tac|implemented_by|unsafe|sorryAx)\b',src)
        names.extend(ns+'.'+x for x in re.findall(r'(?m)^theorem ([\w.]+)',src))
        run(['lean','-j1','-M1800','-o',stem+'.olean',stem+'.lean'])
    assert len(set(names))==len(names)==18
    Path('Audit.lean').write_bytes(('import Dyadic\n'+''.join('#print axioms '+n+'\n' for n in names)).encode())
    log=run(['lean','-j1','Audit.lean'])
    for n in names:
        if f"'{n}' does not depend on any axioms" in log:continue
        m=re.search(re.escape(f"'{n}' depends on axioms: [")+r'([^\]]*)\]',log)
        assert m and set(m[1].split(', '))<={'Classical.choice','Quot.sound','propext'},n
    out=run(['leanchecker','-v','Field8','Dyadic'])
    for m in ['Field8','Dyadic']:assert 'replaying '+m+'\n'in out
    print('Lean replay verified, 18 named theorems.',flush=True)
if __name__=='__main__':
    assert set(sys.argv[1:])<=set(['--data-only','--lean-only']) and len(sys.argv)<=2
    for line in Path('SHA256SUMS').read_text(encoding='utf8').splitlines():
        d,name=line.split('  ')
        assert sha(name)==d,name
    with tempfile.TemporaryDirectory(dir=base)as tmp:
        for ext in ['*.py','*.lean']:
            for f in base.glob(ext):
                if f.name!='replay.py':shutil.copyfile(f,Path(tmp)/f.name)
        os.chdir(tmp)
        env=dict(os.environ,LEAN_PATH=str(Path.cwd()),LEAN_NUM_THREADS='1')
        try:
            if '--lean-only' not in sys.argv:
                for m in ['Fields','Actions','Models','Products','Catalogue','Audit','Index','Unipotent','AllTwo']:
                    run([sys.executable,'-B',m+'.py'])
                for f in ['fields.json','actions.json','models.json','degree73.json','unipotent.json','allmodels.json','alltwo.json']:
                    assert sha(f)==sha(base/f),f
                print('All seven regenerated files agree byte for byte.',flush=True)
            if '--data-only' not in sys.argv:lean()
        finally:os.chdir(base)
