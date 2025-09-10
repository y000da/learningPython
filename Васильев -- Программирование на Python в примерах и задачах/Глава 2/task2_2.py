num = int(input("Введите целое число:"))
print("Введенное число:", num)
num = list(str(num))

print("Измененное число:", end=" ")
for i in range(len(num)):
    if num[i] == '0':
        num[i] = '9'
    elif num[i]== '1':
        num[i] = '8'
    elif num[i] == '2':
        num[i] = '7'
    elif num[i] == '3':
        num[i] = '6'
    elif num[i] == '4':
        num[i] = '5'
    elif num[i] == '5':
        num[i] = '4'
    elif num[i] == '6':
        num[i] = '3'
    elif num[i] == '7':
        num[i] = '2'
    elif num[i] == '8':
        num[i] = '1'
    elif num[i] == '9':
        num[i] = '0'
    print(num[i], end="")
print()
