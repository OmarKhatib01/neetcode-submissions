class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""

        res, res_length = [-1, -1], float("inf")

        count_t = {}
        for c in t:
            count_t[c] = count_t.get(c, 0) + 1

        start = 0
        have, need = 0, len(count_t)
        window = {}
        res, res_length = [-1, -1], float("inf")
        for end in range(len(s)):
            c = s[end]
            window[c] = window.get(c, 0) + 1

            if c in count_t and window[c] == count_t[c]:
                have += 1
            
            while have == need: 
                if end - start + 1 < res_length:
                    res = [start, end]
                    res_length = end - start + 1
                window[s[start]] -= 1
                if s[start] in count_t and  window[s[start]] < count_t[s[start]]:
                    have -= 1
                start += 1
        start, end = res
        return s[start:end+1] if res_length != float("inf") else ""
            