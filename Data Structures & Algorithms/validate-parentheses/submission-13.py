class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {
            "}": "{",
            "]": "[",
            ")": "("
        }

        stack = []
        for i in s:
            if i == "{" or i == "[" or i == "(":
                stack.append(i)
            else:
                if not stack:
                    return False
                elif stack[-1] == pairs[i]:
                    stack.pop()
                else:
                    return False

        return stack == []