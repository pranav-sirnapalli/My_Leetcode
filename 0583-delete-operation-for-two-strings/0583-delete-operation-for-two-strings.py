class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        memo = {}

        def dp(i, j):
            if i == len(word1):
                return len(word2) - j
            if j == len(word2):
                return len(word1) - i
            if (i, j) in memo:
                return memo[i, j]
            elif word1[i] == word2[j]:
                memo[i, j] = dp(i+1, j+1)
                return memo[i, j]
            else:
                choice1 = 1 + dp(i+1, j)
                choice2 = 1 + dp(i, j+1)
                res = min(choice1, choice2)
                memo[i, j] = res
                return memo[i, j]
        return dp(0, 0)