class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles) # lower and upper bounds for eating rates
        res = r
        while l <= r:
            m = (l+r)//2
            hours = sum((math.ceil(piles[n]/m)) for n in range(len(piles)))

            if hours <= h:
                r = m - 1
                res = m
            else:
                l = m + 1
        return res
