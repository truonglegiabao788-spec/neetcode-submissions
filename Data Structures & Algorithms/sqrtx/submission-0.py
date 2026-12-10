class Solution:
    def mySqrt(self, x: int) -> int:
        if x  == 0:
            return 0
        
        if x == 1:
            return 1
        
        if x == 2:
            return 1
        
        #say x is 13 
        for i in range(x):
            if i * i == x:
                return i
            
            elif (i * i) < x and (i+1)*(i+1) > x:
                return i
