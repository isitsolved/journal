lake build
lake env lean Check.lean
lake env leanchecker --fresh Returns
python -B audit.py
python -B replay.py
