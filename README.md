# crosta

Finite element analysis of solids, in pure Rust, on the sparse grids of
[brodo](https://crates.io/crates/brodo). The shape is embedded in a regular grid, so no mesh
is fitted to it: a lattice, a casting or a shape changed between runs is analysed as it is
given.

**Nothing is analysed yet.** Two throwaway prototypes come first, to settle whether the
method reaches the accuracy asked of it; the work stops there if it does not
([ROADMAP.md](ROADMAP.md) §2).

| To read | See |
| :--- | :--- |
| what it is to do, and how | [ARCHITECTURE.md](ARCHITECTURE.md) |
| where the work is | [ROADMAP.md](ROADMAP.md) |
| the rules, first of all | [AGENTS.md](AGENTS.md) |

## Building

```bash
git config core.hooksPath scripts/hooks   # once per clone
cargo test --workspace --all-features
./scripts/audit/verify_compliance.sh      # the gate; its tools are in AUDITING.md
```

## Issues and pull requests

[Issues](https://github.com/akahmys/crosta/issues) are welcome: a bug with the steps that
show it and the result you expected, or a request. One is worked on once the owner labels it
`owner-approved`. Report a vulnerability privately, as [SECURITY.md](SECURITY.md) says.

Pull requests are not accepted, nor code in an issue: crosta must hold nothing derived from
a project under a copyleft licence, and of code written elsewhere that cannot be shown
(AGENTS.md S1, S5).

## Licence

MIT OR Apache-2.0, at your option: [LICENSE-MIT](LICENSE-MIT),
[LICENSE-APACHE](LICENSE-APACHE).
