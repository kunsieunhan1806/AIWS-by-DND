# Write or run unit tests

1. Use the repository's existing test runner, conventions and nearby fixtures.
   Identify the behavior and the smallest unit that exposes it through a
   supported interface.
2. Cover relevant normal, boundary and error cases. Assert observable outcomes.
   Keep fixtures deterministic and isolate external services, clock and random
   inputs when testing a unit.
   For a new regression test, confirm the pre-fix assertion fails for the
   intended behavior when the old state is available. Record setup errors,
   missing fixtures and unavailable baselines separately.
3. Run the focused cases. Run a wider suite when the change affects shared
   components or the project expects it. Use integration or browser checks as
   separately named verification when behavior crosses process boundaries.
4. Use [verify](verify.md) to tie the commands, result, test counts, skips
   and blockers to the tested repository state.
