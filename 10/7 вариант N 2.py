with open("ПучкинВадим_У-263_vvod.txt", "r") as file:
    n, m = map(int, file.readline().split())

    A = []

    for i in range(n):
        row = list(map(float, file.readline().split()))
        A.append(row)

diagonal = []

for i in range(n):
    diagonal.append(A[i][i])

trace = sum(diagonal)

with open("ПучкинВадим_У-263_vivod.txt", "a") as file:
    file.write("7.Полученная матрица:\n")

    if trace != 0:
        for i in range(n):
            if (i + 1) % 2 == 0:
                for j in range(n):
                    A[i][j] = A[i][j] / trace

        for row in A:
            file.write(" ".join(map(str, row)) + "\n")
    else:
        file.write("След равен нулю, деление невозможно.\n")
