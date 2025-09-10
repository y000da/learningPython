current_year = int(input("Введите текущий год:"))
year_of_birth = int(input("Введите год своего рождения:"))

old = current_year - year_of_birth
print("Вам", old, end=' ')
if str(old)[-1] == 1:
    print("год")
elif str(old)[-1] == 2 or 3 or 4:
    print("года")
elif str(old)[-1] == 5 or 6 or 7 or 8 or 9 or 0:
    print("лет")