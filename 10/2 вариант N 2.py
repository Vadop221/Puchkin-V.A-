with open("ПучкинВадим_У-263_vvod.txt","r") as file:
    n, m = map(int,file.readline().split())

    A = []

    for i in range(n):
        row = list(map(int, file.readline().split()))
        A.append(row)


for i in range(n):
    A[i][0], A[i][-1] = A[i][-1], A[i][0]

with open("ПучкинВадим_У-263_vivod.txt","a") as file:
    file.write("2.Полученная матрица:\n")
    
    for row in A:
        file.write(" ".join(map(str,row)) + "\n")
    
