class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        take = prices[0]
        sell = 0
        for i in range(1,len(prices)):
            if prices[i] > take:
                sell+=(prices[i]-prices[i-1])
            take = prices[i]
        return sell