def permutations(items):
    pool = tuple(items)
    n = len(pool)

    indices = list(range(n))
    cycles = list(range(n, 0, -1))

    yield tuple(pool[i] for i in indices)

    while n:
        for i in reversed(range(n)):
            cycles[i] -= 1

            if cycles[i] == 0:
                indices[i:] = indices[i + 1:] + indices[i:i + 1]
                cycles[i] = n - i

            else:
                j = cycles[i]
                indices[i], indices[-j] = indices[-j], indices[i]

                yield tuple(pool[k] for k in indices)
                break
        else:
            return
            
def perm_alone(permutable):
    items = list(permutable)
    tagged = list(enumerate(items))

    valid = [
        p for p in permutations(tagged)
        if all(
            p[i][1] != p[i + 1][1]
            for i in range(len(p) - 1)
        )
    ]
    return len(valid)

print(perm_alone("abc"))
