# Verify a code change

1. Identify the exact claim and its scope. Map each acceptance criterion to
   a check that can demonstrate it. Use repository CI, build configuration
   and instructions to select commands. Record which level each check
   covers, such as unit tests, integration, build or lint.
2. For each Git checkout, capture the state before running the relevant
   checks. Include source, tests and relevant configuration in the scope.
   Keep the snapshots and logs outside the captured paths, or in files
   already ignored by Git. Use the working Python interpreter for the examples.

   ```text
   python .ai-work/tooling/capture_dev_state.py --repo <checkout> --path src --path tests > <evidence>/before.json
   ```

   The example scopes are placeholders. Omit the path flags to capture the
   whole checkout. For a review against a specific base, supply the same
   `--base <commit>` on both captures. Record environment, ignored inputs and
   submodule state separately when they affect the result. Capture each
   submodule checkout independently when its working files are in scope.
3. Run the relevant commands. Record the actual command exit code, outcome
   and logs. Distinguish assertions that failed, checks skipped by policy,
   and checks blocked by the environment. Record pre-existing failures when
   the same check on an appropriate unchanged baseline confirms them.
4. Compare the checkout after the check or when resuming the task:

   ```text
   python .ai-work/tooling/capture_dev_state.py --repo <checkout> --path src --path tests --compare <evidence>/before.json
   ```

   Exit 0 means the captured state matches. Exit 1 means the state changed.
   Exit 2 reports an invalid input or a failed capture. If relevant state
   changed, retain the old evidence as historical and rerun affected checks
   before reporting a pass for the current state. For work outside Git,
   identify the actual input files or artifact snapshot in the evidence.
5. Summarize the result in the task Workspace, including gaps and which
   repository state was verified. A state match establishes evidence
   provenance. Command output determines whether the check passed.
