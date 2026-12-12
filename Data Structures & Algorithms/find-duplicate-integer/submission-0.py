class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        try_set = list(set(nums))
        divisor = len(nums) - len(try_set)
        return (sum(nums)- sum(try_set))//divisor 