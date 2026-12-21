from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        store = Counter(nums)
        res = sorted(store, key = store.get, reverse = True)

        return res[:k]
        