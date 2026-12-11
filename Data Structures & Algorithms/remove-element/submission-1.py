class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        slow = 0
        for right in range(len(nums)):
            if nums[right] != val:
                nums[slow] = nums[right]
                slow +=1
        
        return slow 