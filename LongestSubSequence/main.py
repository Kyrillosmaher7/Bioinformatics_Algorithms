# THIS IS IMPLEMENTATION OF THE LONGEST COMMON SUBSEQUENCE PROBLEM USING DYNAMIC PROGRAMMING
# Time Complexity: O(m*n) where m and n are the lengths of the two strings
# Space Complexity: O(m*n) where m and n are the lengths of the two strings

def longest_common_subsequence(str1, str2):
    n = len(str1)
    m = len(str2)

    dp = [[0] * (m + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if str1[i - 1] == str2[j - 1]:
                dp[i][j] = 1 + dp[i - 1][j - 1]
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    # backtracking to build LCS string
    i, j = n, m
    lcs = []

    while i > 0 and j > 0:
        if str1[i - 1] == str2[j - 1]:
            lcs.append(str1[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] > dp[i][j - 1]:
            i -= 1
        else:
            j -= 1

    lcs.reverse()

    return dp[n][m], "".join(lcs)

if __name__ == "__main__":
    str1 = "AGGTAB"
    str2 = "GXTXAYB"
    length, subseq = longest_common_subsequence(str1, str2)
    print("Length of LCS is ", length)
    print("LCS is ", subseq)
