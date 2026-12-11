class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hash_map = {}
        res = []
        for n in nums:
            if n in hash_map:
                hash_map[n] +=1
            else:
                hash_map[n] = 1
            
        while len(res) < k:
            maxfreq = 0
            max_n = None
            for key , v in hash_map.items():
                if v > maxfreq:
                    maxfreq = v
                    max_n = key
            res.append(max_n)
            hash_map.pop(max_n)
        return res 
