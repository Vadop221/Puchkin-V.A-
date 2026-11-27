with open("ПучкинВадим_У-263_vvod.txt", "r") as file:
    n, m = map(int, file.readline().split())

    D = []

    for i in range(n):
        row = list(map(int, file.readline().split()))
        D.append(row)

k = 2

for i in range(m):
    for j in range(m - 1 - i):
        if D[k - 1][j] > D[k - 1][j + 1]:
            for r in range(n):
                D[r][j], D[r][j + 1] = D[r][j + 1], D[r][j]

with open("ПучкинВадим_У-263_vivod.txt", "a") as file:
    file.write("10. Полученная матрица:\n")

    for row in D:
        file.write(" ".join(map(str, row)) + "\n")
