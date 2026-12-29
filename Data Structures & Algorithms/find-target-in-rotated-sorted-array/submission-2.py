
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        last = nums[-1]
        right = len(nums) - 1
        left = 0
        cut = right

        while left <= right:
            middle = (left + right) // 2
            
            if nums[middle] > last:
                left = middle + 1
            else:
                cut = middle
                right = middle - 1

        if target > last:   
            left = 0
            right = cut - 1
        else:
            left = cut
            right = len(nums) - 1
            
        while left <= right:
            middle = (left + right) // 2

            if nums[middle] == target:
                return middle
            elif nums[middle] > target:
                right = middle - 1
            else:
                left = middle + 1
        
        return -1
        
