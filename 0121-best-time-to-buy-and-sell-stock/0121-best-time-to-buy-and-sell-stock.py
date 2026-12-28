class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        mini = prices[0]
        profit = 0
        for stock in prices:
            mini = min(stock,mini)
            profit = max(profit,stock-mini)
        return profit
