from pathlib import Path
import time,os,re,sys,subprocess
if not __debug__:raise SystemExit('Run with assertions enabled.')
base='Orbit32 Plane32 Model16 Field16 Points16 Lines16 Matrices16 Elementary16 Lift16 Reduction16 Trans739 Parity739 Divide739 Axis739 Fill739 Pencil739 Tori739 Generation739 Cayley16 Witness16 Image739 Hankel739 Extension739 Algebra739 Frame739 Descent739 Moments739 Over739 Data739 Line739 Packing739 Abstract739 Wide739 RightWide739 Eigen739 Packed739 Bridge739'.split()

env={**os.environ,'LEAN_PATH':str(Path.cwd()),'LEAN_NUM_THREADS':'1'}
def run(cmd):
    print(time.strftime('%H:%M:%S'),*cmd,flush=True)
    p=subprocess.run(cmd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,env=env)
    s=p.stdout.decode('utf8',errors='replace')
    print(s,flush=True)
    p.check_returncode()
    return s
def audit(modules):
    assert 'version 4.33.1,'in run(['lean','--version'])
    names=[]
    for stem in modules:
        s=Path(stem+'.lean').read_text(encoding='utf8')
        assert not re.search(r'\b(sorry|axiom|admit|native_decide|run_tac|implemented_by|unsafe)\b',s)
        ns=[]
        for row in s.splitlines():
            if row.startswith('namespace '):ns.append(row.split()[1])
            elif row.startswith('end '):assert ns.pop()==row.split()[1]
            elif row.startswith('theorem '):names.append('.'.join(ns+[row.split()[1]]))
        assert not ns,stem
        run(['lean','-j1','-M2048','-o',stem+'.olean',stem+'.lean'])
    assert len(set(names))==len(names)
    source=''.join('import '+s+'\n' for s in modules)+''.join('#print axioms '+n+'\n' for n in names)
    Path('AuditLine739.lean').write_text(source,encoding='utf8')
    log=run(['lean','-j1','AuditLine739.lean'])
    for n in names:
        if f"'{n}' does not depend on any axioms" in log:continue
        m=re.search(re.escape(f"'{n}' depends on axioms: [")+r'([^\]]*)\]',log)
        assert m and set(m[1].split(', '))<={'Classical.choice','Quot.sound','propext'},n
    print(len(names),'named theorems audited',flush=True)
    if modules:
        for i in range(0,len(modules),5):
            block=modules[i:i+5]
            replay=run(['leanchecker','-v',*block]).replace('\r','')
            for stem in block:assert 'replaying '+stem+'\n' in replay
        print(len(modules),'modules replayed',flush=True)
def check_sources():
    import json,hashlib
    from data_audit import audit as matrix_audit
    name="data739_19.json"
    assert hashlib.sha256(Path(name).read_bytes()).hexdigest()=="a1a881f029711317e58760f5e34b5d6b2bfa0375625149095b840a4010c1df5e"
    matrix_audit(name)
    data=json.loads(Path(name).read_bytes())
    assert data["line"]["dimension"]==274 and data["line"]["f"]==19
    tables=Path("Data739.lean").read_text(encoding="utf-8")
    packed=Path("Packed739.lean").read_text(encoding="utf-8")
    for p,want in [(3,[8,6]),(11,[2,7])]:
        assert data["line"]["pairs"][str(p)][:2]==want
        for j in (1,2):
            t="T"+str(p)+str(j)
            digs=data["ops"][str(p)][j-1]
            seq=re.search(r"def "+t+r" : List Nat := \[([^\]]*)\]",tables)[1]
            assert [int(a,16) for a in seq.split(",")]==digs
            code=sum(x<<(274*i) for i,x in enumerate(digs))
            assert "def code"+t+" : Nat := "+hex(code)+"\n" in packed
    print("All four arrays agree in JSON, Lean column lists and packed codes.",flush=True)
if __name__=="__main__":
    check_sources()
    audit(base)
