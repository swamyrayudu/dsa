class Solution:
    def maxProfit(self, prices: list[int], fee: int) -> int:
        n = len(prices)
        dp = [[0 for i in range(2)] for j in range(n+1)]
        for i in range(n-1,-1,-1):
            for buy in range(2):
                take = 0
                not_take = 0
                if buy == 1:
                    take = -prices[i] + dp[i+1][0]
                    not_take = dp[i+1][1]
                else:
                    take = prices[i] - fee + dp[i+1][1]
                    not_take = dp[i+1][0]
                dp[i][buy] = max(take,not_take)
        return dp[0][1]
        # def f(i,buy):
        #     if i == n:
        #         return 0
        #     take = 0 
        #     not_take = 0
        #     if buy == 1:
        #         take = -prices[i] + f(i+1,0)
        #         not_take = f(i+1,1)
        #     else:
        #         take = prices[i] - fee + f(i+1,1)
        #         not_take = f(i+1,0)
        #     return max(take,not_take)
        
        # return f(0,1)