class Solution:
    def reverse(self, x: int) -> int:
        #trailimg zero lstrip('0')
        x = list(str(x))
        if x[0] == '-':
            num_type = reversed(x[1:])
            result = ''.join(num_type).lstrip('0')
            sign = '-'
            limit = '2147483648'
        
        else:
            num_type = reversed(x)
            result = ''.join(num_type).lstrip('0')
            limit = '2147483647'
            sign = ''

        if not result:
            return 0
        
        if len(result) > len(limit):
            return 0
        
        if len(result) == len(limit) and result > limit:
            return 0
        
        return int(sign + result)

            