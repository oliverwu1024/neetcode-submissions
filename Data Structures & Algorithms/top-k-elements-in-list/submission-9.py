from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        store = Counter(nums)

        result = sorted(store, key = store.get, reverse = True)

        return result[:k]
