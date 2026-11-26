# Review a code change

1. Resolve the review target, base revision and exact reviewed state. Gather the
   requirements, contracts and test evidence needed for that change.
2. Read the diff in context of callers, data and runtime behavior. Prioritize
   concrete correctness, regression, compatibility and missing-test findings.
   First check whether the change implements the requested behavior. Then
   review how the implementation behaves at the affected boundaries, including
   interfaces and tests.
3. For each finding, record severity, file and line, the affected scenario,
   evidence, impact and a possible correction. Distinguish findings from
   questions and verification gaps.
4. Report findings in the Workspace for an active AIP, or in the requested
   review output. Treat edits to source code as a separate implementation step.
   If no actionable finding is supported, report the reviewed scope and gaps.
   Check whether supplied test evidence matches the reviewed state using
   [verify](verify.md), with test execution limited to the review's scope.
