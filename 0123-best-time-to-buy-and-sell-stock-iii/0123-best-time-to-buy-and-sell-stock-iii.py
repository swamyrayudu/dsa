class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        n = len(prices)
        dp = [[[-1 for i in range(3)] for j in range(2)] for k in range(n)]
        def f(i,buy,limit):
            if i == n:
                return 0
            if dp[i][buy][limit] != -1:
                return dp[i][buy][limit]
            take = 0
            not_take = 0
            if buy == 1 and limit < 2:
                take = -prices[i] + f(i+1,0,limit)
                not_take = f(i+1,1,limit)
            elif buy == 0 and limit < 2:
                take = prices[i] + f(i+1,1,limit+1)
                not_take = f(i+1,0,limit)
            dp[i][buy][limit] = max(take,not_take)
            return dp[i][buy][limit]
        return f(0,1,0)