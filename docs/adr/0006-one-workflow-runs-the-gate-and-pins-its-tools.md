# ADR-0006: One workflow runs the gate and pins its tools

- **Status**: Accepted
- **Date**: 2026-12-26

## Context

The gate's answer depends on its tools' versions, and the owner's machine is one platform.

## Decision

- `.github/workflows/audit.yml` runs the gate on Linux after each push to `main` and by hand,
  never on a pull request, so that no fork's code runs there.
- It is the one home of each tool's version; the gate fails on a machine running another.
- Actions are pinned to commits, and betterleaks' archive to its SHA-256.
- What must stay on the owner's machine is skipped there, and the gate says so.

## Consequences

Raising a tool's version is a rule change. Nothing has been pushed yet, so the workflow
has not run.
