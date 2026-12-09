class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        ans = {}
        for index, number in enumerate(numbers,start = 1):
            difference = target - number
            if difference in ans and ans[difference] != index:
                return [ans[difference],index]
            
            ans[number] = index
        

            