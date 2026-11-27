with open("ПучкинВадим_У-263_vvod.txt","r") as file:
    n, m = map(int, file.readline().split())

    A = []

    for i in range(n):
        row = list(map(int, file.readline().split()))
        A.append(row)


B = []

for i in range(m):
    row = []

    for j in range(n):
        row.append(A[j][i])

    B.append(row)

with open("ПучкинВадим_У-263_vivod.txt","a") as file:
    file.write("8.Полученная матрица:\n")
    
    for row in B:
        file.write(" ".join(map(str,row)) + "\n" )

