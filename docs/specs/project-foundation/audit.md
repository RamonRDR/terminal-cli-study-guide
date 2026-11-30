# Audit

[English](audit.md) · [Português](audit.pt-BR.md) · [Español](audit.es.md)

Current state: Sprint 01 accepted (24/24), Sprint 02 candidate, contract 0.2.0. The historical sections below document the earlier 0.1.0 snapshot, not the current status.

Historical snapshot (as of that stage; superseded by the Sprint 01 closure below).

Baseline verified 2026-11-30: public MIT, main root commit signed by GitHub, only README and LICENSE, 20 planned topics, zero PRs/runs/releases before bootstrap. Initial governance unprotected as expected. Tags reference query returned 404, not exhaustive tag verification. Topic claims will be reconciled before publication. No administration, merge, release, consumer activation or cross-repository changes authorized. CI results, review, pre-merge audit and post-merge evidence remain pending; no claim of exhaustive secret scan or shell compatibility.

- Base: `5a362169fc77c1f40d8684813107e81ccd641d66`
- Tree: `9ac6906db057111ef10d685e0cadd0971d073c29`
- Repository: `RamonRDR/terminal-cli-study-guide`
- Profile: Standard

Bootstrap uses Python stdlib for maintainers only. CI smoke commands are fixed and isolated; WSL, Git Bash, terminal emulators and all shell versions are not certified.

## PR #1 closure

Historical snapshot (as of that stage; superseded by the Sprint 01 closure below).

01B and 01C closed 2026-11-30; FMA-01/02 closed. Main signed squash, exact approved tree; post-merge CI three jobs passed, 12 tests per OS, 77 Markdown/0 errors, six shell smokes. Governance active, strict three checks, no bypass. PR #2 remains pending review.

- Main: `219a64dd891f4d1955a6aead462adc6c32a61c55`
- Tree: `b470ae8afd82c039c007cd834ea895492aab055b`
- Ruleset: `28407104`
- [PR #1](https://github.com/RamonRDR/terminal-cli-study-guide/pull/1#issuecomment-7284595171)
- [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46461189576)

## Sprint 01 closure / Sprint 02

Sprint 01 and 01D closed, 24/24 accepted. Three runners passed, 22 tests and 16 fixtures each, six fixed shell smokes, zero errors. FMA-01–04 and CR-01 closed. These are historical results. 2026-11-30 · main `12d3ab109893aed1bf93577f2d13339ed177f27a` · [Official closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/2#issuecomment-7285826225) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46470039347).

Contract 0.2.0 (Sprint 02 candidate): guide status planned for zero published entries, in-progress for partial publication, published for all entries; entry status planned or published. Published requires exact tracked regular nonempty UTF-8 files for three locales; lessons require ordered localized headings, matching objectives and navigation. Planned paths must remain absent, including case-insensitive collisions. Published prerequisites must be published. Stable IDs, paths, dependencies and Standard inventory preserved. Published describes repository availability, not a release. Only M00 is materialized here. Semantic parity and example correctness require review.
