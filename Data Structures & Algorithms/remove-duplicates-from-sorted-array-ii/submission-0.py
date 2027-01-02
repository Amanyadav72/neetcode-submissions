class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        k = 0
        isTwice = False

        for i in range(1, len(nums)):
            if isTwice:
                if nums[k] != nums[i]:
                    k+=1
                    nums[k] = nums[i]
                    isTwice = False
            else:
                if nums[k] == nums[i]:
                    k+=1
                    nums[k] = nums[i]
                    isTwice = True
                else:
                    k+=1
                    nums[k] = nums[i]
                    isTwice = False
        return k+1
