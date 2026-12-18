#!/bin/bash
set -euo pipefail

echo "=== [1/3] Running Theorem 1 (Bilu-Tichy & P_k Indecomposability) Audit ==="
python3 verify_bilu_tichy_686.py

echo ""
echo "=== [2/3] Running Theorem 2 (48 Exact Polynomial-Positivity Runge Certificates + 43 Exact Python Sweeps) ==="
python3 verify_runge_certificates_686.py

echo ""
echo "=== [3/3] Compiling and Running C++20 Finite-Range Sweeper (All 48 Cases + Self-Test) ==="
g++ -O3 -std=c++20 -Wall -Wextra sweep_686.cpp -o sweep_686_bin
./sweep_686_bin
rm -f sweep_686_bin

echo ""
echo "=== ALL 3 VERIFICATION GATES PASSED ==="
