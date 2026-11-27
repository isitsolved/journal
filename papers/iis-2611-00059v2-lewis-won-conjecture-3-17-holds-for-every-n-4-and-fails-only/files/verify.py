from math import factorial

# rows[m][k] = k! S(m,k) by the Stirling recurrence.
rows = [[1]]
for m in range(1, 129):
    p = rows[-1] + [0]
    rows.append([0] + [k * (p[k] + p[k-1]) for k in range(1, m+1)])


def F(n, m):
    assert 2*m <= n
    return sum((rows[m][k] * k**(n-2*m))**2 for k in range(1,m+1))


checked = []
for m in range(2,128):
    e = 0
    while m**(e+1) <= m * (m-1)**(e+1):
        e += 1
    assert m**e <= m * (m-1)**e and m**(e+1) > m * (m-1)**(e+1)
    n = 2*(m-1)+e
    if n >= 2*(m+1):
        assert F(n,m) > F(n,m+1)
        checked.append((m,n))
assert len(checked) == 124 and checked[0] == (4,10) and checked[-1] == (127,864)
assert 8**5 > 128*3**5 and 14*8 < 129
assert F(3,1) == 1 and F(2,1) == 1
print('124 feasible integer transition endpoints checked, m=4..127; largest n=864')
