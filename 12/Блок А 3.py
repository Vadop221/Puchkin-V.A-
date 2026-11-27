def revers(a):
    if a < 10:
        return a
    return int(str(a%10) + str(revers(a//10)))

print(revers(12345))
