# Задача 4: Наибольшая строго возрастающая подпоследовательность 

def length_of_lis(nums):
    if not nums:
        return 0

    n = len(nums)
    dp = [1] * n  # Каждый элемент сам по себе — подпоследовательность длины 1

    for i in range(1, n):
        for j in range(i):
            if nums[j] < nums[i]:  # Строгое возрастание
                dp[i] = max(dp[i], dp[j] + 1)

    return max(dp)


nums = [10, 9, 2, 5, 3, 7, 101, 18]  # Меняй этот массив
result = length_of_lis(nums)
print(f"Массив: {nums}")
print(f"Длина наибольшей строго возрастающей подпоследовательности = {result}")