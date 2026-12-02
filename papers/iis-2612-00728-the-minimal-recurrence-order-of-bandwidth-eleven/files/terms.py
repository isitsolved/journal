"""Build the explicit row-transfer graph and generate its empty-to-empty terms."""
import argparse
import array
import ctypes as ct
import pathlib
import time


def table(k):
    size = 1 << (2*k)
    masks = [x for x in range(size) if bin(x).count("1") == k]
    ranks = {mask: i for i, mask in enumerate(masks)}
    states = len(masks)
    high = size // 2
    parents = array.array("I")
    unique = array.array("I")
    for mask in masks:
        if mask & high:
            unique.append(ranks[2*(mask ^ high) + 1])
        else:
            row = [ranks[2*mask]]
            for j in range(2*k-1):
                if j != k-1 and mask & (1 << j):
                    row.append(ranks[2*(mask ^ (1 << j)) + 1])
            parents.extend(row + [states]*(k+1-len(row)))
    assert len(unique)*2 == states
    assert masks[0] == (1 << k)-1
    return states, parents, unique


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("library", type=pathlib.Path)
    p.add_argument("width", type=int)
    p.add_argument("count", type=int)
    p.add_argument("output", type=pathlib.Path)
    p.add_argument("--prime", type=int, default=65521)
    args = p.parse_args()
    if not (0 < args.width <= 12 and 1 < args.prime < 2**32 // (1+args.width)):
        p.error("width or prime exceeds the unsigned 32-bit computation bounds")
    states, parents, unique = table(args.width)
    library = ct.CDLL(str(args.library.resolve()))
    ptr = ct.POINTER(ct.c_uint32)
    library.transfer_terms.argtypes = [ct.c_uint32]*3 + [ptr]*4 + [ct.c_uint32, ptr]
    library.transfer_terms.restype = None
    def ptr_to(a):
        assert a.itemsize == 4
        return (ct.c_uint32*len(a)).from_buffer(a)
    parents_c, unique_c = ptr_to(parents), ptr_to(unique)
    current = (ct.c_uint32*(states+1))()
    scratch = (ct.c_uint32*(states+1))()
    current[0] = 1
    result = []
    started = time.monotonic()
    while len(result) < args.count:
        count = min(8192, args.count-len(result))
        batch = (ct.c_uint32*count)()
        library.transfer_terms(args.width, states, args.prime, parents_c,
                               unique_c, current, scratch, count, batch)
        if count % 2:
            current, scratch = scratch, current
        result.extend(batch)
        print(len(result), "terms, %.1f s" % (time.monotonic()-started), flush=True)
    args.output.write_text("\n".join(map(str, result))+"\n", encoding="ascii")


if __name__ == "__main__":
    main()
