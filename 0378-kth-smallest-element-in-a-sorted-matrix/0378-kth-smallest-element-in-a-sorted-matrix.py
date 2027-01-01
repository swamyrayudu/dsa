import heapq
class Solution:
    def kthSmallest(self, matrix: list[list[int]], k: int) -> int:
        count = 0
        row = len(matrix)
        col = len(matrix[0])
        arr = []
        for i in range(row):
            for j in range(col):
                arr.append(matrix[i][j])
        heapq.heapify(arr)
        for i in range(k-1):
            heapq.heappop(arr)
        return arr[0]