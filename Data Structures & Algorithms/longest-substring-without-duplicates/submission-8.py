class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        lastIndexMap = {}
        l = 0
        res = 0

        for r in range(len(s)):
            if s[r] in lastIndexMap:
                # move it to the next element
                l = max(lastIndexMap[s[r]]+1, l)        
            lastIndexMap[s[r]] = r
            res = max(res, r - l+1)
                
        
        return max(res, len(s)-l)

