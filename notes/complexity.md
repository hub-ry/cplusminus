# Complexity Notes

Rule of thumb: force yourself to derive time and space complexity for every solution. If you have to guess, you do not understand the algorithm yet.

## Input Size -> Target Complexity (LeetCode ballpark)

Roughly ~10^7 to 10^8 simple operations per second in C++ (~10^6 to 10^7 in Python).

| Constraint (`n`) | Typical Target Complexity | Common Patterns |
|---|---|---|
| `n <= 10-12` | `O(n!)`, `O(2^n * n)` | Backtracking, permutations |
| `n <= 20` | `O(2^n)` | Bitmask DP, subset search |
| `n <= 100` | `O(n^3)` | Floyd-Warshall, 3D DP |
| `n <= 10^3` | `O(n^2)` | 2D DP, nested loops |
| `n <= 10^5` | `O(n log n)` or `O(n)` | Sorting, binary search, heap, sliding window, monostack |
| `n <= 10^6` | `O(n)` | Linear pass, hash map, prefix sum |
| `n >= 10^9` | `O(log n)` or `O(1)` | Binary search on answer, math |

## Space Complexity Reminders

- Always count **auxiliary space** (recursion call stack, hash maps, queues, DP tables), even if the output size is larger.
- Recursive DFS on a skewed tree of `n` nodes is `O(n)` stack space, not `O(log n)`.
- Constant factors matter: `O(26n)` is still `O(n)`, and allocating a fresh array inside a loop can dominate runtime even when Big-O looks identical.

---

## Problem-Specific Complexity Notes

<!-- Add notes here whenever a problem has a tricky time or space bound. -->
