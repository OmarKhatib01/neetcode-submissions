class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False

        s1Cnt = {}
        s2Cnt = {}
        for i in range(len(s1)):
            s1Cnt[s1[i]] = s1Cnt.get(s1[i], 0) + 1
            s2Cnt[s2[i]] = s2Cnt.get(s2[i], 0) + 1

        window_size = len(s1)
        start = 0

        for end in range(len(s1), len(s2)):
            if s1Cnt == s2Cnt:
                return True

            if end - start == len(s1):
                s2Cnt[s2[start]] -= 1
                if s2Cnt[s2[start]] == 0:
                    del s2Cnt[s2[start]]
                start += 1
            s2Cnt[s2[end]] = s2Cnt.get(s2[end], 0) + 1
            print(s2Cnt)
        return s1Cnt == s2Cnt




        