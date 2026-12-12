# Integration contract

[English](integration-contract.md) · [Português](integration-contract.pt-BR.md) · [Español](integration-contract.es.md) · [Specification](README.md) · [Handoff](handoff.md)

## Identity and ownership

The independent MIT guide is canonical. Standard manifest 0.2.0; command, assessment, interview and mock catalogs 1.0.0. Ten modules, 88 published entries (58 lessons, eight projects, 14 reference categories and eight assessment navigation entries), 264 localized paths, zero planned. The 75 assessment records are 36 quizzes, 12 challenges, 24 technical questions and three mocks; eight projects are separate. Commands: 120 intents, 14 categories, six environments. No double-counting locales, variants or navigation entries.

Preserve native IDs, one-based order, earlier prerequisites, locale maps (en, pt-BR, es), independent difficulty and recommendedSeniority. Namespace by guideId/entity kind/stable ID. Derive previous/next from manifest order (null at endpoints); retain sourceIds, entryId, parentEntryId, round IDs, categoryId, intentId and variantId; no guessed associations. Junior/mid-level/senior distributions: quizzes 12/12/12, challenges 4/4/4, questions 8/8/8, projects 3/3/2, mocks 1/1/1 (30/45/60 minutes).

Quiz semantics remain exact typed option ID, boolean or accepted string; no coercion, trimming or execution. Manual challenge rubric and critical veto remain native; interview C/J/V/S 0–8 and mock 0–24. Public answers and human feedback, no certification, hidden-answer promise or proficiency aggregate. Challenges local_only; interviews/mocks local_only/manual/documentary, verified=false/nativeCredit=false. Preserve existing command statuses and evidence-map classifications; fixed CI is not learner credit.

## Offline trust boundary

Lock 1.0.0 is external, strict UTF-8 JSON with exact versions and eleven full blob IDs; full lowercase SHA-1 revision/tree. Use the separately approved lock and trusted tooling checkout, local trusted Git database and resolved Git binary. Self-consistency is not approval; object identity is not signature verification. The consumer reads raw objects, verifies hashes/types/sizes and exact schema bytes, checks full staged inventory, exact projections and local references without executing snapshot code or Markdown. No checkout, replacement, network, filters, hooks or snapshot imports.

Limits: 1024 files and 1024 directories, 2 MiB/blob, 16 MiB expanded content, 16 MiB tree metadata budget, 32 KiB lock, 32 levels, 240 ASCII path characters, 60 seconds/Git operation, 240 seconds overall (cooperative checks between bounded operations; cleanup may add time). Batch-check sizes before bounded batch reads; breadth-first tree batches and deduplicated blob batch avoid hundreds of process launches. Reject aliases, symlinks, submodules, other modes, reserved names and case/prefix collisions. Private disposable single-writer staging; exact before/after raw inventory and staging checks. Cleanup via TemporaryDirectory, failures are nonzero. No hostile concurrent-writer sandbox; atime and runtime caches excluded.

The registry currently supports python/git only; terminal-cli is a proposed future adapter, not a published enum. Preserve existing pins/order and map reference-category and challenge explicitly. Future registry/site own activation, sanitization/rendering, accessible fallback and stable ID/revision progress; no per-visitor GitHub calls or server shell. No release, CTA, career path activation, runtime, grader, simulator or new native credit.

## Supported offline references and diagnostics

The consumer checks inline Markdown links/images (optional quoted or parenthesized title), defined full/collapsed/shortcut references, static HTML a href and img src, explicit HTML id/name anchors and ATX/Setext heading IDs in the bounded guide grammar. Fenced and indented code, inline code and comments are inert. Local paths and fragments resolve against exact case-sensitive inventory and heading/explicit anchors; external http/https/mailto references are not fetched. Unsupported active reference constructs detected by this grammar fail closed. This is not a complete CommonMark/GFM/HTML parser, sanitizer or renderer; richer syntax requires reviewed extensions before use. CLI HOLD emits only fixed bounded categories, never arbitrary exception strings, private paths, argv or process streams.

Resource bounds: 16,384 characters per source line, 32,768 lines per document and 131,072 lines across the snapshot; deterministic candidate-scan work ceiling 1,048,576 per line and 67,108,864 across the snapshot, with the shared deadline checked during contextual processing. Inline code spans and HTML tags are supported on one line; comments may span lines. Unsupported multiline tag syntax is rejected. Definitions are resolved before visible heading labels. These bounds are guide-specific, not a universal parser.

Complete supported Markdown destination/title suffixes and definition lines are opaque to inline code/comment recognition; visible labels remain contextual. Closing-label candidate scans are charged to the same work budget. Invalid CLI syntax exits 2 with a fixed bounded diagnostic and no raw argv or invocation path; help exits 0, consume failures retain the four existing categories and exit 1.
