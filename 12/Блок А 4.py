def natur(n):
    if n < 10:
        return n
    return n%10 + natur(n//10)

print(natur(235))
