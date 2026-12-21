class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if nums ==[]:
            return 0
        count = 1
        store = sorted(set(nums))
        res = []

        for i in range(1, len(store)):
            if store[i-1] == store[i]-1:
                count += 1
            else:
                res.append(count)
                count = 1
        res.append(count)
        return max(res)