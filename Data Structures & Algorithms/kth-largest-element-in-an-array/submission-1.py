class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        count = 0
        res = []
        nums.sort()

        while count < k:
            res.append(nums[-1])
            nums.pop()
            count += 1

        return min(res)
