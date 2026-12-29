
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        
        answer =0
        current_window = {}
        for right in range(len(s)):
            if s[right] in current_window:
                current_window[s[right]] += 1
            else:
                current_window[s[right]] = 1
            
            while right -left + 1 - max(current_window.values()) > k:
                current_window[s[left]] -= 1
                left += 1
            answer = max(answer, right -left + 1)
        
        return answer

