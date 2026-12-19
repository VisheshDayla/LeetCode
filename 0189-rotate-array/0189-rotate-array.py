from collections import deque
class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        d = deque(nums)
        for i in range(k) :
            e = d.pop()
            d.appendleft(e)

        nums[:] = d