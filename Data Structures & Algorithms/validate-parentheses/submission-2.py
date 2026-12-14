class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {
            '(':')',
            '{':'}',
            '[':']'
        }
        stack = []
        for char in s:
            if char in pairs:
                stack.append(char)
            
            else:
                if stack and char == pairs[stack[-1]]:
                    stack.pop()
                else:
                    return False

        return not stack