

# 📘 DP Coin Change

This module demonstrates the use of **Dynamic Programming (DP)** to solve the classic **Coin Change Problem**, which is a foundational example of optimization in algorithm design.

---

## 🧮 Problem

Given:

* A list of coin denominations
* A target amount

Find:

* The **minimum number of coins** required to make the target amount
* One valid combination of coins that achieves this optimal solution

---

## 🧠 Key Idea (Dynamic Programming)

The problem exhibits:

* **Optimal substructure** → optimal solution depends on smaller subproblems
* **Overlapping subproblems** → same subproblems are solved multiple times

DP avoids recomputation by storing intermediate results in a table.

---

## 📊 DP State Definition

Let:

* `dp[i][j]` = minimum number of coins needed using first `i` coins to form amount `j`

---

## 🔁 Transition

For each coin:

* Either take it (if possible)
* Or skip it

[
dp[i][j] = \min(dp[i-1][j], 1 + dp[i][j - coin_i])
]

---

## 📌 Pseudocode

```text id="v8q2pp"
COIN-CHANGE(coins, amount):

    create dp table of size (n+1) × (amount+1)

    initialize:
        dp[0][0] = 0
        dp[0][j] = ∞ for j > 0

    for i from 1 to n:
        for j from 0 to amount:

            if coin[i] > j:
                dp[i][j] = dp[i-1][j]
            else:
                dp[i][j] = min(
                    dp[i-1][j],
                    1 + dp[i][j - coin[i]]
                )

    return dp[n][amount]
```

---

## 🔄 Solution Reconstruction

To reconstruct the actual coins used:

1. Start from `dp[n][amount]`
2. Move backwards in the table
3. Check whether the current coin was used
4. Subtract its value and continue

---

## 🧠 Complexity

* Time Complexity: **O(n × amount)**
* Space Complexity: **O(n × amount)**

---

## 🔬 Notes

* This is a classical introduction to **Dynamic Programming optimization problems**
* Demonstrates:

  * Tabulation (bottom-up DP)
  * Decision tracking
  * Backtracking reconstruction
* Commonly extended to:

  * Unbounded knapsack
  * Minimum cost partitioning
  * Change-making problems in economics and computing

---
