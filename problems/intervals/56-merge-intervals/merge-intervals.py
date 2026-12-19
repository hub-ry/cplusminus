class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort(key=lambda x: x[0])

        result = []
        result.append(intervals[0])
        for interval in intervals[1:]:
            if interval[0] <= result[-1][1]:
                # merge them
                result[-1][1] = max(interval[1], result[-1][1])
            else:
                result.append(interval)
        return result
