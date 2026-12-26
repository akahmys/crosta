# Architecture

What the design is now. Why it is so is in [docs/adr/](docs/adr/README.md); where the work
is, in [ROADMAP.md](ROADMAP.md).

> **Nothing here is implemented**; spikes A and B settle whether the design holds (ADR-0007). A
> point still open names its question, `Q<n>`, in ROADMAP.md §3.

## 1. Purpose and scope

crosta analyses solids by the finite element method on brodo's sparse grids. The body is
embedded in a regular grid; no mesh is fitted to it.

| | |
| :--- | :--- |
| Takes | a shape (brodo's Hermite data), materials, loads and supports |
| Gives | displacement, strain, stress, reactions, and an estimate of their error |
| Used as | a library inside another program, later with a thin command (Q9) |

It promises to solve a solid of any shape without a mesh. It does not promise every
analysis. It suits lattices, printed parts, castings, and a shape changed between runs; it
suits badly a plate thin beside the grid, and the stress at a sharp inner corner.

Out of scope:

| What | Why |
| :--- | :--- |
| Shell and beam elements | They do not live on a volume grid |
| Contact between bodies | Hard on an embedded boundary, and not in the first promise |
| Fitted meshes, read or made | Another method |
| Making or editing shapes, a graphical interface, a viewer | Other tools' work |
| Fluids | Other equations, and another discretisation |
| A verdict, such as a safety factor or a code's check | The user's; crosta gives values and their error |

## 2. Crates and layers

One crate, `crosta`, a library. The order between crates is CODING.md Rule 11, listed in
`scripts/audit/project.py`. A second crate is added when something is used without the
first, not before.

## 3. Repository layout

```
./
├── AGENTS.md, ARCHITECTURE.md, ROADMAP.md, README.md
├── PLANNING.md, CODING.md, TESTING.md, AUDITING.md
├── PROVENANCE.md, CHANGELOG.md, SECURITY.md, LICENSE-MIT, LICENSE-APACHE
├── Cargo.toml, Cargo.lock, rust-toolchain.toml, clippy.toml, rustfmt.toml,
│   deny.toml, .betterleaks.toml, .gitignore, .gitattributes
├── .agents/hooks.json           # Antigravity: the guard hooks
├── .cargo/mutants.toml          # cargo-mutants: the equivalent mutants (TESTING.md T11)
├── .claude/settings.json        # Claude Code: the guard hooks
├── .github/workflows/           # GitHub Actions: the gate (ADR-0006)
├── docs/adr/                    # decision records
├── scripts/audit/               # the audit, and project.py, its settings
├── scripts/hooks/               # git and agent hooks
├── crates/crosta/               # the library
├── spikes/                      # throwaway prototypes, never in the build
├── fuzz/                        # cargo-fuzz targets, outside the workspace, once needed
├── target/, out/                # build and run output, git-ignored
```

## 4. What brodo gives

| brodo has | crosta makes |
| :--- | :--- |
| The sparse tree, its topology, fields of values on it | Elements, shape functions, materials |
| Leaf-parallel updates, a leaf gathered with its neighbours | The action of the stiffness, supports, loads |
| Reductions in a fixed order | The iterative solver and its preconditioner |
| Hermite data | Quadrature over cut elements |
| Meshes read into Hermite data, by its companion crate `colino` | Stress, and the error estimate |

brodo holds no solver, no discretisation and no linear algebra, and crosta asks it for none.

What the design takes from brodo's Hermite data, the first two held by
`crates/crosta/tests/brodo_facts.rs`:

- **Signs lie at voxels' corners.** An element made of whole voxels has its corners there.
- **An edge holds one crossing or none.** A wall that passes between two lattice points
  leaves no trace, so crosta cannot find it in the data (§7.3).
- **Each crossing has a normal and a named group.** Loads and supports are placed by group.
- **A grid has one resolution.** What relates two is crosta's to define (§8).

## 5. Discretisation

### 5.1 Elements

- Elements are cubes. The quadratic element of 27 nodes is the intended one, the linear one
  of 8 nodes its comparison (Q4).
- An element's edge is `m` geometry voxels, `m` one of 1, 2 and 4, so that the shape and the
  solution are resolved separately (Q6).
- A node belongs to the element on its lower side, about 8 nodes an element. The topology
  is widened by one layer to hold the nodes on the upper boundary.
- A degree of freedom is named by level, element and node, though there is one level, so
  that refinement (§8) moves no storage.

### 5.2 Cut elements

Only the part of an element inside the body is integrated. Volume and surface quadrature
are built from the Hermite data's crossings and normals (Q7).

**Both come from one approximate shape and satisfy the divergence theorem to round-off.**
Otherwise a uniform stress is not reproduced, at any resolution.

A shape of flat facets errs by the square of the geometry's size, while a quadratic
element's displacement errs by the cube of the element's. A quadratic element on geometry of
its own size is therefore limited by the shape; a larger `m` as elements shrink is what
lifts that limit.

### 5.3 Loads and supports

- Pressure and tractions are integrated at the surface's quadrature points; gravity and
  centrifugal load, over the volume.
- A prescribed displacement is imposed weakly, by Nitsche's method, since the boundary does
  not pass through nodes. Its penalty's origin is stated (CODING.md Rule 24).
- A body whose supports leave it free to move is refused before the solve, by an error that
  names the free motion.

### 5.4 Small cuts

An element the body barely enters makes the system nearly singular, so small cuts are always
stabilised, by one of two methods (Q5):

| Method | Idea | For | Risk |
| :--- | :--- | :--- | :--- |
| Ghost penalty | Penalise the jump of the solution's derivatives between neighbours | The nodes stay as they are | Its factor: too large, and the body is stiffer |
| Aggregation | Tie a small element's freedoms to a well-filled neighbour | Fewer factors to choose | A thin part has no such neighbour |

### 5.5 Residual and tangent

Every problem is written as a residual and the action of its tangent; a linear one ends in
one iteration. Each quadrature point has a place for history variables. Large deformation
and plasticity are then added without rewriting the kernels.

## 6. Solving

- No global matrix is assembled. Uncut elements of one material and size share one
  stiffness; a cut element has its own, stored or worked again (Q8).
- The solver is conjugate gradients, preconditioned by multigrid (Q10).
- A solve stops at a bound on its iterations; not converging is a typed result with the last
  residual (CODING.md Rule 16).
- The result's bits do not depend on the thread count: every sum is folded in leaf order.

For scale: a million quadratic elements have about 24 million freedoms, 8 nodes of 3 each, so
a vector of `f64` takes 192 MB, and ten of them about 1.9 GB, the cut elements' stiffness and
the multigrid's levels aside.

## 7. Results

### 7.1 Stress

Stress at the surface decides whether the method is of use. The value taken straight from a
cut element can be erratic, so a recovered stress, smoothed from the elements around, is
offered beside the raw one, each named for what it is (Q11).

### 7.2 Error

The error is estimated from the change between resolutions. Where stress has no limit, as at
a sharp inner corner, refining does not settle it: the result says it does not converge, and
gives no figure as if it did.

### 7.3 What is checked in the input

Each is a typed error or a warning, naming where:

- a wall with too few elements across it;
- a part the grid lost, found only when the original shape is given, by comparing volume or
  topology;
- a piece attached to nothing.

## 8. Local refinement

Two kinds:

1. **Finer geometry**, `m` in §5.1, which adds no freedoms.
2. **A finer solution**: brodo grids laid over one another, each level half the size of the
   one before.

Between levels the displacement stays continuous, by one of two methods (Q12): the finer
side's extra nodes tied to the coarser side, or the finer elements laid over the coarser
(multi-level hp), which ties nothing but couples the levels.

A finer level's shape is evaluated again from the original shape, since interpolating a
coarse one gains no accuracy; where only a grid is given, only the solution is refined.

How levels correspond and how neighbours are found across them do not depend on analysis,
and are candidates for brodo (ROADMAP.md §4). Interpolation between levels and the choice of
where to refine stay in crosta.
