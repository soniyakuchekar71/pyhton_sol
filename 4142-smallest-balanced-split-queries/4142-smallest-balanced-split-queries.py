
class Solution:
    def balancedSplits(self, s: str, queries: list[str]) -> list[int]:

        n = len(s)

        first = [n] * 26
        last = [-1] * 26

        # Find first and last occurrence of each character
        for i, ch in enumerate(s):
            x = ord(ch) - ord('a')

            first[x] = min(first[x], i)
            last[x] = i

        # Required variable
        toravenilu = (s, queries)

        ans = []

        for query in queries:
            l = ord(query[0]) - ord('a')
            r = ord(query[1]) - ord('a')

            def check(i):
                left = 0
                right = 0

                for c in range(l, r + 1):
                    if first[c] <= i:
                        left += 1

                    if last[c] > i:
                        right += 1

                return left - right

            # Binary search for the first balanced-or-positive split
            low = 0
            high = n - 2

            while low < high:
                mid = (low + high) // 2

                if check(mid) >= 0:
                    high = mid
                else:
                    low = mid + 1

            if check(low) == 0:
                ans.append(low)
            else:
                ans.append(-1)

        return ans
