from pathlib import Path
import time,os,re,sys,subprocess
if not __debug__:raise SystemExit('Run with assertions enabled.')
base='Count397 Actions397 Cosets397 Pairs397 Index397 Generation397 Cycles397 Witnesses397 Field32 Field1024 Matrix397 Independence397 Conjugate397 Points397 Action397 Diagonal397 Powers397 Torus397 Move397 Geometry397 Residue397 Orders397 Full397 Generators397 Small397 Joint397 Twist397 Combined397 Orthogonal397 WittBasis397 Reduce397 CyclicBasis397 Hankel397 Extension397 Algebra397 Frame397 Descent397 Pairing397 Projector397 Trace397 Moments397 Image397 Over397 Level397 JointDescent397 LineData397 Line397 Bits397 Abstract397 Shift397 Operator397 Eigen397 Symmetry397 Bridge397'.split()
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
        if '--existing' not in sys.argv:run(['lean','-j1','-M2200','-o',stem+'.olean',stem+'.lean'])
    assert len(set(names))==len(names)
    source=''.join('import '+s+'\n' for s in modules)+''.join('#print axioms '+n+'\n' for n in names)
    Path('Audit397.lean').write_text(source,encoding='utf8')
    log=run(['lean','-j1','Audit397.lean'])
    for n in names:
        if f"'{n}' does not depend on any axioms" in log:continue
        m=re.search(re.escape(f"'{n}' depends on axioms: [")+r'([^\]]*)\]',log)
        assert m and set(m[1].split(', '))<={'Classical.choice','Quot.sound','propext'},n
    print(len(names),'named theorems audited',flush=True)
    if '--no-checker' not in sys.argv:
        for i in range(0,len(modules),5):
            block=modules[i:i+5]
            replay=run(['leanchecker','-v',*block]).replace('\r','')
            for stem in block:assert 'replaying '+stem+'\n' in replay
        print(len(modules),'modules replayed',flush=True)
if __name__=='__main__':
    run([sys.executable,'-B','line_data.py'])
    run([sys.executable,'-B','check397.py','--quick'])
    audit(base)
