# 228. Summary Ranges

- **Link:** https://leetcode.com/problems/summary-ranges/
- **Difficulty:** Easy
- **Tags:** `intervals`, `array`
- **Rederive needed?** No

## Approaches

### 1. Brute Force / First Idea
- **Idea:** Nested scan extending each range forward (still `O(N)` with two pointers, or scanning/re-checking). Main single-pass idea is already optimal.
- **Time:** `O(N)` with two pointers; worse if scanning/re-checking
- **Space:** `O(N)` for the output list
- **Why it is slow / bottleneck:** Re-checking or nested extension repeats work the single pass already does.

### 2. Optimized Approach
- **Key invariant / insight:** At every step, `[start, end]` is a maximal contiguous `+1` run seen so far. Break condition is `num != end + 1` — whenever a gap appears, `[start, end]` is closed, so flush it and reset `start = end = num`. Flush the final active range after the loop.
- **Time:** `O(N)` (single pass)
- **Space:** `O(N)` total (output list in worst case + `nums[1:]` slice copy; `O(1)` auxiliary space if iterating with `for i in range(1, len(nums)):`)

### 3. Alternative Approach (optional)
- **Idea:** Index-based loop (`for i in range(1, len(nums)):`) to avoid the `O(N)` slice copy and achieve `O(1)` auxiliary space.
- **Time:** `O(N)`
- **Space:** `O(N)` total (output list); `O(1)` auxiliary

## What Confused Me
- `enumerate(nums, 1)` only starts the index counter at `1` — it still iterates from `nums[0]`, causing the first element to be double-appended.
- Guarding against empty input (`if not nums: return []`) before indexing `nums[0]`.
- Remembering to reset `start = end = num` after flushing and to flush the last active range after the loop ends.
- Python f-strings: `f"{start}->{end}"` is already a `str`, so you don't need to wrap it in `str(...)`.

## Connections
- Warm-up for `56-merge-intervals` and `57-insert-interval`.
