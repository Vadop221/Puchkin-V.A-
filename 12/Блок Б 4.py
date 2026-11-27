def prost(n, d):
    if d * d > n:
        return True

    if n % d == 0:
        return False

    return prost(n, d + 1)


n = int(input())

if prost(n, 2):
    print("YES")
else:
    print("NO")
