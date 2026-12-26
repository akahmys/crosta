# Auditing

> **Phase: audit.** What is checked mechanically, and by what. The rules themselves are in
> [CODING.md](CODING.md) and [TESTING.md](TESTING.md).

One script runs every check, then the tests:
[`scripts/audit/verify_compliance.sh`](scripts/audit/verify_compliance.sh). It must end
`=== AUDIT PASSED ===`. It needs `cargo`, `cargo-deny`, `cargo-mutants`, `betterleaks`,
`python3` and `git`, and stops if one is missing. It runs with `RUSTFLAGS` empty, so that no
configuration outside the repository can switch a lint off.

Not in it: the fuzzer and the mutation run, by `scripts/audit/mutants.py` behind the memory
guard `scripts/audit/rss_guard.py`; TESTING.md T6 and T11 say when they run.

The project's own settings are in [`scripts/audit/project.py`](scripts/audit/project.py).
The scripts are brodo's, adapted (ADR-0001).

## 1. The steps

Derive the list rather than trusting this table:

```bash
grep -E '^echo "\[' scripts/audit/verify_compliance.sh
```

| Step | Rules |
| :--- | :--- |
| Disk: `target/debug` past 20 GiB is deleted; a deletion, not a check | — |
| Toolchain: `rust-version`, `rust-toolchain.toml` and the running `rustc` agree | — |
| Tools: `cargo-deny` and `cargo-mutants` run the versions `audit.yml`'s `cargo install` line names | TESTING.md §3 |
| `scripts/audit/selftest.py`: on a copy of the tree under `target/`, each check it names passes as the tree is and fails on a defect it exists to find | T3 |
| `scripts/audit/workspace.py`: members, lint inheritance, layer order, the version, CHANGELOG.md's version, `rust-version` unchanged in a PATCH, dependency inheritance, `rustflags`, nothing published, the fuzzer's reach, the root's entries against ARCHITECTURE.md §3, where scripts lie | 4, 11, 19, 20, L1, L3, L4, V1, V3, V7, V8, T6 |
| `cargo clippy --workspace --all-targets -- -D warnings`, and per member with no default features and with each feature alone | 1, 4, 6, 7, 9, 10, 16, 17, 18, 19 |
| clippy's panic lints over production code, filtered by `scripts/audit/lint_filter.py` | 2 |
| `scripts/audit/source.py`: asserts, recursion, exceptions, `unsafe`, each `src/` file's length; `--errors`: untyped and discarded errors; `--ignores`: where tests are, `#[ignore]` reasons, where tests write | 2, 4, 8, 9, 15, 18, 19, 23, T1, T15 |
| clippy's `indexing_slicing` over each module in `UNTRUSTED_INPUT` | 3 |
| `cargo fmt --all --check` | 10 |
| `cargo tree` per member and target, searched for `cc` | 12 |
| `scripts/audit/documents.py`, and `cargo doc` with warnings denied | AGENTS.md writing rules 1, 2, 6, S3, the ADR index, no `CLAUDE.md`, crate READMEs, hidden items, retrospectives, every script named here, spikes' figures and what a finished spike keeps (PLANNING.md §3, §7); Rule 10 |
| `scripts/audit/mutants.py` with no argument: each exclusion has its reason and kind, and excludes a mutant | T11 |
| `cargo deny check` | 13 |
| `scripts/hooks/provenance_guard.py --check` and `--scan`: the local list exists and holds names or `none` alone, and none of its names is in the tree, the history or a commit message | S1 |
| hooks installed; betterleaks over the tree, the history and every commit message, by the project's rules and the personal ones; `scripts/audit/paths.py`; each commit not yet pushed held to `scripts/hooks/commit_msg_check.py` | 14, L2 |
| `scripts/audit/tests.py`: every test is in its crate's `test-list.txt`, and every listed test exists | T2 |
| `scripts/audit/unchanged.py`: whether a file a test may read has changed since the last commit the tests passed at; where none has, the next step is left out, never on GitHub Actions | TESTING.md §4 |
| `cargo test --workspace --all-features`, each test binary behind `scripts/audit/rss_guard.py` | TESTING.md §4 |

The gate passes only in a repository with a commit: the scan of the history fails on one it
read nothing of.

**A step that finds nothing must be shown to find something.** After changing a check,
break the rule once and watch the step fail (TESTING.md T3).

## 2. Secrets, personal data, and paths outside the project

[`betterleaks`](.betterleaks.toml) runs in three places:

| Where | Reads |
| :--- | :--- |
| `scripts/hooks/pre-commit` | the staged change, and every staged text file through standard input (`scripts/audit/leak_input.py`); also runs `paths.py` |
| `scripts/hooks/commit-msg` | the commit message; `scripts/hooks/commit_msg_check.py` also requires English, a staged ADR named for a rule change or a test removed from a `test-list.txt`, a `Benchmarks` line for a change to the `src/` of a crate with a benchmark, and ROADMAP.md §1 changed by a commit that adds an ADR or ticks a box |
| the audit | the working tree, the whole history and every commit message; with the personal rules also every author |

`scripts/hooks/pre-push` refuses a push while the working tree holds a change, or while a
commit pushed has no pass the gate recorded at it, `target/gate-passed/<sha>`.

**On GitHub Actions** (`.github/workflows/audit.yml`) the gate skips the local list of
forbidden sources and the personal rules, which stay on the owner's machine, and says so.

**Getting round the hooks.** The audit fails while `core.hooksPath` is not `scripts/hooks`.
In Claude Code, [`.claude/settings.json`](.claude/settings.json), and in Antigravity,
[`.agents/hooks.json`](.agents/hooks.json), run two guards before every tool's call.
`scripts/hooks/git_guard.py` blocks, as a convenience, skipping the hooks, a change to
`core.hooksPath` or to git's configuration for one call, plumbing that makes a commit, and
every push but `git push origin` of `main` and version tags. A command written another way
can pass; the backstop is the audit. `scripts/hooks/provenance_guard.py` blocks a path, URL
or command naming a source AGENTS.md S1 forbids: the programs it lists and the names in the
owner's local list. It matches names only, and nothing backs it up: what was read leaves no
trace in the tree.

Install the hooks once per clone, and give the owner's machine its two files:

```bash
git config core.hooksPath scripts/hooks
```

| File, outside the repository | Holds |
| :--- | :--- |
| `$CROSTA_FORBIDDEN_SOURCES`, or `~/.config/crosta/forbidden-sources` | names of projects not to be read, one a line, or `none` alone where there is no such project |
| `$PERSONAL_LEAKS`, or `~/.config/betterleaks/personal.toml` | betterleaks rules matching personal data |

**Everything fails closed.** A missing `betterleaks` or a missing personal rule file stops
the commit and fails the audit; nothing is skipped silently.

## 3. Licences and advisories (`cargo-deny`)

[`deny.toml`](deny.toml) is the one place the licence allow-list is written: permissive
licences only (ADR-0004). `cargo deny check` also fails on a known advisory, an unknown
registry or git source, and a wildcard version. Advisories need the network. An *unmatched
license allowance* warning means no dependency uses that licence, and is expected.
