# Find Median from Data Stream
# Problem: https://leetcode.com/problems/find-median-from-data-stream/
# Difficulty: Hard
# Language: python3

class MedianFinder:

    def __init__(self):
        self.nums = []
        
        

    def addNum(self, num: int) -> None:
        self.nums.append(num)
        self.nums.sort()

    def findMedian(self) -> float:
        n = len(self.nums)

        if n == 0:
           return None

        if n % 2 == 1:
           return self.nums[n // 2]
        else:
            mid = n // 2
            return (self.nums[mid - 1] + self.nums[mid]) / 2
        


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()