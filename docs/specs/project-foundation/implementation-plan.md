# Implementation plan

[English](implementation-plan.md) · [Português](implementation-plan.pt-BR.md) · [Español](implementation-plan.es.md)

01A: verify public repository, metadata, MIT and initial commit. 01B: create focused PR with governance docs, nine ADRs, configuration, bootstrap validator/tests and CI. 01C: discover real check names; separately authorize governance settings and readback. 01D: second authorized PR for planned curriculum manifest, IDs and prerequisites, preliminary contracts and negative fixtures. Later sprints deliver lessons, projects, reference, assessments and final consumer. Release only after visual identity, actual social preview and separate authorization; integration is separate.

Architecture: localized Markdown is the learning source; structured manifest (Sprint 01D) will describe IDs, order, objectives and prerequisites. Canonical JSON command catalog (120 logical operations in 14 categories), assessment banks, schemas and validators evolve in their own sprints. Trusted independent consumer, exact versions and external lock in Sprint 14; reject unsafe paths, missing/extra/modified content, duplicate JSON keys, symlinks/submodules, unsupported versions, invalid IDs and broken references. Never execute snapshot code; stage, validate, activate only approved pins; retain previous pin and test rollback. Local practice only; mark unverified compatibility, and distinguish evidence by shell/version/OS.

Each PR: scope approval, verify baseline, authorized branch, implementation/tests, PR, Actions logs, Codex Review on exact HEAD, fix and revalidate findings, separate Final Pre-Merge Audit, explicit squash authorization, squash, post-merge main CI/commit/tree/parent/branch/protection verification, closure. No direct push to main, auto-merge, bypass, force push, or unresolved review threads. Conventional Commits in English; maintainer noreply authorship; verify actual metadata. Signal green is not permission. Bootstrap PR before mandatory checks are configured; administrator must separately authorize active ruleset, strict real checks, linear history, resolved conversations, PR required, squash only, no bypass, no force/deletion of main, auto-delete head branches; read back before further work. Never disable checks to merge.

## Sprint 01D candidate

Historical snapshot (as of that stage; superseded by the Sprint 01 closure below).

The planned manifest, schema and validation are implemented in the candidate; no learning content is published. Contracts are preliminary and require the PR gates before acceptance. [Contracts](contracts/README.md).

## Sprint 01 closure / Sprint 02

Sprint 01 and 01D closed, 24/24 accepted. Three runners passed, 22 tests and 16 fixtures each, six fixed shell smokes, zero errors. FMA-01–04 and CR-01 closed. These are historical results. 2026-11-30 · main `12d3ab109893aed1bf93577f2d13339ed177f27a` · [Official closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/2#issuecomment-7285826225) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46470039347).

Contract 0.2.0 (Sprint 02 candidate): guide status planned for zero published entries, in-progress for partial publication, published for all entries; entry status planned or published. Published requires exact tracked regular nonempty UTF-8 files for three locales; lessons require ordered localized headings, matching objectives and navigation. Planned paths must remain absent, including case-insensitive collisions. Published prerequisites must be published. Stable IDs, paths, dependencies and Standard inventory preserved. Published describes repository availability, not a release. Only M00 is materialized here. Semantic parity and example correctness require review.
