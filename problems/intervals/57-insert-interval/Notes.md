# 57. Insert Interval

- **Link:** https://leetcode.com/problems/insert-interval/
- **Difficulty:** Medium
- **Tags:** `intervals`, `array`
- **Rederive needed?** Yes
- **Status:** Done and semi understood

## Approaches

### 1. Brute Force / First Idea
- **Idea:** Append `newInterval` to `intervals`, then sort and merge like `56-merge-intervals`.
- **Time:** `O(N log N)` from sorting
- **Space:** `O(N)` for the output list
- **Why it is slow / bottleneck:** The input is already sorted and non-overlapping, so a full sort repeats work a single pass can do.

### 2. Optimized Approach
- **Key invariant / insight:** Single pass over sorted, non-overlapping intervals, with three cases. For each interval relative to `newInterval`:
  - If `newInterval` ends before the current interval starts (`newInterval[1] < interval[0]`), append `newInterval`, then append the current interval and everything after it, and return.
  - If `newInterval` starts after the current interval ends (`newInterval[0] > interval[1]`), the current interval is completely before, so append it unchanged.
  - Otherwise they overlap (touching counts), so update `newInterval` to `[min of starts, max of ends]`. Do not append it yet, because it may overlap later intervals.
- After the loop, append `newInterval` if it was not placed earlier.
- Ryan's own summary: when my end is before the start, it gets inserted before; when my start is after the end, it gets added after; when neither is true, take the min of the starts and the max of the ends.
- **Time:** clean `O(N)`
- **Space:** `O(N)` for the output

### 3. Alternative Approach (optional)
- **Idea:** Binary search for the first overlapping interval, then merge only the overlapping range.
- **Time:** `O(N)` still, because the output list is built in linear time
- **Space:** `O(N)` for the output

## What Confused Me
- When the merged interval overlaps a future interval. Example: `intervals = [[1,2],[3,5],[6,7],[8,10],[12,16]]`, `newInterval = [4,8]`. The merged interval stays in `newInterval` and keeps growing: `[1,2]` goes to output; `[3,5]` merges to `[3,8]`; `[6,7]` merges to `[3,8]`; `[8,10]` touches and merges to `[3,10]`; `[12,16]` starts after 10, so append `[3,10]`, then `[12,16]`. Result `[[1,2],[3,10],[12,16]]`.
- Question to ask myself: Where does the new interval sit compared with the current one: completely before it, completely after it, or overlapping it?

## Connections
- Follows `56-merge-intervals`. The input is already sorted and non-overlapping, so insertion is a linear three-case sweep instead of sort-then-merge.
