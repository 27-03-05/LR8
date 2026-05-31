# Задача 3: Размен монетами

def coin_change(coins, S):
    # Изначально считаем, что для всех сумм нужно бесконечно много монет
    dp = [float('inf')] * (S + 1)
    dp[0] = 0  # Для суммы 0 нужно 0 монет

    for s in range(1, S + 1):
        for coin in coins:
            if coin <= s:  # Монета не больше текущей суммы
                dp[s] = min(dp[s], dp[s - coin] + 1)

    # Если осталось inf — значит размен невозможен
    return dp[S] if dp[S] != float('inf') else -1


coins = [1, 3, 4]  # Номиналы монет
S = 6  # Сумма для размена (меняй это значение)
result = coin_change(coins, S)
print(f"Монеты: {coins}")
print(f"Сумма для размена: {S}")
print(f"Минимальное количество монет = {result}")