with open("ПучкинВадим_У-263_vvod.txt","r") as file:
    n, m = map(int,file.readline().split())

    A = []

    for i in range(n):
        row = list(map(int, file.readline().split()))
        A.append(row)

max_element = A[0][0]
max_i = 0
max_j = 0

for i in range(n):
    for j in range(m):
        if A[i][j] > max_element:
            max_element = A[i][j]
            max_i = i
            max_j = j

A[0], A[max_i] = A[max_i], A[0]

for i in range(n):
    A[i][0], A[i][max_j] = A[i][max_j], A[i][0]

with open("ПучкинВадим_У-263_vivod.txt","a") as file:
    file.write("3.Полученная матрица:\n")
    
    for row in A:
        file.write(" ".join(map(str,row)) + "\n")
