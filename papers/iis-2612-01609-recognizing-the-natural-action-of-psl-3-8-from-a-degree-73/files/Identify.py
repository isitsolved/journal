"""Exact algorithm for the natural PSL(3,8) action, with 3 inert in the power basis."""
from Plane import *
from Orbit import linear_group,reps
from math import comb
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'candidate18'))
from Ratio import certify

def normalized(f):
    monic(f)
    t=(-f[1]+36)//73
    s=1 if -f[1]>=73*t else -1
    a=[s**j*sum(comb(73-i,j-i)*t**(j-i)*f[i] for i in range(j+1)) for j in range(74)]
    assert 0<=-a[1]<=36
    return a
def decide_verified(c):
    verify(c)
    ans=certify(c['f'],unit=c['unit'])
    if not ans['linear']:return 'nontrivial semilinear quotient'
    return linear_group(c['f'])
def identify(f,short=False):
    """short=True requires a separate height proof for negative plane decisions."""
    a=normalized(f)
    roots3(a)
    for u in reps():
        c=build(a,u,general=not short)
        try:verify(c)
        except ValueError as e:
            print('multiplier',u,'failed:',e,flush=True)
            continue
        if not certify(a,unit=u)['linear']:
            return 'nontrivial semilinear quotient',c
        return linear_group(a),c
    return 'no invariant plane in the natural action',None

if __name__=='__main__':
    if len(sys.argv)!=3:raise SystemExit('Identify.py polynomial.json result.json')
    result,c=identify(json.loads(Path(sys.argv[1]).read_bytes()))
    Path(sys.argv[2]).write_bytes((json.dumps(dict(group_test=result,plane=c),separators=(',',':'))+'\n').encode())
    print(result,flush=True)
