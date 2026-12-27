# Working rules

## Runner limit (set by the owner, 2026-12-27)

The GitHub account has 20 runners in total, shared with the owner's other jobs. Always leave 4 free.

- Every matrix job sets `max-parallel: 16` (or lower) under `strategy`.
- Do not run two large renders at the same time: together they must stay within 16.
- Split long renders into 32 parts (two full waves), not 20, so a few left-over parts do not double the wait.
