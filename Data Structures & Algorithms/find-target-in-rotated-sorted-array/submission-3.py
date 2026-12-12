class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l,r = 0, len(nums) - 1

        # find the lowest element
        while l < r:
            mid = (l + r) // 2

            if nums[mid] <= nums[r]:
                r = mid
            else:
                l = mid + 1
        
        if nums[l] <= target <= nums[len(nums) - 1]:
            l = l
            r = len(nums) - 1
        else:
            r = l - 1
            l = 0
        
        while l < r:
            mid = (l +r) // 2

            if target > nums[mid]:
                l = mid + 1
            else:
                r = mid
        
        return l if nums[l] == target else -1


