from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        store = defaultdict(list)

        for x in strs:
            store["".join(sorted(x))].append(x)
        
        return [item for item in store.values()]
