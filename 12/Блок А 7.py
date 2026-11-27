def numbers(a, b):
    print(a, end=" ")

    if a == b:
        return

    if a < b:
        numbers(a + 1, b)
    else:
        numbers(a - 1, b)


numbers(3, 7)
