class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for item in matrix:
            if item[-1] < target:
                continue
            if item[0] > target:
                break
            
            left = 0
            right = len(item) - 1
            while left <= right:
                middle = (left + right) // 2
                if item[middle] == target:
                    return True
                if item[middle] <target:
                    left = middle + 1
                else:
                    right = middle - 1
            
        return False