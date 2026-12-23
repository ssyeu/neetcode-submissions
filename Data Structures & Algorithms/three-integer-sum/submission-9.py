class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        x = 0
        res = []

        while x < len(nums):
            z = x + 1
            y = len(nums) - 1
            while z < y:
                sums = nums[z] + nums[y]
                answer = [nums[x], nums[z], nums[y]]
                if sums == -1 * nums[x]:
                    if answer not in res:
                        res.append(answer)
                    z+= 1
                    y -= 1
                elif sums < -1 * nums[x]:
                    z += 1
                elif sums > -1 * nums[x]:
                    y -= 1
            x += 1
        return res

