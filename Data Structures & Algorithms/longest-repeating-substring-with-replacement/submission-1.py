class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        #window size <= k + count
        count = [0] * 26
        res = 0
        l = 0
        maxf = 0;
        for r in range(len(s)):
            c = s[r]
            idx = ord(c) - ord('A')
            count[idx] += 1
            maxf = max(maxf, count[idx])

            while (r - l + 1) > k + maxf:
                count[ord(s[l]) - ord('A')] -= 1
                l += 1
            
            res = max(res, r - l + 1)
        
        return res
