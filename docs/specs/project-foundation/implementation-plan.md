# Implementation plan

[English](implementation-plan.md) · [Português](implementation-plan.pt-BR.md) · [Español](implementation-plan.es.md)

01A: verify public repository, metadata, MIT and initial commit. 01B: create focused PR with governance docs, nine ADRs, configuration, bootstrap validator/tests and CI. 01C: discover real check names; separately authorize governance settings and readback. 01D: second authorized PR for planned curriculum manifest, IDs and prerequisites, preliminary contracts and negative fixtures. Later sprints deliver lessons, projects, reference, assessments and final consumer. Release only after visual identity, actual social preview and separate authorization; integration is separate.

Architecture: localized Markdown is the learning source; structured manifest (Sprint 01D) will describe IDs, order, objectives and prerequisites. Canonical JSON command catalog (120 logical operations in 14 categories), assessment banks, schemas and validators evolve in their own sprints. Trusted independent consumer, exact versions and external lock in Sprint 14; reject unsafe paths, missing/extra/modified content, duplicate JSON keys, symlinks/submodules, unsupported versions, invalid IDs and broken references. Never execute snapshot code; stage, validate, activate only approved pins; retain previous pin and test rollback. Local practice only; mark unverified compatibility, and distinguish evidence by shell/version/OS.

Each PR: scope approval, verify baseline, authorized branch, implementation/tests, PR, Actions logs, Codex Review on exact HEAD, fix and revalidate findings, separate Final Pre-Merge Audit, explicit squash authorization, squash, post-merge main CI/commit/tree/parent/branch/protection verification, closure. No direct push to main, auto-merge, bypass, force push, or unresolved review threads. Conventional Commits in English; maintainer noreply authorship; verify actual metadata. Signal green is not permission. Bootstrap PR before mandatory checks are configured; administrator must separately authorize active ruleset, strict real checks, linear history, resolved conversations, PR required, squash only, no bypass, no force/deletion of main, auto-delete head branches; read back before further work. Never disable checks to merge.

## Sprint 01D candidate

The planned manifest, schema and validation are implemented in the candidate; no learning content is published. Contracts are preliminary and require the PR gates before acceptance. [Contracts](contracts/README.md).
