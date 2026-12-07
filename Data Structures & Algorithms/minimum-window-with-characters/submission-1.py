class Solution:

    

    def minWindow(self, s: str, t: str) -> str:
        sMap = defaultdict(int)
        tMap = defaultdict(int)
        
        m = len(s)
        n = len(t)

        if n > m:
            return ""
        
        for i in range(n):
            tMap[t[i]] += 1
    
        l = 0
        minLen = m+1;
        res = [-1,-1]
        have = 0
        need = len(tMap)

        for r in range(m):
            sMap[s[r]] += 1

            if s[r] in tMap and sMap[s[r]] == tMap[s[r]]:
                have += 1
            
            while have == need:
                if r-l+1 < minLen:
                    res = [l,r]
                    minLen = r-l+1
                
                sMap[s[l]] -= 1
                if s[l] in tMap and sMap[s[l]] < tMap[s[l]]:
                    have -= 1
                l += 1

        return "" if minLen == m+1 else s[res[0]: res[1]+1]
