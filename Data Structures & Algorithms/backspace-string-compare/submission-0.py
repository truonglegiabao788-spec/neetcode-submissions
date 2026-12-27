class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        stack = []
        stack_t = []
        for char in s:
            if char == '#' and not stack:
                continue
            
            elif char == '#' and stack:
                stack.pop()
            
            else:
                stack.append(char)
        for char in t:
            if char == '#' and not stack_t:
                continue
            
            elif char == '#' and stack_t:
                stack_t.pop()
            
            else:
                stack_t.append(char)
        
        return stack == stack_t
            
