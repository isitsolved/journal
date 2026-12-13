lake build
lake env leanchecker --fresh Results
python audit.py
python minima.py --map e e 123 --level 10 --rank 17
