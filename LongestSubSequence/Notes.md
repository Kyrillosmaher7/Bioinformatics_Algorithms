

# 📘 Longest Common Subsequence (LCS)

This module implements the **Longest Common Subsequence (LCS)** problem using **Dynamic Programming (DP)**.
It is a fundamental algorithm in string processing and bioinformatics, widely used for sequence alignment and similarity measurement.

---

## 🧬 Problem

Given two strings:

* `X` of length `m`
* `Y` of length `n`

Find:

* The **length** of the longest subsequence that appears in both strings
* One valid **longest common subsequence**

### Important Definition

A subsequence is formed by deleting characters without changing the order of remaining characters.

---

## 🧠 Key Idea (Dynamic Programming)

The problem has:

* **Optimal substructure** → solution depends on smaller prefixes
* **Overlapping subproblems** → repeated comparisons of substrings

We build a DP table that stores solutions for all prefix pairs.

---

## 📊 DP State Definition

Let:

* `dp[i][j]` = length of LCS between `X[0..i-1]` and `Y[0..j-1]`

---

## 🔁 Recurrence Relation

If characters match:

[
dp[i][j] = 1 + dp[i-1][j-1]
]

If they do not match:

[
dp[i][j] = \max(dp[i-1][j], dp[i][j-1])
]

---

## 📌 Pseudocode

```text id="lcs001"
LCS(X, Y):

    m = length(X)
    n = length(Y)

    create dp table (m+1) × (n+1)

    for i from 0 to m:
        dp[i][0] = 0

    for j from 0 to n:
        dp[0][j] = 0

    for i from 1 to m:
        for j from 1 to n:

            if X[i-1] == Y[j-1]:
                dp[i][j] = 1 + dp[i-1][j-1]
            else:
                dp[i][j] = max(
                    dp[i-1][j],
                    dp[i][j-1]
                )

    return dp[m][n]
```

---

## 🔄 Sequence Reconstruction

To reconstruct the LCS:

1. Start from `dp[m][n]`
2. If characters match → add to result and move diagonally
3. Otherwise move in the direction of the larger value
4. Reverse the result at the end
---

## 🧠 Complexity

* Time Complexity: **O(m × n)**
* Space Complexity: **O(m × n)**

---

## 🔬 Applications

The LCS algorithm is widely used in:

* 🧬 Bioinformatics (DNA / protein sequence alignment)
* 📝 Text comparison tools (diff utilities)
* 🔍 Plagiarism detection
* 📊 Data comparison and version control systems (e.g., Git diff)

---

## 📌 Notes

* LCS is a **classic example of 2D Dynamic Programming**
* Demonstrates:

  * Table filling (tabulation)
  * Backtracking reconstruction
  * String alignment intuition
* Forms the basis of more advanced alignment algorithms (Needleman–Wunsch, Smith–Waterman)

---
