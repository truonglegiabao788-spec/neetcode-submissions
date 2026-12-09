class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        hash_map = {}
        n = len(nums)
        for k in nums:
            if k in hash_map:
                hash_map[k] +=1
            else:
                hash_map[k] = 1
        
        for key , v in hash_map.items():
            if v > (n/2):
                return key