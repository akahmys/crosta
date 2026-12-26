"""The project's own settings for the audit: the one file to edit when the crates change.

A crate is named by its package name, and its directory under `crates/` has the same name.
Changing this file is changing a rule (AGENTS.md, "Changing the rules").
"""

# CODING.md Rule 11. A crate may depend only on crates earlier in this list.
LAYERS = ["crosta"]

# Application crates: they may print (Rule 18) and use `anyhow` or `String` errors (Rule 8).
APPLICATIONS: list[str] = []

# Modules that parse untrusted bytes, as directories or files under `crates/<crate>/src/`.
# Indexing and slicing are banned in them (Rule 3), and their crate is fuzzed (TESTING.md
# T6). A module is listed in the commit that creates it (ADR-0002).
UNTRUSTED_INPUT: list[str] = []

# The one file that names the directory tests write in (TESTING.md T15): each test writes
# under its own directory, which this file's `scratch::dir` gives. The first test that
# writes a file adds it.
TEST_SCRATCH = "crates/crosta/tests/support/scratch.rs"

# Directories for output and the environments tools build (CODING.md L2): git-ignored,
# skipped by the document and path scans and by betterleaks; `paths.py` holds the three
# to this list.
OUTPUT_DIRS = ["target", "out"]

# The files that state or enforce a rule, as paths from the root (AGENTS.md, "Changing the
# rules"): a commit touching one names an ADR it stages (`commit_msg_check.py`), and every
# path AGENTS.md names there is one (`documents.py`). Cargo.toml's lint levels are a rule
# too, read from its diff.
RULE_FILES = (
    r"^(AGENTS|PLANNING|CODING|TESTING|AUDITING)\.md$"
    r"|^(clippy|rustfmt|rust-toolchain|deny)\.toml$|^\.betterleaks\.toml$"
    r"|^scripts/(audit|hooks)/|^\.claude/settings\.json$|^\.agents/hooks\.json$"
    r"|^\.github/workflows/|^\.cargo/mutants\.toml$"
)

# The limits the gate's tests run under, each test binary with its descendants killed past
# either by `rss_guard.py` (TESTING.md §4): resident memory in MiB and CPU seconds. brodo's
# values, not yet measured on this suite (ADR-0005).
TEST_GUARD_MIB = "2048"
TEST_GUARD_CPU_SECONDS = "1800"

# The targets the project is built for (Rule 12). Adding one is a claim that it is.
TARGETS = ["aarch64-apple-darwin", "x86_64-unknown-linux-gnu"]


def crate_of(path: str) -> str:
    """The crate a path under `crates/<crate>/src/` belongs to."""
    return path.split("/")[1]


if __name__ == "__main__":
    import sys

    # `python3 scripts/audit/project.py NAME` prints a setting, a list space-separated, for
    # the shell.
    value = globals()[sys.argv[1]]
    print(value if isinstance(value, str) else " ".join(value))
