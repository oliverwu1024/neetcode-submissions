class Solution:
    def findMin(self, nums: List[int]) -> int:
        left = 0 
        right = len(nums) - 1
        answer = nums[-1]

        while left <= right:
            middle = (left + right) // 2


            if nums[middle] > answer:
                
                left = middle + 1
            else:
                answer = nums[middle]
                right = middle - 1
                

        return answer
