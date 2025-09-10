nums = input("Введите список чисел, которые " \
"надо исключить из суммы натуральных чисел:").split()

print(len(nums))
limit = int(input("Введите верхнюю границу суммы:"))

result = 0
k = 0
for i in range(limit+1):
    if k < len(nums) and int(nums[k]) == i:
        k += 1
        continue
    result += i

print("Сумма:", result)