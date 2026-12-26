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

## Licence

MIT OR Apache-2.0, at your option: [LICENSE-MIT](LICENSE-MIT),
[LICENSE-APACHE](LICENSE-APACHE).
