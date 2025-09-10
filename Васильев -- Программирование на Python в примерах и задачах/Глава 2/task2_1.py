try:
    num = list(str(input("Введите целое число:")))
    nums_list = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]

    for i in range(len(num)):
        nums_list[int(num[i])] += 1
    print("Цифры\tКоличество")
    for i in range(10):
            print(i, "\t", nums_list[i])
except ValueError:
    print("Нужно ввести ЦЕЛОЕ число!")
except:
    print("Непредвиденная ошибка")