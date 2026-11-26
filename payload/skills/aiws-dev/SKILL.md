---
name: aiws-dev
description: >-
  Run a software development step under AIWS. Use implement for code changes,
  fix-bug for a reported defect, review-code for a diff or merge request review,
  unit-test to write or run unit tests, and verify to check the current change and its
  evidence. Accepts an optional task, AIP, or diff reference. TRIGGER: "viết code",
  "sửa bug", "review code", "viết unit test", "kiểm lại sau rebase", "verify this change".
user-invocable: true
---

# aiws-dev

Read the [full definition](../../../.ai-work/procedural/skills/aiws-dev/SKILL.md). Route
the request to one operation and read that operation before starting the work.

Request: $ARGUMENTS
