class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        temp = []
        count = 0
        for i in nums:
            if i != 0:
                temp.append(i)
            else:
                count += 1
        if count:
            nums[:] = temp + [0]*count
        else:
            nums[:] = temp


        """
        Do not return anything, modify nums in-place instead.
        """
        