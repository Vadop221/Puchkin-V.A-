def rev(n):
    if n < 10:
        print(n, end=" ")
        return

    print(n % 10, end=" ")
    rev(n // 10)


rev(123)
