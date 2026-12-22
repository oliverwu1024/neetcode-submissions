class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        numbers = sorted(set(nums))
        count = 1
        store =[]
        for i in range(1, len(numbers)):
            if numbers[i-1] != numbers[i]-1:
                store.append(count)
                count = 1
            else:
                count +=1

        store.append(count)
        return max(store)