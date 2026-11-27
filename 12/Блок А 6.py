def sim(n, d=2):
    if d == n:
        return "YES"

    if n % d == 0:
        return "NO"

    return sim(n, d + 1)

print(sim(11))
