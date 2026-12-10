class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        
        q = deque()
        res = []
        l = r = 0
        
        while r < len(nums):
            #remove all elements smaller than the current element, remove all if it is the biggest..
            while q and nums[q[-1]] < nums[r]:
                q.pop()

            # add the element
            q.append(r)

            # remove outside of window 
            if l > q[0]:
                q.popleft()
            
            # append if r >= k-1, window is full
            if r >= k-1:
                res.append(nums[q[0]])
                l += 1
            r += 1
        return res