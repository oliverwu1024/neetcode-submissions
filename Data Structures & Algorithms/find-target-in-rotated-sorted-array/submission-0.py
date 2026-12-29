class Solution:
    def search(self, nums: List[int], target: int) -> int:
        if target not in nums:
            return -1
        return nums.index(target)
        left = 0
        right = len(nums) - 1
        
        while left <= right:
            middle = (left+right)//2
            break

