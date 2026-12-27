class Solution:
    def findDuplicates(self, nums: List[int]) -> List[int]:
        ans = Counter(nums)
        res = []
        for k , v in ans.items():
            if v != 1:
                res.append(k)
            
        return res 