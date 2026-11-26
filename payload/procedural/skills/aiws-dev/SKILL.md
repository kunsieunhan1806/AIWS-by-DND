---
name: aiws-dev
description: >-
  Run implement, fix-bug, review-code, unit-test, or verify under the project's
  AIWS rules. Reuse the active AIP and record the tested or reviewed revision and
  the verification results. TRIGGER: "viết code", "sửa bug", "review code",
  "viết unit test", "review this diff", "fix this bug", "verify after rebase".
---

# aiws-dev

## Choose the operation

| Operation | When to use it |
|---|---|
| [implement](operations/implement.md) | Implement a described change. |
| [fix-bug](operations/fix-bug.md) | Investigate and fix a reported behavior. |
| [review-code](operations/review-code.md) | Review a named diff, branch, or merge request. |
| [unit-test](operations/unit-test.md) | Add, update, or run unit tests. |
| [verify](operations/verify.md) | Check the finished change or refresh evidence after an edit or rebase. |

An explicit operation takes precedence. When the request is ambiguous, use the
user's intended outcome. A reported malfunction calls for `fix-bug`, a review
request calls for `review-code`, adding or changing tests calls for `unit-test`,
and rechecking a finished change calls for `verify`. Keep document and test
case specification reviews in their existing AIWS workflows.

Read the selected operation. For work covered by an AIP, continue in its current
Workspace and read its Active Step Context. If the task requires an AIP, use
the existing AIP creation flow first. A testing or review step can use the
same AIP as the implementation it covers.

Resolve the project requirements and conventions through the AIWS Wiki and the
project rules. For each affected code repository, identify its checkout, branch,
baseline and current revision. Read the repository's instructions and CI or build
configuration to identify the applicable commands. Choose a separate worktree
when local changes or a different baseline make isolation useful.

Use [the verification template](verification.template.md) in the task Workspace
for evidence the next step needs. Record the reviewed or tested state as part of
each result, including relevant uncommitted changes or local-only tests. Follow
[the verification procedure](operations/verify.md) before reporting a check as
passed on the current state. Put unresolved questions in
`05_open_questions.md` and summarize verified outcomes and gaps in
`11_output_final.md` when closing an AIP. Link evidence from the step output
when the AIP uses step handoffs.
