class Solution:
    def arrangeCoins(self, n: int) -> int:
        l, r = 1, n

        while l <= r:
            m = (l + r) // 2
            coins = (m / 2) * (m + 1)
            if coins == n:
                return m
            elif coins < n:
                l = m + 1
            elif coins > n:
                r = m - 1
        return r