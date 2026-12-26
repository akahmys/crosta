# Security

## Reporting a vulnerability

Report a vulnerability privately, through GitHub's private vulnerability reporting:
[open a report](https://github.com/akahmys/crosta/security/advisories/new) from the
repository's Security tab. Do not report one in a public issue.

Give the commit or version, the input that shows it or the steps that make it, and what
happened. One person maintains crosta: a report is answered once it is read, and no time is
promised.

## What is in scope

A shape, a material, a load or a support given to crosta through its public API that makes
it

- panic, or abort;
- run without end, or use memory or time out of all proportion to the input.

The crate holds no analysis yet, so there is little to report today. Reading files is
brodo's work: a fault in it goes to
[brodo](https://github.com/akahmys/brodo/security/policy). A wrong result is a bug, for an
issue, not a vulnerability.

## Supported versions

No version is released. Until one is, a fix lands on `main`; from then on the latest
release alone is fixed.

## How a fix is disclosed

The fix is made in private, in the report's advisory, and the advisory is published on
GitHub once the fix is on `main` or released. The reporter is credited, unless they ask not
to be.
