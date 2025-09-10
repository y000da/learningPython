def is_lists_equal(a, b):
    if (len(a) == len(b)):
        for i in range(len(a)):
            if a[i] != b[i]:
                return 0
        return 1
    else:
        return 0
    
a = [1, 2, 3]
b = [1, 2, 3, 5]

if is_lists_equal(a, b):
    print("Списки равны")
else:
    print("Нет, списки не равны")