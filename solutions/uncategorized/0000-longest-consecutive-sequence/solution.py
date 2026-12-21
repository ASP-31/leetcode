# Longest Consecutive Sequence
# Problem: https://leetcode.com/problems/longest-consecutive-sequence/
# Difficulty: Medium
# Language: python3

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set=set(nums)
        longest_streak=0
        for num in num_set:
            if num-1 not in num_set: #start of sequence
                streak=1
                current=num
                while current+1 in num_set:
                    current+=1
                    streak+=1
                longest_streak=max(longest_streak,streak)
        return longest_streak

