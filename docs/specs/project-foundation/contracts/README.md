# Preliminary foundation contracts

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Status: 0.2.0 accepted in Sprint 02; unchanged for Sprint 03 candidate. 0.1.0 accepted in Sprint 01. No active integration.

Historical 0.1.0 snapshot: the following seven sections and verification paragraph retain the Sprint 01D design as accepted at closure. Their planning-language statements refer to that stage only. The current normative changes to curriculum publication are in Contract evolution 0.2.0 below; unchanged provisions remain applicable.

## 1. Curriculum manifest
Canonical planned inventory: [manifest](../../../../curriculum/manifest.json) and [schema](../../../../schemas/curriculum-manifest.schema.json). Module IDs M00–M09, stable entry IDs mNN.semantic-slug, explicit one-based orders. IDs are independent of translated titles; changing an ID requires reviewed migration. Entry order is navigation order, not an assertion that every earlier entry is required. Module prerequisites represent minimum module-level dependencies; entry prerequisites are explicit earlier entry IDs, may cross modules, and cannot form cycles. Titles and objective arrays require en, pt-BR and es. Difficulty and recommended seniority are independent fields. Planned paths are reserved, not existing documents; no placeholders or lessons are shipped in 01D. The 0.1.0 schema accepts planned status only; a reviewed evolution is required before materializing lessons.

## 2. Localization
One semantic entry, three reserved paths; no extra counts by locale or shell. English is canonical for structural identifiers, not a substitute for translated learning content. Preserve meaning and ordering, use locale-specific titles and objectives, and later verify actual files before marking them available. Paths are canonical relative POSIX paths. Require nonblank module titles and equal objective-array cardinality across locales; semantic and ordering equivalence still require human review. Reject case-insensitive planned and tracked file collisions, file/directory prefix conflicts, and Windows reserved device-name components. Shared nonconflicting directories remain valid. No public private-Drive links.

## 3. Command reference
14 reference categories and a total target of 120 logical operations; category allocation is a provisional planning budget, not 120 implemented commands. Future records will use stable intent IDs and explicit shell variants, syntax, parameters, effects, output types, errors, safety notes and compatibility evidence; no equivalence claim based on aliases alone. Catalog and concrete operation IDs are deferred to Sprint 10.

## 4. Assessment
Standard inventory: quizzes 12/12/12, challenges 4/4/4, technical questions 8/8/8, projects 3/3/2, mocks 1/1/1 of 30/45/60 minutes. Levels Junior/Mid-level/Senior. 75 assessment records and eight projects, distinct from eight assessment navigation entries. Project objectives require disposable data and later instructions, validation and rubrics; Local Application Runner includes a Python-independent alternative and evidence for the Junior Python Backend path. Banks, tasks and rubrics are future deliverables.

## 5. Compatibility
Record OS, resolved executable, shell version, exact fixed command and outcome for smoke evidence. CMD uses Windows build. A runner label or version probe does not certify all syntax, Git Bash, WSL or emulators. Untested variants remain unverified. Real examples require specific evidence; preserve GNU/BSD and text/object distinctions.

## 6. Runtime boundaries
Practice locally in disposable workspaces with fictional data, no mandatory elevated permissions, real credentials, paid service, arbitrary server execution, browser simulator, AI grader or interviewer. Python/Git are not compulsory learner dependencies. Bootstrap validators use Python standard library for maintainers. Fixed smoke commands only. The curriculum schema evaluator implements only its documented keyword subset, not a complete JSON Schema engine. Preflight assumes an isolated trusted checkout; no comprehensive secret scanning or security certification.

## 7. Learning Hub integration
Independent trusted consumer, versioned contract and exact approved pin/lock; stage and reject invalid IDs, duplicate JSON keys, unsafe paths, symlinks/submodules, missing/extra/changed content, unsupported versions and broken references. Do not execute code from a snapshot. Keep last accepted pin and test rollback. Final schema, consumer, hash lock and activation are Sprint 14 or later; no registry, other guide, website or release change here.

## Verification
Run the existing three runner jobs with the added curriculum validation step and all tests. Negative fixtures are synthetic mutation cases, not published curriculum. Review on exact HEAD, separate audit, explicit squash authorization, post-merge verification. No automatic closure before evidence.

## Contract evolution 0.2.0

Historical Sprint 02 publication snapshot; superseded only in publication counts by the Sprint 03 candidate below.

Contract 0.2.0 (Sprint 02 candidate): guide status planned for zero published entries, in-progress for partial publication, published for all entries; entry status planned or published. Published requires exact tracked regular nonempty UTF-8 files for three locales; lessons require ordered localized headings, matching objectives and navigation. Planned paths must remain absent, including case-insensitive collisions. Published prerequisites must be published. Stable IDs, paths, dependencies and Standard inventory preserved. Published describes repository availability, not a release. Only M00 is materialized here. Semantic parity and example correctness require review.

Controlled lesson Markdown: the title is followed by a blank line, a standalone plain locale-link row in en/pt-BR/es order and a blank line. Ten isolated localized section headings follow. Objectives are plain visible lines exactly matching the ordered manifest objectives. The final navigation section contains one standalone plain link row: guide, published previous lesson if present, published next lesson if present. Link labels contain readable text; exact relative paths, separator ` · `, no HTML or Markdown wrappers. Each section needs meaningful visible prose (prerequisite/navigation link labels count); inline and fenced code are supplementary and cannot replace required prose, objectives, headings or navigation. Top-level backtick/tilde fences with a blank line before opening are allowed; raw HTML/comments, indented blocks, block quotes, reference definitions and raw backslash escapes outside code are outside this controlled template. This is not a general Markdown renderer. Fixed shell tests never execute Markdown.

Physical lines use LF or CRLF only; isolated CR, other control line separators (including NEL, U+2028/U+2029) and C0/C1 control characters other than TAB and LF after CRLF normalization are rejected throughout the lesson, including code blocks. UTF-8 is read without newline translation. For the readable-text check, semicolon-terminated HTML character references are decoded once as text; whitespace, zero-width characters, blank Hangul fillers, empty list/task markers and image/link destinations alone do not satisfy the prose requirement. Readable letters or numbers in visible text or link labels count; genuine multilingual prose, numeric text, populated lists and supplemental code remain supported. This is a structural check, not a semantic-quality assessment or complete Markdown parser.

Sprint 01 and 01D closed, 24/24 accepted. Three runners passed, 22 tests and 16 fixtures each, six fixed shell smokes, zero errors. FMA-01–04 and CR-01 closed. These are historical results. 2026-11-30 · main `12d3ab109893aed1bf93577f2d13339ed177f27a` · [Official closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/2#issuecomment-7285826225) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46470039347).

## Sprint 02 closure / Sprint 03 candidate

Sprint 02 closed, 24/24 accepted. Main `0c65587cac83dfffc755c9b7772760420d4a097e`; approved tree `31f7140fb766b595685694fcaa4405ad3cadffb7`. Three post-merge runners passed, 108 unit test executions, 54 negative fixtures, 1440 FMA-05 mutations, 468 negative and 54 positive FMA-07 subcases, six shell smoke tests and 17 M00 fixed cases. Subcase counts come from test source and passing aggregate methods. FMA-01–07 and CR-01–02 closed. [Official closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/3#issuecomment-7289258737) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46490832072).

Sprint 03 candidate: M00 and M01 materialized (16 entries, 48 lesson files), 72 entries remain planned. Contract 0.2.0 accepted in Sprint 02 remains normative; no version change. Sprint 03 gates and closure pending.
