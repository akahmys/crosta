# Coding

> **Phase: implementation.** What code must satisfy. What to decide first is in
> [PLANNING.md](PLANNING.md); what to run afterwards is in [TESTING.md](TESTING.md).

"Production code" is everything under `crates/*/src/` outside `#[cfg(test)]`.
An exception is written as Rule 19 says, and only where a rule allows one.
The crates, modules and directories the rules name are listed once, in
[`scripts/audit/project.py`](scripts/audit/project.py). Why, for all of them: ADR-0002.

## 1. Rules

| Rule | Requirement | Enforced by |
| :--- | :--- | :--- |
| **1** | A function is at most 50 lines. Exception: by `#[expect]` | clippy `too_many_lines` |
| **2** | No `unwrap`, `expect`, `panic!`, `unreachable!`, `todo!`, `unimplemented!`, `assert!`, `assert_eq!` or `assert_ne!` in production code. Use `?` and typed errors; state an invariant with `debug_assert!`. Exception, for the lints: by `#[expect]`, with a reason that states the invariant; an assert has none | clippy, with every feature, and `scripts/audit/source.py` for the asserts; the reason's content, **nothing** |
| **3** | No indexing or slicing (`a[i]`, `&a[i..j]`) in a module that parses untrusted bytes, listed in `UNTRUSTED_INPUT` by the commit that creates it. Elsewhere code may index through ids validated when they were made. Such a module is also fuzzed (TESTING.md T6) | clippy `indexing_slicing`, in the audit; that a parsing module is listed, **nothing** |
| **4** | No `unsafe`, in any target of any member. No exception | rustc `unsafe_code = "forbid"`; `scripts/audit/source.py`; the audit fails a crate that does not inherit the workspace lints |
| **5** | A structural absence is a type, not a sentinel or an `Option` | nothing |
| **6** | No `HashMap` or `HashSet`: their iteration order varies between runs. Use `BTreeMap`, `BTreeSet` or a `Vec` | clippy `disallowed_types` |
| **7** | No wildcard arm (`_ =>`) in a `match` over an enum, so a new variant breaks every decision on it. Exception: an external `#[non_exhaustive]` enum, by `#[expect]` | clippy `wildcard_enum_match_arm` and `match_wildcard_for_single_variants`; that the enum is external, **nothing** |
| **8** | Library crates return typed errors. No `Result` whose error is a string or a boxed `dyn Error`, and no `anyhow`, except in an application crate (`APPLICATIONS`) | `scripts/audit/source.py --errors` |
| **9** | No error discarded: no `let _ =` on a `#[must_use]` value, no `filter_map(Result::ok)` | clippy `let_underscore_must_use`; `scripts/audit/source.py --errors` |
| **10** | `cargo fmt --all --check` passes; the build and clippy's default lints give no warning (`too_many_arguments` may be excepted), with the default features, with none, and with each feature alone; every public item has a doc comment, and every doc link resolves | the audit: `cargo fmt`, `cargo clippy -D warnings` with rustc `missing_docs`, `cargo doc -D warnings` |
| **11** | A crate depends only on crates below it in `LAYERS`, in every dependency kind | `scripts/audit/workspace.py` |
| **12** | Pure Rust: no normal or build dependency compiles C or C++ (none pulls `cc`) for any of `TARGETS`, with every feature on. Exception: by ADR | `cargo tree`, in the audit |
| **13** | A dependency's licence is on `deny.toml`'s allow-list, which holds permissive licences only (ADR-0004); it has no known advisory and comes from crates.io | `cargo deny check` |
| **14** | No secret, no personal data, and no path outside the project (absolute or relative) is committed | betterleaks and `scripts/audit/paths.py` ([AUDITING.md](AUDITING.md) §2) |
| **15** | No recursion in production code; walk with an explicit stack (`Vec`). Exception: `// Bounded recursion: <the bound>` among the comments above the `fn`, naming what limits the depth | `scripts/audit/source.py`, from a call graph built on names: it misses recursion through closures, trait objects, and methods called on another receiver or by a path |
| **16** | Every loop that iterates toward a condition (a linear solve, a Newton step, a load step) stops at a maximum count from its configuration, and ending without reaching the condition is a typed result, its last residual in it | clippy `infinite_loop` catches a loop with no exit; the bound itself, **nothing** |
| **17** | No `as` cast that can truncate, wrap or lose the sign (use `try_from`), and no `==` or `!=` between two floats (comparing with a literal zero is allowed). Exception: by `#[expect]` | clippy `cast_possible_truncation`, `cast_possible_wrap`, `cast_sign_loss`, `float_cmp` |
| **18** | No `dbg!` and no `print!`-family macros. An application crate may print, by a crate-level `#![expect]` | clippy `dbg_macro`, `print_stdout`, `print_stderr`; `scripts/audit/source.py` for where |
| **19** | An exception is `#[expect(lint, reason = "…")]`, never `#[allow]`, so it fails once nothing needs it. It covers only the lints of Rules 1, 2, 7, 10 (`too_many_arguments`), 17 and 18. No `rustflags` in the repository's cargo configuration (`.cargo/`) | clippy `allow_attributes`, `allow_attributes_without_reason`; `scripts/audit/source.py` for the lint list; `scripts/audit/workspace.py` for `rustflags`, and the audit runs with `RUSTFLAGS` empty |
| **20** | Every dependency is declared once in `[workspace.dependencies]`, as a range, and inherited with `workspace = true`; `Cargo.lock`, committed, fixes the version. A new external dependency is approved by the human before it is added | `scripts/audit/workspace.py`; the range and the approval, **nothing** |
| **21** | Input or an option the project does not support is a typed error that names it, never a silent default | nothing |
| **22** | A public function or method that takes a setting, a value choosing how it works rather than what it works on, takes its settings as one `#[non_exhaustive]` struct made by `new` or `Default` and changed by `with_*` methods, taken by reference, so that a setting is added later without a broken call | nothing |
| **23** | A file under `crates/*/src/` is at most 500 lines, every line counted. A longer one is cut into files by role. No exception | `scripts/audit/source.py` |
| **24** | A numerical constant that is not the method's own (a penalty's factor, a tolerance, a threshold for a small cut) is a named constant or a setting, its documentation saying where its value comes from: a derivation, a cited paper, or a measurement and its spike | nothing |

## 2. Where files go

The directories are listed in ARCHITECTURE.md §3.

| Rule | Requirement | Enforced by |
| :--- | :--- | :--- |
| **L1** | Every workspace member is in `crates/`. `spikes/` and `fuzz/` are never members | `scripts/audit/workspace.py` |
| **L2** | Output, and the environments tools build, go under `target/` or `out/`, both git-ignored | `scripts/audit/paths.py` holds the list, `OUTPUT_DIRS`, to `.gitignore` and `.betterleaks.toml`; that output goes there, **nothing** |
| **L3** | Every entry at the root is named in ARCHITECTURE.md §3's tree, a new one added there first | `scripts/audit/workspace.py` |
| **L4** | A script lives in `scripts/audit/` (checks) or `scripts/hooks/` (git hooks and the agents' guards); a spike's own scripts stay in its directory | `scripts/audit/workspace.py` |
