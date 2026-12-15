# 1. Verify symbolic, ratio-census, and PARI/GP smoothness certificates
python3 verify_theorems_ab.py

# 2. Compile pure-Init Lean 4.14.0 certificate module (zero external dependencies)
lean -DwarningAsError=true Erdos677TheoremsAB.lean

# 3. Rebuild PDF from LaTeX source
lualatex -interaction=nonstopmode Erdos_677_Uniform_Effective_Finiteness.tex
lualatex -interaction=nonstopmode Erdos_677_Uniform_Effective_Finiteness.tex
