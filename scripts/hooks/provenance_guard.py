#!/usr/bin/env python3
"""PreToolUse hook on every tool (`.claude/settings.json` for Claude Code, `.agents/hooks.json`
for Antigravity with `--antigravity`). Exit 2 blocks the call in Claude Code;
`{"decision": "deny", "reason": ...}` on stdout blocks it in Antigravity.

It stops an agent from reading what AGENTS.md S1 forbids: the sources of the analysis
programs in `BUILT_IN`, and of the projects in the owner's local list, one name a line, `#`
starting a comment, at `$CROSTA_FORBIDDEN_SOURCES` or `~/.config/crosta/forbidden-sources`.
A list whose one entry is `none` states that there is no such project.
The list stays outside the repository, which names no other project of its owner's
(ADR-0004). It matches names, never a directory on this machine: a path or URL with a
segment, after a `/`, or a `:` or `=` joining a path to what is before it
(`<tag>:<name>/...`, `--dir=<name>`), that starts with one of the names (`~/x/<name>/src`,
`../<name>-design.md`, `github.com/<org>/<name>/...`) is blocked. A project's site
(`www.<name>.org`) is a host, not such a segment, so its public documentation stays
readable. A path ends at white space, a quote, or a shell's `();,&|<>` or backtick.

Read: every string in the call's input, of each tool `.claude/settings.json` sends here:
the reading tools, Bash, and every MCP tool, a terminal's command and a browser's URL among
them. A name without a `/`, `:` or `=` before it passes; the rule binds regardless.

With `--check`, the audit's: fails unless the local list exists and names a project, or
states `none`; an empty list, or `none` beside a name, fails.
With `--scan`, the audit's too: fails where a name of the local list is in a text file git
would commit, a text blob of the history or a commit message, matched without regard to
case; it prints how many and where, a path, a blob or a commit, and never the name, so that
the repository's output stays free of it (ADR-0006).
"""

import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LEAK_INPUT = ROOT / "scripts" / "audit" / "leak_input.py"

# Analysis programs under a copyleft licence, or whose licence GitHub does not state
# (PROVENANCE.md, "Not read"): names of source repositories, in lower case.
BUILT_IN = ("openfoam", "calculix", "ccx", "code_aster", "cutfem-library", "dolfin",
            "elmerfem", "freefem", "getfem", "libmesh", "ngsolve")
# The entry by which the owner states that no project is to be listed, in any case.
NONE = "none"
# What ends a path: white space, a quote, or a shell's punctuation, so that a
# directory followed by `;` or `)` in a command is still that directory.
ENDS = " \t\n'\"();,&|<>`"


def local_list() -> Path:
    named = os.environ.get("CROSTA_FORBIDDEN_SOURCES")
    return Path(named) if named else Path.home() / ".config" / "crosta" / "forbidden-sources"


def entries() -> list[str]:
    try:
        lines = local_list().read_text().splitlines()
    except OSError:
        return []
    found = (line.split("#", 1)[0].strip() for line in lines)
    return [e for e in found if e]


def local_names() -> list[str]:
    return [e for e in entries() if e.lower() != NONE]


def forbidden() -> re.Pattern[str]:
    names = "|".join(re.escape(n) for n in (*BUILT_IN, *local_names()))
    # A `:` of C++'s `::` joins no path.
    return re.compile(rf"(?:/|(?<!:):|=)({names})[^/{re.escape(ENDS)}]*", re.IGNORECASE)


def strings(value: object) -> list[str]:
    """Every string in a tool's input, however deep in its lists and objects."""
    if isinstance(value, str):
        return [value]
    if isinstance(value, dict):
        return [s for v in value.values() for s in strings(v)]
    if isinstance(value, list):
        return [s for v in value for s in strings(v)]
    return []


def check() -> int:
    names = local_names()
    stated = len(entries()) > len(names)
    if names and stated:
        print(f"  FAIL: the local list of forbidden sources at {local_list()} states `{NONE}` "
              "beside a name; keep one of the two (AGENTS.md S1)")
        return 1
    if names:
        print(f"  PASS ({len(names)} names in the local list)")
        return 0
    if stated:
        print(f"  PASS (the local list states `{NONE}`)")
        return 0
    print(f"  FAIL: no names in the local list of forbidden sources at {local_list()}; "
          f"set $CROSTA_FORBIDDEN_SOURCES or write the default, `{NONE}` if there is no such "
          "project (AGENTS.md S1)")
    return 1


def sections(text: str) -> list[tuple[str, str]]:
    """`leak_input.py`'s output cut at its `#### NAME` lines, as (name, text) pairs."""
    parts = re.split(r"\n\n#### ([^\n]*)\n", text)
    return list(zip(parts[1::2], parts[2::2]))


def run(*args: str) -> str:
    """A command's output; a command that fails stops the scan rather than read as none."""
    out = subprocess.run(args, cwd=ROOT, capture_output=True, check=True)
    return out.stdout.decode("utf-8", errors="replace")


def scan() -> int:
    names = local_names()
    if not names:
        return check()
    pattern = re.compile("|".join(re.escape(n) for n in names), re.IGNORECASE)
    tree = sections(run(sys.executable, str(LEAK_INPUT), "--tree"))
    history = sections(run(sys.executable, str(LEAK_INPUT), "--history"))
    log = run("git", "log", "--all", "--format=%x00%H%n%an%n%ae%n%cn%n%ce%n%B")
    messages = [m.split("\n", 1) for m in log.split("\0") if m]
    if not tree or not history or not messages:
        print(f"  FAIL: the scan read nothing: {len(tree)} files, {len(history)} blobs, "
              f"{len(messages)} commits")
        return 1
    found = [f"file {n}" for n, t in tree if pattern.search(t)]
    found += [f"blob {n}" for n, t in history if pattern.search(t)]
    found += [f"commit {m[0]}" for m in messages if len(m) > 1 and pattern.search(m[1])]
    if found:
        for where in found[:20]:
            print(f"  {where}")
        print(f"  FAIL: {len(found)} places name a source of the local list (AGENTS.md S1)")
        return 1
    print(f"  PASS ({len(tree)} files, {len(history)} blobs, {len(messages)} commits; "
          f"{len(names)} names)")
    return 0


def main() -> int:
    if sys.argv[1:] == ["--check"]:
        return check()
    if sys.argv[1:] == ["--scan"]:
        return scan()
    antigravity = sys.argv[1:] == ["--antigravity"]
    payload = json.load(sys.stdin)
    if antigravity:
        tool_args = payload.get("toolCall", {}).get("args", {})
    else:
        tool_args = payload.get("tool_input", {})
    pattern = forbidden()
    for text in strings(tool_args):
        match = pattern.search(text)
        if match:
            reason = (
                f"Blocked by scripts/hooks/provenance_guard.py: {match.group(0)} is a source "
                "crosta may not read (AGENTS.md S1). Ask the human."
            )
            if antigravity:
                print(json.dumps({"decision": "deny", "reason": reason}))
                return 0
            print(reason, file=sys.stderr)
            return 2
    if antigravity:
        print(json.dumps({"decision": "allow"}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
