# Задача 5: Задача о рюкзаке 0/1

def knapsack_01(weights, values, W):
    n = len(weights)

    # Таблица dp: (n+1) строк × (W+1) столбцов
    dp = [[0] * (W + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(W + 1):
            # Вариант 1: не берём i-й предмет
            dp[i][w] = dp[i-1][w]

            # Вариант 2: берём i-й предмет, если влезает по весу
            if weights[i-1] <= w:
                dp[i][w] = max(dp[i][w], dp[i-1][w - weights[i-1]] + values[i-1])

    # Восстановление: какие предметы выбраны
    selected = []
    w = W
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i-1][w]:  # Значение изменилось — значит предмет взят
            selected.append(i - 1)
            w -= weights[i-1]

    selected.reverse()
    return dp[n][W], selected


weights = [2, 3, 4, 5]   # Веса предметов
values = [3, 4, 5, 6]    # Их ценности
W = 8                    # Вместимость рюкзака
max_value, selected = knapsack_01(weights, values, W)
print(f"Веса предметов: {weights}")
print(f"Ценности предметов: {values}")
print(f"Вместимость рюкзака: {W}")
print(f"Максимальная ценность: {max_value}")
print(f"Выбранные предметы (индексы): {selected}")
print(f"Суммарный вес выбранных: {sum(weights[i] for i in selected)}")
print(f"Суммарная ценность выбранных: {sum(values[i] for i in selected)}")