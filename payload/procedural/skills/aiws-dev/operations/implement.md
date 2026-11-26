# Implement a code change

1. Confirm the expected behavior, acceptance criteria, affected repositories and
   compatibility requirements from the task and its references.
2. Locate the existing entry points and similar changes. For a cross-repository
   change, agree on the shared API or data contract before editing consumers.
   For changes that affect several modules or public contracts, add an
   acceptance criterion and corresponding check to each relevant AIP step.
3. Apply the change through the normal entry points and follow the project's
   conventions. Preserve unrelated edits and behavior that callers rely on.
4. Run the smallest relevant checks first and expand to affected modules
   or services as warranted. Use [verify](verify.md) to record evidence against
   the final repository state and report remaining checks.
