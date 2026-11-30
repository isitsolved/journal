python3 -m venv .venv && .venv/bin/pip install mpmath==1.3.0 gmpy2==2.2.1 python-flint==0.6.0 sympy==1.13.3
.venv/bin/python scripts/compute_digits.py 10000000        # 2a: ~1.5 min, ~1.4 GB peak
.venv/bin/python scripts/cf_bound.py 10000000              # 2b/2c: ~5 min
.venv/bin/python scripts/compute_digits.py 1000000
.venv/bin/python scripts/verify_cf.py 10000000 1000000     # independent CF check: ~5 min
.venv/bin/python scripts/algebraic_bound.py 1000000 8 333000 16 34000   # 2d
.venv/bin/python scripts/verify_algebraic.py 1000000 16 34000           # second-pass check
.venv/bin/python scripts/stage3_hermite_pade.py && .venv/bin/python scripts/stage3_fit.py
.venv/bin/python scripts/lts_thresholds.py                 # appendix
unzip e-plus-pi-lean-v2.zip && cd e-plus-pi-lean && lake exe cache get && lake build
