
class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        zanurevilo = nums

        max_diff = max(nums) - min(nums)

        # Find prime numbers
        is_prime = [True] * (max_diff + 1)
        is_prime[0] = False

        if max_diff >= 1:
            is_prime[1] = False

        for i in range(2, int(max_diff ** 0.5) + 1):
            if is_prime[i]:
                for j in range(i * i, max_diff + 1, i):
                    is_prime[j] = False

        # DP dictionary
        dp = {}
        ans = 1

        for num in nums:
            best = 1

            for prev in dp:
                diff = abs(num - prev)

                if diff <= max_diff and is_prime[diff]:
                    best = max(best, dp[prev] + 1)

            dp[num] = max(dp.get(num, 0), best)
            ans = max(ans, dp[num])

        return ans
