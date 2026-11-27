with open("ПучкинВадим_У-263_vvod.txt","r") as file:
    n, m = map(int, file.readline().split())

    A = []

    for i in range(n):
        row = list(map(float, file.readline().split()))
        A.append(row)


for i in range(n - 1):
    for j in range(m):
        A[i][j] = A[i][j] - A[n - 1][j]

with open("ПучкинВадим_У-263_vivod.txt","a") as file:
    file.write("12.Полученная матрица:\n")
    
    for row in A:
        file.write(" ".join(map(str,row)) + "\n" )

