"""Replay in a fresh extraction. Use --data for just the files and readback."""
from pathlib import Path
import hashlib,subprocess,sys,os,re,tomllib
if not __debug__:raise SystemExit('enable assertions')
base=Path(__file__).resolve().parent
os.chdir(base)
def py(*args):subprocess.run([sys.executable,'-B',*args],check=True)
def audit():
    for line in Path('SHA256SUMS').read_text('ascii').splitlines():
        h,n=line.split('  ',1)
        assert hashlib.sha256(Path(n).read_bytes()).hexdigest()==h,n
    cfg=tomllib.loads(Path('lakefile.toml').read_text())
    mods=sorted(cfg['lean_lib'][0]['roots'])
    assert len(mods)==157 and mods==sorted(p.stem for p in Path('.').glob('*.lean'))
    seen=set()
    def visit(m):
        if m in seen:return
        src=Path(m+'.lean').read_text('utf8')
        assert not re.search(r'\b(sorry|axiom|admit|native_decide|unsafe|implemented_by)\b',src),m
        for dep in re.findall(r'(?m)^import (\w+)',src):
            if dep!='Std':visit(dep)
        seen.add(m)
    visit('FieldRanks')
    assert set(mods)==seen
    print('157 Lean sources and all archive hashes verified',flush=True)
audit()
py('Readback.py')
py('Generate.py','4')
if '--cpp' in sys.argv or '--leanc' in sys.argv:
    for s,path in [('Export','Export.cpp'),('Bridge','bridge/Bridge.cpp')]:
        flags=['leanc','-DSMALL','-fno-exceptions','-march=native'] if '--leanc'in sys.argv else ['c++']
        prog=base/(s+('.exe' if os.name=='nt' else ''))
        subprocess.run([*flags,'-std=c++17','-O3',path,'-o',str(prog)],check=True)
        with open(s+'.txt','wb')as f:subprocess.run([str(prog)],stdout=f,check=True)
        py('bridge/Compare.py',s+'.txt','raw.txt')
if '--data' in sys.argv:sys.exit(0)
py('Run.py',*(['--resume']if '--resume' in sys.argv else []))
py('Finish.py')
py('AuditState.py')
audit()
print('Full replay complete')
