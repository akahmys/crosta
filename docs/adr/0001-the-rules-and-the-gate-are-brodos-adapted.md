# ADR-0001: The rules and the gate are brodo's, adapted

- **Status**: Amended
- **Date**: 2026-12-26

## Context

crosta rests on brodo, and the owner asked for its rules, documents and gate to be modelled
on brodo's (2026-12-26). brodo's had been in use through several releases; a set written
afresh would have had to find the same faults again.

## Decision

- The documents are split by the question each answers (AGENTS.md), as brodo's are.
- The scripts are those of brodo's commit `f699845`, copied under its MIT OR Apache-2.0
  licence by the same owner, and adapted. From here on they are crosta's: a fix made in
  brodo is taken by a change here.
- A rule taken keeps its number, so that the scripts' messages stay true. Numbers from
  Rule 24 and T17 on are crosta's own.
- Not taken, each with why:

| brodo's | Why not |
| :--- | :--- |
| V6, T13, T16, `formats.py`, docs/formats.md | crosta writes no file format |
| V9, T14, `semver.py`, `cargo-semver-checks` | nothing to hold before 1.0; taken before it |
| T7 (Miri), the `unsafe` lists | no `unsafe` code (Rule 4) |
| The packaging half of V8 | nothing is published |
| The mutation workflow, `cargo-nextest` | the suite is empty; taken when a run on the owner's machine is too long |
| The tests on macOS and Windows by GitHub | macOS is the owner's machine, Linux the gate's; Windows is no target |
| SECURITY.md, the rules on issues | the project is not public |

- Every milestone closes with a retrospective and refactoring (PLANNING.md §7).
- A spike's criteria are approved before its first run (PLANNING.md §3).

## Consequences

The first commit carries more rules than code. A fault found in a shared script has to be
mended in two places.

## Amendment (2026-12-26): SECURITY.md and the rules on issues

They were taken from brodo after all, adapted, ahead of the repository becoming public
(ADR-0008).
