def list2int(list_of_int):
    str_int = ""
    for i in range(len(list_of_int)):
        str_int += str(list_of_int[i])
    return int(str_int)

a = [1, 2, 3]
print("Исходный список:", a)
a = list2int(a)
print("Преобразованное число:", a, "типа ", type(a))