def run():
    s = int(input("Введите "))
    if s == 0:
        return 0
    a=run()
    if s>a:
        return s
    else:
        return a
print(run())
    
