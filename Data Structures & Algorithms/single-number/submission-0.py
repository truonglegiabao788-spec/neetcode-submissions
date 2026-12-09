class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        hash_map = {}
        for num in nums:
            if num in hash_map:
                hash_map[num] +=1
            else:
                hash_map[num] = 1
        

        for k , v in hash_map.items():
            if v == 1:
                return k