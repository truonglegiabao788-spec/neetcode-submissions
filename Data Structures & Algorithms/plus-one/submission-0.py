class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        emp = ''
        digits = [str(x) for x in digits]
        for digit in digits:
            emp += digit
        
        emp = str(int(emp) + 1)

        return list(emp)

    