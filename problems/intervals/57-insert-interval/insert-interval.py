class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        output = []

        for i, interval in enumerate(intervals):

            if newInterval[1] < interval[0]:
                output.append(newInterval)
                return output + intervals[i:]

            elif newInterval[0] > interval[1]:
                output.append(interval)


            else:
                newInterval = [
                    min(newInterval[0], intervals[i][0]),
                    max(newInterval[1], intervals[i][1])
                ]

        output.append(newInterval)
        
        return output
