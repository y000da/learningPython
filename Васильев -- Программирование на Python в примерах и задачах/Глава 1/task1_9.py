def second_max(nums):
    maxpos = nums.index(max(nums))
    return max(nums[:maxpos:])

nums = [1, 5, 4, 7, 8]

print("Второе максимальное число списка:", second_max(nums))
