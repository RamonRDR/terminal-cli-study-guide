# Contributing

[English](CONTRIBUTING.md) · [Português](docs/localized/CONTRIBUTING.pt-BR.md) · [Español](docs/localized/CONTRIBUTING.es.md)

Each PR: scope approval, verify baseline, authorized branch, implementation/tests, PR, Actions logs, Codex Review on exact HEAD, fix and revalidate findings, separate Final Pre-Merge Audit, explicit squash authorization, squash, post-merge main CI/commit/tree/parent/branch/protection verification, closure. No direct push to main, auto-merge, bypass, force push, or unresolved review threads. Conventional Commits in English; maintainer noreply authorship; verify actual metadata. Signal green is not permission. Bootstrap PR before mandatory checks are configured; administrator must separately authorize active ruleset, strict real checks, linear history, resolved conversations, PR required, squash only, no bypass, no force/deletion of main, auto-delete head branches; read back before further work. Never disable checks to merge.

For maintainers: Python 3.12 and Git, run `python scripts/validate.py`, `python -m unittest discover -s tests -v` and `python scripts/shell_smoke.py`. Document platform and limitations; use temporary data. Learners do not need Python for reading or shell practice.
