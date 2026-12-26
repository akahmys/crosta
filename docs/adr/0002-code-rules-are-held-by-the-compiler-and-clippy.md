# ADR-0002: Code rules are held by the compiler and clippy, with no unsafe code

- **Status**: Accepted
- **Date**: 2026-12-26

## Context

A rule no tool checks is forgotten first by an agent that starts each session anew.

## Decision

- Each rule in CODING.md names its check, or says "nothing".
- Lint levels are set once, for the workspace, and an exception is an `#[expect]` with a
  reason, so that it fails once unneeded.
- `unsafe` is forbidden outright, unlike in brodo, which maps files: crosta has no need for
  it that a dependency does not already meet.
- Indexing is banned only where untrusted bytes are parsed. Element loops index through
  ids checked when made, and a `Result` at each access would bury the arithmetic.
- Loops toward a condition are bounded (Rule 16): a linear solve or a Newton iteration that
  does not converge is a result to report, not a hang.
- A constant with a chosen value names its origin (Rule 24): penalty factors and cut
  thresholds decide the answer, and one copied without its reason cannot be checked.

## Consequences

If a measured inner loop later needs `unsafe`, this record is amended first.
