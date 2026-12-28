from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need = Counter(t)           # 清單：每種字母要幾個
        count = Counter()           # 購物車：每種字母有幾個
        have = 0                    # 清單上打了幾個勾
        left = 0
        best_start = 0              # 最短那段從哪裡開始
        best_len = len(s) + 1       # 最短長度，先設一個不可能的大數字

        for right in range(len(s)):
            # ① 右邊的字母放進車裡
            c = s[right]
            count[c] += 1
            if count[c] == need[c]:       # 這種剛好買夠 → 打勾
                have += 1

            # ② 全部打勾 = 買齊了，開始縮
            while have == len(need):
                # ③ 比紀錄短，就更新紀錄
                if right - left + 1 < best_len:
                    best_len = right - left + 1
                    best_start = left

                # ④ 把左邊的字母丟掉
                d = s[left]
                if count[d] == need[d]:   # 剛好夠，丟了就缺 → 取消勾
                    have -= 1
                count[d] -= 1
                left = left + 1

        # ⑤ 回傳答案
        if best_len == len(s) + 1:        # 紀錄沒動過 = 從來沒買齊
            return ""
        return s[best_start:best_start + best_len]