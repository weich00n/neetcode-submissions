class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        l = 1
        r = int(1e9)

        def fun(k):
            res = 0
            for pile in piles:
                res += math.ceil(float(pile)/k)
            
            return res
        
        while l < r:
            mid = (l+r) // 2

            if fun(mid) > h:
                l = mid + 1
            else:
                r = mid
        
        return l


