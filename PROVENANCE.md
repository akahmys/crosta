# Provenance

What each source file under `crates/*/src/` drew on, and for what (AGENTS.md S3). Only
papers, textbooks, public documentation and permissively licensed code (S1, S2) may appear
here. Every file also draws on the public API documentation of the dependencies its crate's
`Cargo.toml` names, at the versions `Cargo.lock` pins; a row names what else it draws on.

## References

Each entry's title, authors and year agree with Crossref's record of its DOI (2026-12-26).
None has been read for this project yet: a row that draws on one is added once it is.

| Key | Reference | For |
| :--- | :--- | :--- |
| Parvizian 2007 | J. Parvizian, A. Düster, E. Rank, "Finite cell method", Computational Mechanics, doi:10.1007/s00466-007-0173-y | Embedding a solid in a grid |
| Burman 2010 | E. Burman, "Ghost penalty", Comptes Rendus Mathématique, doi:10.1016/j.crma.2010.10.006 | Stabilising small cuts |
| Burman 2014 | E. Burman et al., "CutFEM: Discretizing geometry and partial differential equations", International Journal for Numerical Methods in Engineering, doi:10.1002/nme.4823 | Cut elements, weak boundary conditions |
| Badia 2018 | S. Badia, F. Verdugo, A. F. Martín, "The aggregated unfitted finite element method for elliptic problems", Computer Methods in Applied Mechanics and Engineering, doi:10.1016/j.cma.2018.03.022 | Aggregating small cuts |
| Zander 2015 | N. Zander et al., "Multi-level hp-adaptivity: high-order mesh adaptivity without the difficulties of constraining hanging nodes", Computational Mechanics, doi:10.1007/s00466-014-1118-x | Local refinement by superposition |
| Ju 2002 | T. Ju et al., "Dual contouring of Hermite data", ACM Transactions on Graphics, doi:10.1145/566654.566586 | A surface from Hermite data |

## Not read

The analysis programs `scripts/hooks/provenance_guard.py` names. GitHub states a copyleft
licence for CalculiX's ccx_prool, DOLFINx, libMesh, NGSolve and CutFEM-Library, and none it
recognises for Elmer and FreeFEM (its API, 2026-12-26). OpenFOAM, Code_Aster and GetFEM are
listed out of caution, their licences not looked up.

## Source files

| File | Draws on |
| :--- | :--- |
| `crates/crosta/src/lib.rs` | Nothing: the crate's front page |
