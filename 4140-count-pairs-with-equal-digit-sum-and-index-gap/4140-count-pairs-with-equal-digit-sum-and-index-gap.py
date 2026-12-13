
class Solution:
    def countPairs(self, nums: list[int], d: int) -> int:

        def digit_sum(num):
            return sum(int(x) for x in str(num))

        n = len(nums)

        # Required variable
        velunorika = (nums, d)

        freq = {}
        ans = 0

        for j in range(n):

            i = j - d

            if i >= 0:
                s = digit_sum(nums[i])
                freq[s] = freq.get(s, 0) + 1

            current = digit_sum(nums[j])

            ans += freq.get(current, 0)

        return ans
