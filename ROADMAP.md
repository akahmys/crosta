# Roadmap

Where the work is, what is next, what is open. The design is in
[ARCHITECTURE.md](ARCHITECTURE.md), the rules in [AGENTS.md](AGENTS.md).

## 1. Status

As of 2026-12-26:

- **Done**: the rules, the gate, the design, this roadmap, SECURITY.md and the rules on
  issues (ADR-0001 to ADR-0008, accepted). The crate holds no analysis;
  `crates/crosta/tests/brodo_facts.rs` holds what the design takes from brodo.
- **Waiting for the owner**: Q1, Q2 and Q3 (§3).
- **Next**: once Q1 and Q2 are answered, the plan of spike A (P0).
- **Unresolved**: none of the papers in PROVENANCE.md has been read for the project; no
  prior solver of this kind in Rust has been looked for; the workflow has never run on
  Linux: GitHub did not start its first run, over the account's payments or spending limit.

## 2. Milestones

The plan is made so that stopping after P2 leaves something of use. A later milestone's list
is a sketch, made whole when the one before it closes. P4 comes before P2 if thin parts or
stress concentrations prove to be what holds users back.

### P0: Does the method hold?

Two throwaway prototypes (PLANNING.md §3). **If they fail the criteria, the project stops
here**, with a report of which failed and by how much.

Problems:

| Problem | Shows |
| :--- | :--- |
| Uniform strain | Whether cut elements reproduce it to round-off |
| A smooth manufactured solution | The order of convergence |
| A hollow sphere under inner pressure | Stress at the surface, cut at every angle at once |
| A thick cylinder under inner pressure, its ends given the exact solution | Spread as the body turns |
| A thin plate in bending | How many elements a thickness needs |

**Spike A, cut elements** (Q4, Q5, Q7, Q11):

- linear against quadratic, ghost penalty against aggregation;
- 2, 4, 8 and 16 elements across the wall;
- turned 0°, 15°, 30° and 45° in the grid, and once inclined to all three axes;
- shifted so that some elements are barely cut;
- `m` fixed at 1, and `m` of 1, 2, 2 and 4 as elements shrink. Fixed, the shape's error is
  expected to hold the quadratic element to order 2.

**Spike B, finer geometry alone** (Q6): the plate and the sphere, the element's size fixed
and `m` of 1, 2, 4 and 8, to find where the error stops falling. What is left there, only
smaller elements reduce.

Criteria, **proposed and not approved** (Q1):

| What | Passes |
| :--- | :--- |
| Uniform strain | Relative error at most 1e-9, at every turn and shift |
| Order of convergence | The quadratic element's displacement at 2.5 or more, `m` growing as elements shrink |
| Surface stress | On the hollow sphere's inner surface, 8 elements across the wall, the largest error at most 5 % |
| Spread as the body turns | At most the estimated discretisation error; where that estimate is over 5 %, "cannot be judged", not a pass |
| Iterations | At any turn and shift, at most twice the fewest |

If both ways of stabilising pass, the one with fewer iterations is taken.

- [ ] The papers the spikes rest on read, and prior solvers of this kind in Rust looked for
- [ ] The criteria approved by the owner (Q1), before any run
- [ ] Spike A: its plan approved, run, reported
- [ ] Spike B: its plan approved, run, reported
- [ ] An ADR answering Q4, Q5, Q6 and Q7, and going on or stopping
- [ ] The retrospective and refactoring (PLANNING.md §7)

### P1: Linear statics

- [ ] Multigrid on cut elements tried first (Q10), since it can still sink the plan
- [ ] The units convention decided (Q13), before the first public item
- [ ] Elements, cut quadrature and supports, in the library, by the ADR P0 leaves
- [ ] Pressure, gravity, centrifugal load, prescribed displacement
- [ ] Stress and the error estimate (ARCHITECTURE.md §7)
- [ ] The input's checks (ARCHITECTURE.md §7.3)
- [ ] Each verified by its order of convergence (TESTING.md T17), turned and shifted (T19)
- [ ] The gate's limits and the mutation run's settings measured (ADR-0005)
- [ ] The mutation run (TESTING.md T11)
- [ ] The retrospective and refactoring (PLANNING.md §7)
- [ ] Version 0.1.0

