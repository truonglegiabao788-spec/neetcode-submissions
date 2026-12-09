class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        ar_new = nums1 + nums2
        ar_new.sort()
    
        if len(ar_new) % 2 != 0:
            return ar_new[len(ar_new)//2]
        
        median_val = ar_new[len(ar_new)//2] + ar_new[len(ar_new)//2 - 1]
        return median_val/2.0