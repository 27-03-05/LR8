# Задача 2: Минимальная сумма пути в матрице

def min_path_sum(matrix):
    m, n = len(matrix), len(matrix[0])

    # Создаём таблицу dp такого же размера
    dp = [[0] * n for _ in range(m)]
    dp[0][0] = matrix[0][0]  # Начальная точка

    # Заполняем первую строку (идём только вправо)
    for j in range(1, n):
        dp[0][j] = dp[0][j-1] + matrix[0][j]

    # Заполняем первый столбец (идём только вниз)
    for i in range(1, m):
        dp[i][0] = dp[i-1][0] + matrix[i][0]

    # Заполняем остальные ячейки
    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = min(dp[i-1][j], dp[i][j-1]) + matrix[i][j]

    return dp[m-1][n-1]

matrix = [
    [1, 3, 1],
    [1, 5, 1],
    [4, 2, 1]
]
print("Матрица:")
for row in matrix:
    print(f"  {row}")
result = min_path_sum(matrix)
print(f"Минимальная сумма пути = {result}")