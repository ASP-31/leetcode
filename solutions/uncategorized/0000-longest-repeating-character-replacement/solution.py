# Longest Subsequence Repeated k Times
# Problem: https://leetcode.com/problems/longest-repeating-character-replacement/
# Difficulty: Medium
# Language: python3

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        longest=0
        l=0
        counts=[0]*26
        for r in range(len(s)):
            
            counts[ord(s[r])-65]+=1
            #window_size-max(counts) is the number of alphabets to be replaced
            while (r-l+1-max(counts)>k): #invalid
                counts[ord(s[l])- 65]-=1 
                l+=1#move the left end by 1
            #valid
            longest=max(longest,r-l+1)
        return longest

