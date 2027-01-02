import math
class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        def check(mid):
            ans = 0
            for i in range(len(piles)):
                ans+=(math.ceil(piles[i]/mid))
            return ans
        low = 1
        high = max(piles)
        while low < high:
            mid = (low+high)//2
            if check(mid) <= h:
                high = mid 
            else:
                low = mid + 1
        return high
