class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        if len(nums) <= 1:
            return nums
            
        counter = []
        s = set(nums)
        for i in s:
            counter.append([nums.count(i), i])
        
        counter.sort(reverse=True)
        result = []
        
        for i in range(k):
            result.append(counter[i][1])

        return result
