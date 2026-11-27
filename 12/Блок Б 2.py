def run():
    s = int(input("Введите "))
    if s == 0:
        return 0,0
    a,b=run()
    if s >= a:
        return s,a
    elif s<a and s>b:
        return a,s
    elif s <= b:
        return a,b

print(run())
    
