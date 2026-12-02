class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort(key = lambda interval: interval[1]) #sort by the end time
        count = 0
        end = float("-inf")
        start = len(intervals)
        for interval in intervals:
            if interval[0] >= end:
                end = interval[1]  
                count += 1


        return start - count