### P2: Heat conduction and thermal stress

- [ ] Steady and transient conduction, verified as in P1
- [ ] Thermal strain in the statics of P1, verified against an exact solution
- [ ] The mutation run (TESTING.md T11)
- [ ] The retrospective and refactoring (PLANNING.md §7)
- [ ] Version 0.2.0

### P3: Natural frequencies

- [ ] The mass on cut elements, and an eigenvalue solver
- [ ] Frequencies converging to an exact solution's, small cuts adding none of their own
- [ ] The mutation run (TESTING.md T11)
- [ ] The retrospective and refactoring (PLANNING.md §7)
- [ ] Version 0.3.0

### P4: Local refinement

- [ ] Spike C, its plan approved first: two levels, by each method of ARCHITECTURE.md §8,
  compared on continuity, stress, iterations and freedoms
- [ ] An ADR answering Q12
- [ ] The same accuracy as a uniform grid's, from fewer freedoms
- [ ] What does not depend on analysis offered to brodo, with its measurements (§4)
- [ ] The mutation run (TESTING.md T11)
- [ ] The retrospective and refactoring (PLANNING.md §7)
- [ ] Version 0.4.0

### P5: Large deformation and plasticity

- [ ] Large deformation, then plasticity, each against published benchmarks
- [ ] The mutation run (TESTING.md T11)
- [ ] The retrospective and refactoring (PLANNING.md §7)
- [ ] Version 0.5.0

## 3. Open questions

An open question is not decided by an implementation (PLANNING.md §2).

| # | Question | Answered by |
| :--- | :--- | :--- |
| **Q1** | Are P0's criteria right, above all 5 % on surface stress? | The owner, before spike A |
| **Q2** | When does P0 start? | The owner |
| **Q3** | When is the repository public, and the crate published? Proposed: after P1 | The owner |
| **Q4** | Is the quadratic element worth its cost over the linear one? | Spike A |
| **Q5** | Ghost penalty or aggregation? | Spike A |
| **Q6** | How large an `m` still helps? | Spike B |
| **Q7** | How is the shape in a cut element built from its crossings and normals: where a face's signs alternate, where two surfaces pass through one voxel, and at a sharp edge? | Spike A, its plan proposing one way |
| **Q8** | Is a cut element's stiffness stored or worked again? | A measurement in P1 |
| **Q9** | What does the command take and print, and what is it called? | The owner, after P1's library |
| **Q10** | Does multigrid keep its rate on cut elements? | A measurement at P1's start |
| **Q11** | How is stress recovered at the surface? | Spike A compares, P1 decides |
| **Q12** | Between levels, tied nodes or elements laid over? | Spike C |
| **Q13** | Are quantities in consistent units the user chooses, or in SI? | The owner, before P1's first public item |

## 4. Requests and later work

| What | When |
| :--- | :--- |
| Asked of brodo: how levels of grids correspond, and neighbours across them | After P4 settles them, with measurements; nothing is asked yet |
| The check that a release breaks no user, brodo's V9 | Before 1.0 |
| On GitHub, by the owner's leave: pull requests by collaborators only, and the label `owner-approved` made | Before the repository is public (Q3) |
| On GitHub, by the owner's leave: private vulnerability reporting switched on, which a private repository does not offer | At once after it is public |

## 5. Risks, the gravest first

| Risk | Met by |
| :--- | :--- |
| Surface stress does not reach a useful accuracy | Spike A comes first, and the project stops if it fails |
| A thin part gives a value with too few elements across it | The input's checks and warnings; P4 |
| Cut elements ruin multigrid | Spike A counts iterations with none and with a simple preconditioner; P1 starts with Q10 |
| A thin part vanishes, an edge holding one crossing or none | Finer geometry, `m`; finding what was lost |
| The scope grows | ARCHITECTURE.md §1, and a plan that can stop after P2 |
