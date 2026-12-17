
class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        # Step 1: Calculate consecutive differences
        diff = [nums[i + 1] - nums[i] for i in range(n - 1)]

        m = len(diff)

        # Step 2: Calculate equal difference runs from left
        left = [1] * m

        for i in range(1, m):
            if diff[i] == diff[i - 1]:
                left[i] = left[i - 1] + 1

        # Step 3: Calculate equal difference runs from right
        right = [1] * m

        for i in range(m - 2, -1, -1):
            if diff[i] == diff[i + 1]:
                right[i] = right[i + 1] + 1

        # Step 4: Change one endpoint if needed
        ans = min(n, max(left) + 2)

        # Step 5: Try changing every middle element
        for i in range(1, n - 1):

            total = nums[i + 1] - nums[i - 1]

            # The required difference must be an integer
            if total % 2 != 0:
                continue

            d = total // 2

            l = 0
            r = 0

            # Count matching differences on the left
            if i - 2 >= 0 and diff[i - 2] == d:
                l = left[i - 2]

            # Count matching differences on the right
            if i + 1 < m and diff[i + 1] == d:
                r = right[i + 1]

            ans = max(ans, l + r + 3)

        return ans
