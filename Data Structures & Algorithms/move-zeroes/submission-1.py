class Solution:
    def moveZeroes(self, nums: List[int]) -> None:

        temp1 = 0
        x = 0
        y = len(nums) - 1

        while x < len(nums):
            if nums[x] == 0:
                nums.remove(0)
                nums.append(0)
            x += 1
        
        