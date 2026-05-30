# THIS IS IMPLEMENTATION OF THE COIN CHANGE PROBLEM USING DYNAMIC PROGRAMMING
# Time Complexity: O(n*m) where n is the amount and m is the number of coins
# Space Complexity: O(n*m)

def coin_change(coins, amount):
    n = len(coins)
    dp = [[float('inf')] * (amount + 1) for _ in range(n + 1)]

    # Base case
    for i in range(n + 1):
        dp[i][0] = 0

    for i in range(1, n + 1):
        for j in range(1, amount + 1):

            # Don't take the coin
            dp[i][j] = dp[i - 1][j]

            # Take the coin
            if j >= coins[i - 1]:
                dp[i][j] = min(
                    dp[i][j],
                    dp[i][j - coins[i - 1]] + 1
                )

    # If impossible to form amount
    if dp[n][amount] == float('inf'):
        return -1

    # Form the amount
    result = []
    i, j = n, amount
    while i > 0 and j > 0:
        if dp[i][j] == dp[i - 1][j]:
            i -= 1
        else:
            result.append(coins[i - 1])
            j -= coins[i - 1]

    return dp[n][amount] , result[::-1]


if __name__ == "__main__":
    coins = [1, 5, 6, 8]
    amount = 11

    min_coins, used_coins = coin_change(coins, amount)
    print("Minimum number of coins required is", min_coins)
    print("Coins used are", used_coins)

