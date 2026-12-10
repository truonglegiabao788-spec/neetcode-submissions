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
                if stack:
                    if pairs[stack[-1]] == char:
                        stack.pop()
                    
                    else:
                        return False
                
                else:
                    return False
                
            
        return not stack
