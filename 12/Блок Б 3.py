def run():
    s = int(input("Введите: "))
    if s == 0:
        return
    print(s)
    skip()
    
def skip():
    s = int(input("Введите: "))
    if s == 0:
        return
    run()
run()
