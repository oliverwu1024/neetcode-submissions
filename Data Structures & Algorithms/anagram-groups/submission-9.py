from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        store = defaultdict(list)

        for s in strs:
            store["".join(sorted(s))].append(s)
        
        return [x for x in store.values()]
        