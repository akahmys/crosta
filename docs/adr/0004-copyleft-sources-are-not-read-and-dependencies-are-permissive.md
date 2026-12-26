# ADR-0004: Copyleft sources are not read, and dependencies are pure Rust and permissive

- **Status**: Accepted
- **Date**: 2026-12-26

## Context

Several well-known analysis programs are under the GPL or the LGPL. crosta is to be used
inside other programs, whatever their licence.

## Decision

- crosta is MIT OR Apache-2.0, as brodo is.
- The method comes from papers and textbooks. The source of a copyleft analysis program is
  not read; `scripts/hooks/provenance_guard.py` blocks the names it knows.
- Such a program may still be run, as a separate process, and its results compared
  (TESTING.md T20).
- Dependencies are permissively licensed, compile no C or C++, and are approved one by one.
  brodo is the first, taken as a range from crates.io.

## Consequences

Whether a use is lawful is the owner's judgement; this record only keeps the distance. No
BLAS or LAPACK binding is available, so dense kernels are written or taken in Rust.
