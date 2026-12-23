class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        longest = 0
        for n in nums:
            if n - 1 not in seen:
                cur = 1
                while n+1 in seen:
                    cur += 1
                    n += 1

                longest = max(cur, longest)
        return longest
