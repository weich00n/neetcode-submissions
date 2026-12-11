class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l = 0
        r = len(matrix) - 1

        while l <= r:
            mid = (l + r) // 2
            # if target > last element of midd
            if target > matrix[mid][-1]:
                l = mid + 1
            # if target < first element of mid
            elif target < matrix[mid][0]:
                r = mid - 1
            else:
                break
        
        if not (l <= r):
            return False
        
        row = (l+r)//2

        l = 0
        r = len(matrix[0]) - 1

        while l < r:
            m = (l + r) // 2
            if matrix[row][m] < target:
                l = m + 1
            else:
                r = m
        
        return True if matrix[row][l] == target else False