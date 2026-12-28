class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        n = len(nums) 
        k = k % n 
        r = n - k
        new = nums[0:r]
        nums[0:r] = []
        nums.extend(new)
        