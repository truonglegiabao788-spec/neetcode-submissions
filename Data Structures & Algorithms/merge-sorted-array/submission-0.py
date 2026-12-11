class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        slow , fast = m , 0 
        while slow < m + n and fast < n:
            nums1[slow] = nums2[fast]
            slow +=1
            fast +=1
        
        nums1.sort()