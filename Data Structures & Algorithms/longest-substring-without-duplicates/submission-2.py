class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        start = 0
        max_length = 0
        seen = {}

        for end in range(len(s)):
            while start < end and s[end] in seen:
                seen[s[start]] -= 1
                if seen[s[start]] == 0:
                    del seen[s[start]]
                start += 1
            seen[s[end]] = seen.get(s[end], 0) + 1
            max_length = max(max_length, end - start + 1)
        return max_length
