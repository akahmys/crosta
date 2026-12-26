# Architecture decision records

Why a rule or the design is the way it is. The design itself is in
[ARCHITECTURE.md](../../ARCHITECTURE.md); what needs a record is PLANNING.md §2.

## Writing one

- **One topic per record.** Before adding a record, check whether an existing one on the
  topic can be amended: add a dated `## Amendment` section and set its Status to
  `Amended`. A new record is for a new topic, or for reversing an old one.
- **Past tense** for the context and the amendments; a decision may be stated in the
  present. What the design is now belongs in ARCHITECTURE.md, not in a record.
- A record is not deleted, nor its number reused. A reversed one is marked
  `Superseded by ADR-NNNN`.
- A record is a decision, not a report of a run (PLANNING.md §2).

```
# ADR-NNNN: <the decision, as a statement>

- **Status**: Proposed | Accepted | Amended | Superseded by ADR-NNNN
- **Date**: YYYY-MM-DD

## Context
## Decision
## Consequences
```

A record is `Proposed` until the human accepts it.

## Index

| # | Decision |
| :--- | :--- |
| [0001](0001-the-rules-and-the-gate-are-brodos-adapted.md) | The rules and the gate are brodo's, adapted |
| [0002](0002-code-rules-are-held-by-the-compiler-and-clippy.md) | Code rules are held by the compiler and clippy, with no unsafe code |
| [0003](0003-commits-are-scanned-and-the-hooks-guarded.md) | Commits are scanned for secrets, personal data and outside paths, and the hooks are guarded |
| [0004](0004-copyleft-sources-are-not-read-and-dependencies-are-permissive.md) | Copyleft sources are not read, and dependencies are pure Rust and permissive |
| [0005](0005-correctness-is-shown-by-convergence-and-by-tests-that-can-fail.md) | Correctness is shown by convergence and by tests that can fail |
| [0006](0006-one-workflow-runs-the-gate-and-pins-its-tools.md) | One workflow runs the gate and pins its tools |
| [0007](0007-solids-are-embedded-in-brodos-grid.md) | Solids are embedded in brodo's grid, and two spikes settle whether that holds |
| [0008](0008-reports-are-taken-from-outside-and-code-is-not.md) | Reports are taken from outside, and code is not |
