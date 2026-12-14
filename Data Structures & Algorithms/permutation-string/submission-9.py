class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False

        S1Cnt = {}
        S2Cnt = {}
        for i in range(len(s1)):
            S1Cnt[s1[i]] = S1Cnt.get(s1[i], 0) + 1
            S2Cnt[s2[i]] = S2Cnt.get(s2[i], 0) + 1

        start = 0
        for end in range(len(s1), len(s2)):
            if S1Cnt == S2Cnt:
                return True
            
            if end - start == len(s1):
                S2Cnt[s2[start]] -= 1
                if S2Cnt[s2[start]] == 0:
                    del S2Cnt[s2[start]]
                start += 1
            S2Cnt[s2[end]] = S2Cnt.get(s2[end], 0) + 1
        return S1Cnt == S2Cnt
                

