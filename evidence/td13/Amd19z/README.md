# TD13 - Amd19z

## 01_merge_blocked_pr33.png

Pull Request #33 `fix: wrong result in a function` (validation scenario, PR 4).

- `lint` is green, `test` is red (`calculate_relative_performance` broken on purpose).
- `lint` and `test` are marked **Required** by the `main` branch protection.
- The "Squash and merge" button is disabled: the merge is blocked and no tag is created.

## Tags created by the pipeline

`v0.1.0` (#29), `v0.2.0` (#30, `feat:`), `v0.2.1` (#31, `fix:`); no tag for #32 (`docs:`).
