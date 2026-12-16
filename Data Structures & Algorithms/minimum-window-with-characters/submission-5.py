class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "":
            return ""
        
        res, res_len = [-1, -1], float("inf")

        t_count = {}
        for i in range(len(t)):
            t_count[t[i]] = t_count.get(t[i], 0) + 1

        start, window = 0, {}
        have, need = 0, len(t_count)
        for end in range(len(s)):
            c = s[end]
            window[c] = window.get(c, 0) + 1

            if c in t_count and window[c] == t_count[c]:
                have += 1
            
            while have == need:
                if end - start + 1 < res_len:
                    res = [start, end]
                    res_len = end - start + 1
                window[s[start]] -= 1
                if s[start] in t_count and window[s[start]] < t_count[s[start]]:
                    have -= 1
                start += 1
        start, end = res
        return s[start:end+1] if res_len != float("inf") else ""
            