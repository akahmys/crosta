# ADR-0007: Solids are embedded in brodo's grid, and two spikes settle whether that holds

- **Status**: Accepted
- **Date**: 2026-12-26

## Context

The owner asked for a general solver of solids, resting on brodo and independent of the
owner's other projects (2026-12-26). brodo gives a sparse grid, fields on it, and Hermite
data: signs at voxel corners, and where the surface crosses each edge, with its normal.

| Option | For | Against |
| :--- | :--- | :--- |
| Mesh fitted to the body | Boundaries on nodes; well-known accuracy at the surface | A robust mesher is a project of its own, and brodo's grid would serve little |
| Body embedded in the grid | No mesher; any shape; interior elements all alike | Cut elements: quadrature, conditioning, supports imposed weakly, stress at the surface |
| Voxels as the body, uncut | Simplest | A stepped surface, whose stress does not converge |

## Decision

- The body is embedded, and elements the surface cuts are integrated over the part inside.
- Element size and geometry size are separate (ARCHITECTURE.md §5.1).
- Linear problems are written as a residual and a tangent from the start.
- What the design cannot settle by argument, the element's order, how small cuts are
  stabilised and how far finer geometry helps, is settled by spikes A and B (ROADMAP.md §2,
  P0) before any library code. If they fail their criteria, the project stops there.
- Local refinement is built in crosta first. Its parts that do not depend on analysis are
  offered to brodo once they are settled and measured.

## Consequences

Shells, beams, contact and fitted meshes are out of scope. Surface stress is the main risk,
and so is what the first spike measures.
