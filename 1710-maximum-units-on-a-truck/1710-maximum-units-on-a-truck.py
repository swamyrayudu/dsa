class Solution:
    def maximumUnits(self, boxTypes: list[list[int]], truckSize: int) -> int:
        boxTypes.sort(key=lambda x :x[1],reverse=True)
        count = 0
        units = 0
        m = len(boxTypes)
        for i in range(m):
            count+=boxTypes[i][0]   
            if boxTypes[i][0] <= truckSize and count <= truckSize:
                units +=(boxTypes[i][0] * boxTypes[i][1])
            else:
                ans = count - truckSize
                units += ((boxTypes[i][0]-ans)*boxTypes[i][1])
                break
        return units