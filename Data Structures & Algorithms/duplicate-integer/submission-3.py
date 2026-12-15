
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dict = {}

        for i, num in enumerate(nums):
            if num in dict:
                dict[num] += 1
            else:
                dict[num] = 1 
        
        for num in dict:
            if dict[num] > 1:
                return True
        
        return False