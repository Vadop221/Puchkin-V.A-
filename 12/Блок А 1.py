def sf(x,n):
     if n == 0:
         return 1
     return x/n * sf(x, n-1)

print(sf(2,3))
