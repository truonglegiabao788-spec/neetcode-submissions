class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        res= []
        n = len(nums)
        ans = {}
        for num in nums:
            if num in ans:
                ans[num] +=1
            else:
                ans[num] = 1
        
        for k , v in ans.items():
            if v > n/3:
                res.append(k)

        
        return res 