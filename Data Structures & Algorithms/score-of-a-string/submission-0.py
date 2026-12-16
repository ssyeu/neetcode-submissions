class Solution:
    def scoreOfString(self, s: str) -> int:
        total = 0
        x = 0
        while x < len(s) - 1:
            temp = abs(ord(s[x]) - ord(s[x + 1]))
            total += temp
            x += 1
        return total