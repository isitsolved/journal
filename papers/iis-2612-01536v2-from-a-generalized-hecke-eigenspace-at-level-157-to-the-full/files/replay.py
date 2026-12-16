"""Reproduce the level-157 certificate, one module at a time."""
from pathlib import Path
import hashlib,json,os,re,subprocess,sys,time
if not __debug__:raise SystemExit("Run Python without -O")
sys.stdout.reconfigure(encoding="utf-8")
os.chdir(Path(__file__).resolve().parent)
src=Path.cwd()
info=json.loads((src/'manifest.json').read_bytes())
modules=info['modules']
names=info['theorems']
assert len(names)==len(set(names)) and 'At157.finite_certificate' in names
assert modules[-1]=='Frobenius157'
out=src/'build'
out.mkdir(exist_ok=True)
env={**os.environ,'LEAN_PATH':str(out),'LEAN_NUM_THREADS':'1'}
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def run(*cmd):
    print(time.strftime('%Y-%m-%d %H:%M:%S'),*cmd,flush=True)
    p=subprocess.run(cmd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,env=env)
    s=p.stdout.decode('utf-8',errors='replace')
    print(s,flush=True)
    p.check_returncode()
    return s
assert 'version 4.33.1,'in run('lean','--version')
hashes={}
resume='--resume' in sys.argv
for mod in modules:
    raw=Path(mod+'.lean').read_bytes()
    code=raw.decode('utf-8-sig')
    assert not re.search(r'\b(sorry|admit|unsafe|axiom|native_decide|run_tac|implemented_by)\b',code),mod
    dep=[k for k in re.findall(r'(?m)^import\s+(\w+)',code) if k not in ('Std','Init')]
    h=hashlib.sha256(raw+''.join(hashes[k] for k in dep).encode()).hexdigest()
    o=out/(mod+'.olean')
    stamp=out/(mod+'.built')
    if not (resume and o.is_file() and stamp.is_file() and stamp.read_text()==h):
        if stamp.is_file():stamp.write_text('')
        run('lean','-j1','-M3072','-o',str(o),mod+'.lean')
        stamp.write_text(h)
    hashes[mod]=h
audit=out/'Audit.lean'
audit.write_bytes(('import Frobenius157\n#check At157.unnormalized_image\n#check At157.finite_certificate\n'+''.join('#print axioms '+n+'\n' for n in names)).encode())
log=run('lean','-j1',str(audit))
for n in names:
    if f"'{n}' does not depend on any axioms" in log:continue
    match=re.search(re.escape(f"'{n}' depends on axioms: [")+r'([^\]]*)\]',log)
    assert match and set(match.group(1).split(', '))<={'Classical.choice','Quot.sound','propext'},n
print('Axiom audit passed:',len(names),'named theorems',flush=True)
# Run leanchecker at the output directory so the modules can be resolved there.
os.chdir(out)
for start in reversed(range(0,len(modules),5)):
    block=modules[start:start+5]
    todo=[]
    for mod in block:
        if resume and (out/(mod+'.checked')).is_file() and (out/(mod+'.checked')).read_text()==digest(out/(mod+'.olean')):
            print('Previously replayed',mod,flush=True)
            continue
        todo.append(mod)
    if todo:
        result=run('leanchecker','-v',*todo)
        for mod in todo:
            assert 'replaying '+mod+'\n' in result.replace('\r',''),mod
            (out/(mod+'.checked')).write_text(digest(out/(mod+'.olean')))
print('Kernel replay passed:',len(modules),'modules',flush=True)
