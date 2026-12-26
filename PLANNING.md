# Planning

> **Phase: planning.** How work is sized, started, stopped and decided. The rules for the
> code itself are in [CODING.md](CODING.md).

A rule here that names no check is held by review alone.

## 1. A unit of work

1. **Start** by reading [ROADMAP.md](ROADMAP.md) §1 (status), after AGENTS.md; a task
   handed to a subagent carries the rules it needs instead.
2. **Size** a unit as about one test made to pass.
3. **End** by overwriting ROADMAP.md §1: what was done, the next step, and every
   unresolved problem. It is a snapshot, not a log; history is in git. A commit that adds
   an ADR or ticks a box in ROADMAP.md changes §1, which `commit_msg_check.py` checks in
   the hook and the audit; whether §1 is true, nothing.
4. **Stop when stuck.** After three attempts that fail to explain a failure or a mismatch,
   stop. Record in ROADMAP.md §1 what fails, where, by how much, what was tried, and the
   hypothesis. Do not loosen the tolerance or the test (TESTING.md T2).

## 2. What needs an ADR

An ADR ([docs/adr/README.md](docs/adr/README.md)) is written, and accepted by the human,
before any of these:

1. **A change to the design** ([ARCHITECTURE.md](ARCHITECTURE.md)).
2. **Answering an open question** (ROADMAP.md §3). A measurement answers one, or the human
   sets it aside for now; an implementation that settles it in passing is a defect.
3. **An exception** that a rule in CODING.md or TESTING.md says needs one.
4. **A second mechanism for a purpose one already serves.** The ADR removes one of them.
5. **A change to a rule** (AGENTS.md, "Changing the rules").

What only applies a rule is not an ADR nor an amendment: a run's results, a test written
for a mutant, a baseline recorded again go in the commit and, while open, in ROADMAP.md.

An ADR's claims about the code as it is are established by running something before the human
decides. A claim that holds for every input is measured on each kind of input the design
accepts, a sliver cut and a wall thinner than an element among them, not only on well-made
ones. A number an ADR sets, a threshold or a bound, is tried on the case at its edge before
it is proposed. An ADR states as the human's decision only a point the human answered in the
session.

## 3. Spikes

A spike is a throwaway prototype that answers an open question by measurement. It is run
only when the human asks, lives in `spikes/`, and is never imported by `crates/`. Its
deliverables are a measurement report and the ADR built on it.

1. **The criteria come first.** What passes, what fails and what cannot be judged are
   written, and approved by the human, before the first run that measures them (TESTING.md
   T18). They are not changed after it. A criterion missed is reported with by how much.
2. **The case is checked before it is timed or judged**: the spike asserts that the case
   holds what its report says is measured, such as the smallest cut an offset gives.
3. **The output is committed** as `output.txt` beside `REPORT.md`, and every figure the
   report quotes is found in it, a ratio or a difference printed by the run too.
4. **Both sides of an edge are measured.** Where a defect or a method stops is stated only
   once a case on each side of it has been run.
5. **Once its ADR lands**, a spike keeps only its report, its output, and what a file
   outside `spikes/` names by its path under it; its report names the commit it ran at, on a
   line `Run at` and the commit in backquotes.

`scripts/audit/documents.py` holds 3, a number with a unit or a decimal point outside code,
and 5; that the output is the run's, and the rest, review alone.

## 4. Keeping it small

Before adding a decision, a type or a mechanism, look for an existing one it can join
(§2, item 4; AGENTS.md S4).

## 5. Writing a plan

Before a structural change, state:

1. **The goal**, and what outcome counts as reaching it.
2. **What needs a decision** (§2), as a question for the human.
3. **The changes**, by crate, marked `[NEW]`, `[MODIFY]` or `[DELETE]`.
4. **The check that would fail if the change were wrong.** A verification plan that
   cannot fail is a list of commands.

Decisions go to `docs/adr/`, sequencing to ROADMAP.md. There is no standing plan file.

## 6. Finding out how something works

Never guess at an implementation, an API, a method, or a library's behaviour.

1. **Run something.** Names, doc comments and documents are claims about the code.
2. **Read the documentation** of a dependency or the paper of a method before relying on or
   describing it, and cite it; for a dependency, run it as well. Read only what AGENTS.md S1
   allows. Memory is not a source.
3. **Say where you looked.** A search feels exhaustive from inside its own boundary.
4. **Make a search find something before trusting that it finds nothing.**
5. **Read whole definitions**: structs, enums and traits entire, and what `lib.rs`
   exports and `Cargo.toml` declares.
6. **Look up, never recall, anything outside the repository, and compute any figure**
   before writing it.
7. **Compare results as numbers** (by bits, or within a tolerance), never as text.

## 7. Retrospective and refactoring

A unit of work that looks back, then tidies up, held before every milestone closes. It is
never left out.

1. **The retrospective** sets what happened since the last one against the rules: every
   claim a measurement later corrected, every check found passing without checking, every
   procedure that had to be redone. Each becomes a proposal for a rule, a check or a
   procedure, and the human decides it. What is decided lands in the ADR on its topic; the
   rest is not recorded, since history is in git.
2. **Refactoring looks at the code the milestone changed** for repetition, one thing named
   two ways, a function doing two things, dead code, and comments that describe code as it
   was. Its commit says what was found under each, or that nothing was.
3. **Refactoring changes no behaviour.** Outputs, tests and the public API stay as they are,
   and the gate passes before and after.

Enforced by `scripts/audit/documents.py`: every milestone in ROADMAP.md §2 lists
`The retrospective and refactoring (PLANNING.md §7)`, ticked before its version is; whether
the unit was done well, **nothing**.
