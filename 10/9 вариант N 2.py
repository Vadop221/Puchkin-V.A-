with open("ПучкинВадим_У-263_vvod.txt","r") as file:
    n, m = map(int, file.readline().split())

    A = []

    for i in range(n):
        row = list(map(int, file.readline().split()))
        A.append(row)


max_element = abs(A[0][0])
max_i = 0
max_j = 0

for i in range(n):
    for j in range(n):
        if abs(A[i][j]) > max_element:
            max_element = abs(A[i][j])
            max_i = i
            max_j = j

B = []

for i in range(n):
    if i != max_i:
        row = []

        for j in range(n):
            if j != max_j:
                row.append(A[i][j])

        B.append(row)


with open("ПучкинВадим_У-263_vivod.txt","a") as file:
    file.write("9.Полученная матрица:\n")
    
    for row in B:
        file.write(" ".join(map(str,row)) + "\n" )
