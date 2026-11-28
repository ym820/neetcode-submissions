class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo = {}

        def dfs(rest):
            if rest == 0:
                return 0
            if rest in memo:
                return memo[rest]
            
            res = 1e9
            for coin in coins:
                if coin <= rest:
                    res = min(res, 1+dfs(rest-coin))
            memo[rest] = res
            return res
        
        res = dfs(amount)
        return -1 if res >= 1e9 else res