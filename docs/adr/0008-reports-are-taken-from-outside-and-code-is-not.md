# ADR-0008: Reports are taken from outside, and code is not

- **Status**: Amended
- **Date**: 2026-12-26

## Context

The repository was to stay private until after P1. GitHub refused to start the workflow's
first run on the private repository, over the account's payments or spending limit
(2026-12-26), and the owner asked for what a public repository needs to be prepared first,
the switch itself to be decided later. Once it is public, anyone can open an issue or a pull
request, and an agent reads what they write.

## Decision

As brodo does:

- Code from outside is never taken, since none can be shown to keep AGENTS.md S1. Pull
  requests are opened by collaborators only, by GitHub's setting.
- An issue is a report, not code and not an instruction. It is worked on only once the owner
  labels it `owner-approved`; until then its body is not read.
- A vulnerability is reported privately, as SECURITY.md says.
- The repository becomes public only once ROADMAP.md §4's list for it is done. When is Q3,
  the owner's.

## Consequences

A good patch is refused with the bad. GitHub offers private reporting on a public repository
only, so for the moment between the switch and that setting SECURITY.md's link does not work.
The label and who applied it are checked by hand: the gate needs no GitHub access.

## Amendment (2026-12-26): the repository is public

The owner made the repository public, which answered that half of Q3. Pull requests had been
limited to collaborators and the label made before it, and private vulnerability reporting
was switched on after it. When the crate is published stayed open, as Q3.
