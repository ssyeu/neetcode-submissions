class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        l, r = 0, 0
        ans = 0

        while r < len(s):
            count[s[r]] = count.get(s[r], 0) + 1
            common = max(count.values())
            if (r - l + 1) - common <= k:
                ans = (max(ans, r - l + 1))
            else:
                count[s[l]] -= 1
                l += 1
            r += 1
        return ans