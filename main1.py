from operations1 import add, sub, mul, div

while True:
    print("1: + | 2: - | 3: * | 4: / | 0: Выход")
    choice = input("Выберите операцию: ")
    if choice == '0': break
    try:
        x, y = map(float, input("Введите два числа: ").split())
        ops = {'1': add, '2': sub, '3': mul, '4': div}
        print("Результат:", ops[choice](x, y))
    except Exception as e:
        print("Ошибка:", e)