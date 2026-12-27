from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need = Counter(t)
        count = Counter()
        have = 0                      # 有幾種字母已經買夠
        left = 0
        best_len = len(s) + 1         # 先設一個不可能的長度
        best_start = 0

        for right in range(len(s)):
            c = s[right]
            count[c] += 1
            if count[c] == need[c]:   # 剛好買夠這一種
                have += 1

            while have == len(need):  # 每一種都買夠了
                if right - left + 1 < best_len:
                    best_len = right - left + 1
                    best_start = left

                d = s[left]
                if count[d] == need[d]:   # 剛好夠，再丟就缺了
                    have -= 1
                count[d] -= 1
                left = left + 1

        if best_len == len(s) + 1:    # 從來沒買齊過
            return ""
        return s[best_start:best_start + best_len]