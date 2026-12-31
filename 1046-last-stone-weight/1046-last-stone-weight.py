import heapq
class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        stones = [-x for x in stones]
        heapq.heapify(stones)
        while len(stones) > 1:
            one = -heapq.heappop(stones)
            two = -heapq.heappop(stones)
            ans = one - two
            if ans > 0:
                heapq.heappush(stones,-ans)
        if stones:
            return -stones[0]
        else:
            return 0