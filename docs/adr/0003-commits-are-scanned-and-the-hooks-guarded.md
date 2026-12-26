# ADR-0003: Commits are scanned, and the hooks are guarded

- **Status**: Accepted
- **Date**: 2026-12-26

## Context

What is pushed stays public or cached even if deleted later, and hooks can be skipped.

## Decision

- betterleaks scans the staged change, the message, the tree and the history, by the
  project's rules and by personal ones kept outside the repository.
- The gate records a pass per commit, only on a clean tree, and `pre-push` asks for one.
- The gate leaves the tests out only where nothing they read has changed.
- Agents' tool calls pass two guards; the audit, not the guard, is the backstop.
- Everything fails closed.

## Consequences

A machine without betterleaks or the personal rules cannot commit.
