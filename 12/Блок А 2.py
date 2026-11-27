def nat(a,b):
  if b == 0:
    return 1
  return a-(b * int(a/b))

print(nat(17,5))
