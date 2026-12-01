# Sprint 02 · Getting Started & Fundamentals

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: eight M00 lessons, 24 Markdown documents, contract 0.2.0, no change to stable IDs, prerequisites, Standard inventory or the 264 reserved paths. English is canonical; PT-BR and ES have the same learning objectives and sequence. Each lesson uses objective, prerequisites, concepts, examples, expected results, common errors, safe practice, guided activity, summary and navigation. Guide status is in-progress while some entries are published; entries are planned or published. Published requires exact tracked regular nonempty localized files, matching headings and navigation; planned paths must remain absent. No lesson content execution from Markdown. Fixed isolated tests only, with actual shell and OS evidence; Git Bash, WSL and emulators remain unverified unless tested separately. No compulsory Python/Git or paid infrastructure. No release, catalog, assessment bank or integration changes.

Sequence: specification → regression tests → contract evolution → content → fixed compatibility checks → CI/Codex → audit → authorized squash → post-merge closure. No claim of a gate before evidence.

Controlled lesson Markdown: the title is followed by a blank line, a standalone plain locale-link row in en/pt-BR/es order and a blank line. Ten isolated localized section headings follow. Objectives are plain visible lines exactly matching the ordered manifest objectives. The final navigation section contains one standalone plain link row: guide, published previous lesson if present, published next lesson if present. Link labels contain readable text; exact relative paths, separator ` · `, no HTML or Markdown wrappers. Each section needs meaningful visible prose (prerequisite/navigation link labels count); inline and fenced code are supplementary and cannot replace required prose, objectives, headings or navigation. Top-level backtick/tilde fences with a blank line before opening are allowed; raw HTML/comments, indented blocks, block quotes, reference definitions and raw backslash escapes outside code are outside this controlled template. This is not a general Markdown renderer. Fixed shell tests never execute Markdown.

Physical lines use LF or CRLF only; isolated CR, other control line separators (including NEL, U+2028/U+2029) and C0/C1 control characters other than TAB and LF after CRLF normalization are rejected throughout the lesson, including code blocks. UTF-8 is read without newline translation. For the readable-text check, semicolon-terminated HTML character references are decoded once as text; whitespace, zero-width characters, blank Hangul fillers, empty list/task markers and image/link destinations alone do not satisfy the prose requirement. Readable letters or numbers in visible text or link labels count; genuine multilingual prose, numeric text, populated lists and supplemental code remain supported. This is a structural check, not a semantic-quality assessment or complete Markdown parser.

## Acceptance Criteria

- [ ] AC-02.01 · Baseline and closure evidence
- [ ] AC-02.02 · Governance unchanged
- [ ] AC-02.03 · Reconcile Sprint 01 records
- [ ] AC-02.04 · Trilingual specification
- [ ] AC-02.05 · Reusable lesson structure
- [ ] AC-02.06 · Exactly eight M00 lessons
- [ ] AC-02.07 · 24 localized files
- [ ] AC-02.08 · Structural and semantic parity
- [ ] AC-02.09 · 88 IDs, paths and dependencies preserved
- [ ] AC-02.10 · Contract 0.2.0
- [ ] AC-02.11 · Published files validated
- [ ] AC-02.12 · 80 entries remain planned
- [ ] AC-02.13 · Distinguish OS, CLI, shell, console and emulator
- [ ] AC-02.14 · Cross-shell differences
- [ ] AC-02.15 · Disposable practice and least privilege
- [ ] AC-02.16 · Actual compatibility evidence and limits
- [ ] AC-02.17 · Locale and sequential navigation
- [ ] AC-02.18 · Foundation regression preservation
- [ ] AC-02.19 · Publication and contract negative tests
- [ ] AC-02.20 · Three CI runners and actual logs
- [ ] AC-02.21 · Codex exact HEAD
- [ ] AC-02.22 · Independent audit recorded
- [ ] AC-02.23 · Authorized squash only
- [ ] AC-02.24 · Post-merge closure

## Official closure

Sprint 02 closed, 24/24 accepted. Main `0c65587cac83dfffc755c9b7772760420d4a097e`; approved tree `31f7140fb766b595685694fcaa4405ad3cadffb7`. Three post-merge runners passed, 108 unit test executions, 54 negative fixtures, 1440 FMA-05 mutations, 468 negative and 54 positive FMA-07 subcases, six shell smoke tests and 17 M00 fixed cases. Subcase counts come from test source and passing aggregate methods. FMA-01–07 and CR-01–02 closed. [Official closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/3#issuecomment-7289258737) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46490832072).
