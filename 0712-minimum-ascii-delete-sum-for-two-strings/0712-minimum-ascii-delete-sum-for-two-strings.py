class Solution:
    def minimumDeleteSum(self, s1: str, s2: str) -> int:
        memo = {}

        def dp(i, j):
            if i == len(s1):
                cost = 0
                for val in range(j, len(s2)):
                    cost += ord(s2[val])
                return cost
            
            if j == len(s2):
                cost = 0
                for val in range(i, len(s1)):
                    cost += ord(s1[val])
                return cost
            
            elif (i, j) in memo:
                return memo[i, j]
            
            elif s1[i] == s2[j]:
                res = dp(i+1, j+1)
                memo[i, j] = res
                return memo[i, j]
            
            else:
                choice1 = ord(s1[i]) + dp(i+1, j)
                choice2 = ord(s2[j]) + dp(i, j+1)
                res = min(choice1, choice2)
                memo[i, j] = res
                return memo[i, j]

        return dp(0, 0)