from collections import defaultdict
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        save = {}

        for i in range(len(nums)):
            other = target - nums[i]
            if other in save.keys():
                return [save[other], i]

            save[nums[i]] = i
        