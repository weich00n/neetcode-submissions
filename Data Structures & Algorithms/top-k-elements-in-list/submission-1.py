class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #bucket sorting
        # i assume you create a bucket each
        n = len(nums)
        count = {}
        freq = [[] for i in range(n + 1)]
        for num in nums:
            count[num] = 1 + count.get(num, 0)
        
        for num, val in count.items():
            freq[val].append(num)
        
        res = []

        for i in range(len(freq) - 1, 0, -1):
            for num in freq[i]:
                res.append(num)
                if len(res) == k:
                    return res
