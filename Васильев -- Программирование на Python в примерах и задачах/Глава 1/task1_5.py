size = int(input("Введите длину списка:"))
list2 = [5 * k + 3 for k in range(size)]
print("Сформированный список:", list2)
print("Список в обратном порядке:", list(reversed(list2)))