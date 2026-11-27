with open("ПучкинВадим_У-263_vvod.txt","r") as file:
    n, m = map(int, file.readline().split())

    A = []

    for i in range(n):
        row = list(map(float, file.readline().split()))
        A.append(row)


max_element = A[0][0]
max_i = 0
max_j = 0

for i in range(n):
    if A[i][i] > max_element:
        max_element = A[i][i]
        max_i = i
        max_j = i

    if A[i][n - 1 - i] > max_element:
        max_element = A[i][n - 1 - i]
        max_i = i
        max_j = n - 1 - i

center = n // 2

A[max_i][max_j], A[center][center] = A[center][center], A[max_i][max_j]

with open("ПучкинВадим_У-263_vivod.txt","a") as file:
    file.write("6.Полученная матрица:\n")
    
    for row in A:
        file.write(" ".join(map(str,row)) + "\n" )
