class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        m = len(nums)
        for i in range(m):
            for j in range(m):
                if i != j and nums[i] == nums[j] and abs(i-j) <= k:
                    return True

        
        return False