class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        n = len(prices)
        dp = [[-1 for i in range(2)] for j in range(n)]
        def f(i,buy):
            if i == n:
                return 0
            if dp[i][buy] != -1:
                return dp[i][buy]
            take = 0
            not_take = 0
            if buy == 1:
                take = -prices[i] + f(i+1,0)
                not_take = f(i+1,1)
            else:
                take = prices[i] + f(i+1,1)
                not_take = f(i+1,0)
            dp[i][buy] = max(take,not_take)
            return dp[i][buy]
        return f(0,1)