with open("ПучкинВадим_У-263_vvod.txt","r") as file:
    n, m = map(int, file.readline().split())
    
    B = []

    for i in range(n):
        row = list(map(int, file.readline().split()))
        B.append(row)

for i in range(n):
    max_index = B[i].index(max(B[i]))
    min_index = B[i].index(min(B[i]))

    B[i][0], B[i][max_index] = B[i][max_index], B[i][0]

    min_index = B[i].index(min(B[i]))
    B[i][-1], B[i][min_index] = B[i][min_index], B[i][-1]

with open("ПучкинВадим_У-263_vivod.txt","a") as file:
    file.write("1.Полученная матрица:\n")
    
    for row in B:
        file.write(" ".join(map(str,row)) + "\n" )
