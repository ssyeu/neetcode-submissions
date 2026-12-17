class Solution:
    def canPlaceFlowers(self, flowerbed: List[int], n: int) -> bool:
        
        total = 0
        f = [0] + flowerbed + [0]

        for flower in range(1, len(f) - 1):
            if f[flower - 1] == 0 and f[flower] == 0 and f[flower + 1] == 0:
                f[flower] = 1
                total += 1
        if n <= total:
            return True
        else:
            return False