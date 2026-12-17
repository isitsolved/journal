from pathlib import Path
import hashlib,sys,subprocess,re,os
if not __debug__:raise SystemExit('Run without -O')
os.chdir(Path(__file__).resolve().parent)
os.environ['LEAN_PATH']=str(Path.cwd())
os.environ['LEAN_NUM_THREADS']='1'
for line in Path('SHA256SUMS').read_text().splitlines():
    d,p=line.split('  ')
    assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==d,p
import Generate
assert Generate.source().encode()==Path('Quartics.lean').read_bytes()
def run(*a):
    print(Path(a[0]).name,*a[1:],flush=True)
    s=subprocess.check_output(a,stderr=subprocess.STDOUT).decode("utf8").replace("\r","")
    print(s,flush=True)
    return s
for a in [('Pencil.py',),('Discriminant.py',)]+([] if '--pencil' in sys.argv else [('Verify.py','4','131'),('Confirm.py',),('Character.py',)]):
    run(sys.executable,'-B',*a)
assert 'version 4.33.1,' in run('lean','--version')
mods=['Field8','Local','Orders','Transvection','Transport','Quartics','Spectrum']
for t in mods:
    src=Path(t+'.lean').read_text(encoding='utf8')
    assert not re.search(r'\b(sorry|axiom|admit|native_decide|run_tac|unsafe|implemented_by)\b',src)
    s=run('lean','-j1','-M2300','-o',t+'.olean',t+'.lean')
    assert 'sorry' not in s
    if t=='Field8':continue
    ns=re.search(r'(?m)^namespace ([\w.]+)',src)[1]
    for name in re.findall(r'(?m)^theorem (\w+)',src):
        k="'"+ns+"."+name+"'"
        if k+" does not depend on any axioms" in s:continue
        m=re.search(re.escape(k+' depends on axioms: [')+r'([^\]]*)\]',s)
        assert m and set(m[1].split(', '))<={'Classical.choice','Quot.sound','propext'}
r=run('leanchecker','-v',*mods)
assert all('replaying '+n+'\n' in r for n in mods)
print("Pencil, mask and seven Lean modules checked.")
if '--pencil' not in sys.argv:print("All 13721 witnesses and the exceptional identity checked.")
