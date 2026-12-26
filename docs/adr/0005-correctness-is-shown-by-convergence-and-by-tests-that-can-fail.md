# ADR-0005: Correctness is shown by convergence and by tests that can fail

- **Status**: Accepted
- **Date**: 2026-12-26

## Context

A finite element result that looks right can be wrong: two errors cancel at one resolution,
another solver shares the same weakness, or a criterion is chosen after its result is seen.

## Decision

- Each analysis is held to its order of convergence against an exact or manufactured
  solution (T17). Agreement with another solver is a comparison (T20).
- Criteria are fixed before the run (T18), with the case in which the run cannot judge. An
  orientation's spread compared with a very large error estimate would always pass, so such
  a run is not a pass (T19).
- Consistency on cut elements is a tier of its own, held to round-off, since it does not
  depend on resolution.
- From brodo: every test listed, a test shown to fail, mutants run at a milestone's close
  behind a memory guard, a test holding a promise and not an implementation.
- The guards' limits are brodo's until this suite is measured, at P1's close.

## Consequences

Convergence tests run several resolutions, and will make up most of the suite's time.
