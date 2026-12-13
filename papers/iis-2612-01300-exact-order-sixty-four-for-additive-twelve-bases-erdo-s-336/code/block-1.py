layers = [{0}]
for j in range(1, 13):
    layers.append({x + y for x in layers[-1] for y in (0, 2, 5)})

def covered(b):
    return len({(x + j*b) % 330
                for j in range(1, 13) for x in layers[j]})

sizes = [covered(b) for b in range(330)]
best = max(sizes)
print(sizes[0], best, [b for b in range(330) if sizes[b] == best])
# 55 291 [71, 254]
