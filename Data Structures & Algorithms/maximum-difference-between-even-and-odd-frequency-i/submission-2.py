class Solution:
    def maxDifference(self, s: str) -> int:
        
        letters = Counter(s)
        return (max((x for x in letters.values() if x % 2 != 0), default = None) - min((x for x in letters.values() if x % 2 != 1), default = None))