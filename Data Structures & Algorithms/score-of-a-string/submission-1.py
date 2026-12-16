class Solution:
    def scoreOfString(self, s: str) -> int:
        total = 0
        x = 0
        while x < len(s) - 1:
            total += abs(ord(s[x]) - ord(s[x + 1]))
            x += 1
        return total