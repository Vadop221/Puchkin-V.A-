with open("ПучкинВадим_У-263_vvod.txt", "r") as file:
    n, m = map(int, file.readline().split())

    A = []

    for i in range(n):
        row = list(map(int, file.readline().split()))
        A.append(row)

# Замена элементов
for i in range(n):
    for j in range(n):
        if A[i][j] < 0:
            A[i][j] = 0
        elif A[i][j] > 0:
            A[i][j] = 1

# Запись нижней треугольной матрицы
with open("ПучкинВадим_У-263_vivod.txt", "a") as file:
    file.write("4. Полученная нижняя треугольная матрица:\n")

    for i in range(n):
        for j in range(n):
            if i >= j:
                file.write(str(A[i][j]) + " ")
            else:
                file.write("  ")
        file.write("\n")
