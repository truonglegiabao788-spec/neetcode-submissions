class Solution:
    def sortColors(self, nums: List[int]) -> None:
        passnum = len(nums)
        for i in range(passnum-1):
            swapped = False
            for j in range(passnum-i-1):
                if nums[j+1] < nums[j]:
                    nums[j],nums[j+1] = nums[j+1],nums[j]
                    swapped = True
            

            if not swapped:
                break

        return