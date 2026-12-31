import heapq
class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        heapq._heapify_max(nums)
        for i in range(k-1):
            heapq._heappop_max(nums)
        return nums[0]