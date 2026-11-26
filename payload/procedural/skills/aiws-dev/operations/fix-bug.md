# Investigate and fix a bug

1. Record the observed behavior, expected behavior, baseline and reproduction
   conditions. Use an isolated environment or test data when the operation
   writes state.
2. Find the first boundary where expected and actual values differ. Compare a
   working case if available. Write one falsifiable explanation and run the
   smallest check that can confirm or reject it. If the check disproves the
   explanation, return to the evidence before changing more code.
3. Add or identify a narrow regression check where practical. Verify that it
   fails for the reported behavioral reason before the change and passes after
   the fix. Treat setup or runner errors as blocked verification. If a pre-fix
   run is unavailable, record the alternate evidence and the gap.
4. Keep the change within the agreed scope. Recheck the affected callers and
   record the cause, change, test results and remaining scenarios using
   [verify](verify.md).
