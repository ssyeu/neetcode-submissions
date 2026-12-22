class Solution:
    def arrangeCoins(self, n: int) -> int:
        l, r = 0, n

        while l <= r:
            m = (l + r) // 2
            
            if (m * (m + 1)) / 2 == n:
                return m
            elif (m * (m + 1)) / 2 < n:
                l = m + 1
            elif (m * (m + 1)) / 2 > n:
                r = m - 1
        return r