class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        if not intervals:
            return [newInterval]
        
        merged = [] # result list
        i, n = 0, len(intervals)

        # phase 1: intervals to the left of newInterval (end < newInterval[start])
        while i < n and intervals[i][1] < newInterval[0]:
            merged.append(intervals[i])
            i += 1
        
        # phase 2: absorb intervals spanning newInterval
        while i < n and intervals[i][0] <= newInterval[1]:
            newInterval[0] = min(intervals[i][0], newInterval[0])
            newInterval[1] = max(intervals[i][1], newInterval[1])
            i += 1

        merged.append(newInterval)
        # phase 3: everything after the new interval is inserted
        for j in range(i,n):
            merged.append(intervals[j])

        return merged