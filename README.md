# cplusminus

LeetCode practice and DSA notes, structured around bottom-up, first-principles learning (modeled after [ishaanbuildsthings/leetcode](https://github.com/ishaanbuildsthings/leetcode)).

## Goals

- **Main goal:** Build bottom-up, first-principles mastery of DSA and problem solving.
- **Soft goal:** Get the LeetCode Cap (6,500 LeetCoins) - daily check-ins, daily challenges, and contests keep the momentum going alongside the topic-by-topic study.

## Learning Rules

1. **Go topic by topic first.** Random problems early on turn into memorization because you have no foundation to attach them to. Pick one topic (sliding window, binary search, trees, graphs, DP) and stay on it until the mechanics are clear.
2. **Look at the answer early when you lack the foundation.** If you do not have a real shot at solving a problem, do not burn time guessing - look at the answer right away. Read 3-5 solutions to understand *why* they work (never just type out code to get a green check), and save the real struggling for problems you actually have a chance of deriving. Flag anything you looked up in `notes/review-queue.md`.
3. **Solve important problems multiple ways.** Brute force -> optimal, top-down -> bottom-up, or iterative vs recursive. Squeezing 2-3 approaches out of one problem teaches more than rushing through three new ones.
4. **Write time and space complexity for every solution.** If you cannot derive both from the code, you do not understand the solution yet.
5. **Write down what confused you.** Note the exact edge case, invariant, or mental jump that tripped you up, and link it to related problems in `notes/patterns.md`.
6. **Flag hard problems to rederive from first principles.** Put anything you did not fully grasp into `notes/review-queue.md`. Only remove it once you can rederive the solution cold without peeking.
7. **Write templates from scratch.** Once a pattern clicks, distill it into `templates/` yourself instead of copying someone else's boilerplate.

## Repo Layout

- `problems/` - LeetSync-synced problem folders (`README.md`, `.cpp`/`.py` solutions, and `Notes.md`). Keep this structure as-is so LeetSync keeps working.
- `notes/` - Cross-problem thinking:
  - `notes/patterns.md` - Pattern writeups and connections between problems.
  - `notes/complexity.md` - Time/space bounds, constant-factor notes, and subtle space traps.
  - `notes/tags.md` - Controlled tag list for categorizing problems and review state.
  - `notes/review-queue.md` - Flagged problems to rederive from first principles.
  - `notes/guides/` - Deep-dive topic guides written once a concept clicks.
- `templates/` - Reusable algorithm/data structure templates you write yourself, plus `templates/problem-notes.md` for per-problem writeups.
- `syntax/` - Quick language reference (`syntax/python.md`, etc.).

## Per-Problem Workflow

1. Solve (or study) the problem and let LeetSync push it to `problems/<id>-<slug>/`.
2. Add a header or append to `problems/<id>-<slug>/Notes.md` using `templates/problem-notes.md`:
   - Tags + difficulty
   - Approaches tried (with time and space complexity for each)
   - What confused you or what the key invariant was
3. If the problem taught a general pattern or connected to another problem, add a short entry in `notes/patterns.md`.
4. If you could not derive it cleanly on your own, add it to `notes/review-queue.md`.
