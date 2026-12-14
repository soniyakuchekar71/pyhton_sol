class Solution:
    def longestPalindrome(self, s: str) -> int:
        count = {}
        ans = 0

        for c in s:
            count[c] = count.get(c, 0) + 1

        for x in count.values():
            ans += (x // 2) * 2

        if ans < len(s):
            ans += 1

        return ans