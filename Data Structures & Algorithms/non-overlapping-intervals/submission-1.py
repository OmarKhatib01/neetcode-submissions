class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        if not intervals:
            return 0
        intervals.sort(key = lambda x: x[1]) # sort by start time
        count = 1 # number of overlapping intervals
        prev_index = 0 # keep track to skip ineligible ones

        for i in range(1, len(intervals)):
            if intervals[i][0] >= intervals[prev_index][1]:
                prev_index = i
                count += 1
        return len(intervals) - count