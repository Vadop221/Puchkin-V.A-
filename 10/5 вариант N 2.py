with open("ПучкинВадим_У-263_vvod.txt","r") as file:
    n, m = map(int, file.readline().split())

    A = []

    for i in range(n):
        row = list(map(int, file.readline().split()))
        A.append(row)

for i in range(n):
    min_index = A[i].index(min(A[i]))

    if A[i][min_index] % 2 == 0:
        A[i][min_index] = 0
    else:
        A[i][min_index] = 1

with open("ПучкинВадим_У-263_vivod.txt","a") as file:
    file.write("5.Полученная матрица:\n")
    
    for row in A:
        file.write(" ".join(map(str,row)) + "\n" )

