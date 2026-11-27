with open("ПучкинВадим_У-263_vvod.txt","r") as file:
    n, m = map(int, file.readline().split())

    A = []

    for i in range(n):
        row = list(map(int, file.readline().split()))
        A.append(row)


max_element = A[0][0]
min_element = A[0][0]

max_i = 0
max_j = 0
min_i = 0
min_j = 0

for i in range(n):
    for j in range(m):
        if A[i][j] > max_element:
            max_element = A[i][j]
            max_i = i
            max_j = j

        if A[i][j] < min_element:
            min_element = A[i][j]
            min_i = i
            min_j = j

A[max_i][max_j], A[min_i][min_j] = A[min_i][min_j], A[max_i][max_j]

with open("ПучкинВадим_У-263_vivod.txt","a") as file:
    file.write("13.Полученная матрица:\n")
    
    for row in A:
        file.write(" ".join(map(str,row)) + "\n" )
