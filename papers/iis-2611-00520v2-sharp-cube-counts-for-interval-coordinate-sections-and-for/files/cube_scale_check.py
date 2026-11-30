"""Exact small checks for the independent-scale bound on arbitrary point sets."""
from itertools import combinations, product


def lifts(values, scales):
    """A consistent signed edge count gives a lift on each component."""
    remaining = set(values)
    while remaining:
        root = remaining.pop()
        seen = {root:(0,)*len(scales)}
        todo = [root]
        while todo:
            u = todo.pop()
            for j, side in enumerate(scales):
                for sign in [-1,1]:
                    v = u+sign*side
                    if v not in values:
                        continue
                    value = list(seen[u])
                    value[j] += sign
                    label = tuple(value)
                    if v in seen and seen[v] != label:
                        return False
                    if v not in seen:
                        seen[v] = label
                        remaining.remove(v)
                        todo.append(v)
    return True


def cube_count(points, side):
    d=len(next(iter(points)))
    corners=list(product((0,side),repeat=d))
    return sum(all(tuple(x+y for x,y in zip(p,c)) in points for c in corners)
               for p in points)


def check_two_dimensions():
    grid = list(product(range(3),repeat=2))
    checks = 0
    for mask in range(1,1<<len(grid)):
        points = {p for i,p in enumerate(grid) if mask>>i & 1}
        axes = [set(a) for a in zip(*points)]
        n=len(points)
        for sides in [(1,),(2,),(1,2)]:
            if not all(lifts(a,sides) for a in axes):
                continue
            c=sum(cube_count(points,s) for s in sides)
            assert n-c-1 >= 0 and (n-c-1)**2 >= 4*c
            checks += 1
    return checks


def check_four_dimensions():
    grid=set(product(range(3),repeat=4))
    assert cube_count(grid,1)==16 and cube_count(grid,2)==1
    assert not lifts({0,1,2},(1,2))
    # Two different scales both occur. Fill to size 81 with separated points.
    points = set(product((0,1),repeat=4)) | set(product((0,11),repeat=4))
    for k in range(81-len(points)):
        points.add((100+20*k,)*4)
    assert len(points)==81
    assert all(lifts(set(a),(1,11)) for a in zip(*points))
    assert cube_count(points,1)==cube_count(points,11)==1
    for cut in range(1,6):
        # Cartesian coordinates encoding two independent length directions locally.
        levels=[0,1,11]
        points={tuple(levels[i] for i in p) for p in product(range(3),repeat=4)
                if sum(p)<=cut}
        assert all(lifts(set(a),(1,11)) for a in zip(*points))
        assert sum(cube_count(points,side) for side in (1,11)) <= 16


if __name__ == '__main__':
    print('Exact set/scale checks on a 3 by 3 square:',check_two_dimensions())
    check_four_dimensions()
    print('Verified the four-dimensional 16+1 grid and bounded multi-scale examples.')
