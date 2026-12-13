
class Solution:
    def longestGoodSubsequence(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [1] * n

        def is_prime(x):
            if x < 2:
                return False

            for i in range(2, int(x ** 0.5) + 1):
                if x % i == 0:
                    return False

            return True

        for i in range(n):
            for j in range(i):
                diff = i - j

                if is_prime(diff):
                    dp[i] = max(dp[i], dp[j] + 1)

        return max(dp)
