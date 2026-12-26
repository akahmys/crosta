# ADR-0004: Copyleft sources are not read, and dependencies are pure Rust and permissive

- **Status**: Amended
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

## Amendment (2026-12-26): the local list may state that it is empty

The audit asked the owner's local list of forbidden sources for at least one name, and the
owner had none to give. A made-up name would have passed the check and guarded nothing, so
the owner approved a statement instead:

- A list whose one entry is `none` passes: there is no such project.
- A missing list, an empty one, or `none` beside a name still fails, so that a list never
  written is not read as one with nothing in it.
- The programs `scripts/hooks/provenance_guard.py` names itself are blocked either way.
