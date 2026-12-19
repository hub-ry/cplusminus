# 56. Merge Intervals

- **Link:** https://leetcode.com/problems/merge-intervals/
- **Difficulty:** Medium
- **Tags:** `intervals`, `array`, `sorting`
- **Rederive needed?** Yes

## Approaches

### 1. Brute Force / First Idea
- **Idea:** Compare every pair of intervals and merge overlapping ones, repeating until no more merges remain.
- **Time:** `O(N^2)` or worse with repeated pairwise scans
- **Space:** `O(N)` for the output list
- **Why it is slow / bottleneck:** Without sorting, overlap checks are not local, so you keep re-scanning pairs.

### 2. Optimized Approach
- **Key invariant / insight:** Sort by start time + linear sweep/merge. Sort intervals by start (`intervals.sort(key=lambda x: x[0])`), seed `result` with the first interval, then sweep through the rest. If the current interval's start is `<=` the last merged interval's end (`interval[0] <= result[-1][1]`), merge by updating the end to `max(interval[1], result[-1][1])` (handling nested intervals like `[1, 5]` and `[2, 3]`); otherwise append the interval.
- **Time:** `O(N log N)` (sorting dominates the `O(N)` sweep)
- **Space:** `O(N)` for the output list (and Timsort's `O(N)` auxiliary space)

### 3. Alternative Approach (optional)
- **Idea:** After sorting, merge in place into the same list instead of building a separate `result`.
- **Time:** `O(N log N)`
- **Space:** `O(1)` auxiliary besides Timsort

## What Confused Me
- Comparing the end (second index) of the last merged interval to the start (first index) of the next interval, and taking the `max` of their ends — once you frame that exact comparison, the whole problem falls into place.
- `sorted(intervals, key=...)` returns a new list without modifying `intervals` in place; use `intervals.sort(key=...)` for in-place sorting or reassign `intervals = sorted(...)`.

## Connections
- Follows the interval warm-up in `228-summary-ranges`. Related: `57-insert-interval`, `435-non-overlapping-intervals`.
