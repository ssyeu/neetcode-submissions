class Solution:
    def arrangeCoins(self, n: int) -> int:
        x = 0
        count = 0
        while n:
            if x <= n:
                n -= x
                count += 1
                x += 1
            elif x > n:
                return count - 1
        return count - 1