class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        n = len(prices)
        dp = [[-1 for i in range(2)] for j in range(n)]
        def fun(sell,buy):
            if sell == n:
                return 0
            if dp[sell][buy] != -1:
                return dp[sell][buy]
            if buy:
                take = -prices[sell] + fun(sell+1,0)
                not_take = fun(sell+1,1)
                dp[sell][buy] = max(take,not_take)
                return dp[sell][buy]
            else:
                take = prices[sell]
                not_take = fun(sell+1,0)
                dp[sell][buy] = max(take,not_take)
                return dp[sell][buy]

        return fun(0,1)