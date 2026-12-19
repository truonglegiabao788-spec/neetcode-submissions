class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        n = len(nums)
        if n == 0:
            return
        
        k = k % n 
        def reverseFn(left,right):
            while right > left:
                nums[left] , nums[right] = nums[right] , nums[left]
                left +=1
                right -=1
        
        reverseFn(0,n-1)
        reverseFn(0,k-1)
        reverseFn(k,n-1)
        