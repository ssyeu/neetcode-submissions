class Solution:
    def maxArea(self, heights: List[int]) -> int:
        x, y = 0, len(heights) - 1
        res = 0
    
        while x < y:
            vol = (y - x) * (min(heights[y], heights[x]))
            res = (max(res, vol))
            if heights[x] <= heights[y]:
                x += 1
            else:
                y -= 1
        return res