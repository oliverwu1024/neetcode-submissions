import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        right = max(piles)
        answer = 1

        while left <= right:
            middle = (left + right) // 2

            hours = 0
            for i in piles:
                hours += math.ceil(i/middle)
            
            if hours > h:
                left = middle +1
            else:
                answer = middle
                right = middle -1
        return answer


