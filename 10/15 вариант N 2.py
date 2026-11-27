
with open("ПучкинВадим_У-263_vvod.txt", "r") as file:
    n, m = map(int, file.readline().split())

    A = []

    for i in range(n):
        row = list(map(int, file.readline().split()))
        A.append(row)

max_sum = None
max_row = -1

for i in range(n):
    odd = True
    total = 0

    for j in range(m):
        if A[i][j] % 2 == 0:
            odd = False
            break
        total += abs(A[i][j])

    if odd:
        if max_sum is None or total > max_sum:
            max_sum = total
            max_row = i

with open("ПучкинВадим_У-263_vivod.txt", "a") as file:
    if max_row == -1:
        file.write("Строк, состоящих только из нечётных элементов, нет.\n")
    else:
        file.write("Номер строки: " + str(max_row + 1) + "\n")
        file.write("Строка: " + str(A[max_row]) + "\n")
        file.write("Максимальная сумма модулей: " + str(max_sum) + "\n")
