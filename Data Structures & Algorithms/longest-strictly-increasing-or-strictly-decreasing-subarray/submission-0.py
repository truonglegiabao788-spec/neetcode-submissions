class Solution:
    def longestMonotonicSubarray(self, nums: List[int]) -> int:
        count = 1
        long = count
        for i in range(len(nums)-1):
            if nums[i+1] > nums[i]:
                count +=1
                if count > long:
                    long = count
            
            else:
                count = 1
        
        countdec = 1
        longdec = countdec
        for i in range(len(nums)-1):
            if nums[i+1] < nums[i]:
                countdec +=1
                if countdec > longdec:
                    longdec = countdec
                
            
            else:
                countdec = 1
        
        return max(long,longdec)
