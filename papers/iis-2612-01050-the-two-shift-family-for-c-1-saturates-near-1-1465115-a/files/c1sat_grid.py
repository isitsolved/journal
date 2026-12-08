import sys, json, numpy as np, warnings
warnings.filterwarnings('ignore')
sys.path.insert(0, '.')
from hp import setup, solve
from multiprocessing import Pool
def job(sc):
    s, c, m = sc
    try:
        S = setup(s, c, np.arange(2, m+1)); v, w, st = solve(S)
        return s, c, m, v, st
    except Exception as e:
        return s, c, m, None, str(e)[:60]
if __name__ == '__main__':
    ss = sys.argv[1].split(','); cs = sys.argv[2].split(','); m = int(sys.argv[3])
    jobs = [(s, c, m) for s in ss for c in cs]
    with Pool(4) as p:
        for r in p.imap_unordered(job, jobs):
            print(*r, flush=True)
