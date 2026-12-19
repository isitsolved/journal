theorem main34 (F : Facts 4 P) {a : List Nat} (h : P 3 a) {r : Nat}
    (hr1 : 3 ≤ r) (hr2 : r ≤ choose (3+4) 4)
    (hH : sumTo a 4 ≤ choose (3+4) 4 - r) : total a ≤ HLS 3 4 r
