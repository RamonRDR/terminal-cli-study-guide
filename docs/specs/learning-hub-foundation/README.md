# Sprint 14 · Learning Hub Foundation

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Main `d1f8243e1acb9c6f2630a34e87d372445599c660` · Tree `29a02edd279ab2e7206144dfac0aeb6f593953a3` · Parent `156cc7ab53951dd9ab52b517f9e8fb07ae8beffa` · Ruleset 28407104 · PR #14 MERGED · AC-13.24 7650246463 · AC-13.23 7644872738 · FMA-13.01-R2 7644603669 · CI 48933483400 attempt 1 SUCCESS.

Historical evidence reused, not newly executed: 669/669 unit executions (223 per runner), 63/63 steps, 18 M09 slots, 48 calls, 18 guards, six shell/six hash probes, 800 PS contrasts, 38 Desktop, four processes/eight expressions; nine Python projections, 27 rounds, 108 anchors, 189 links, 35 sources/105 paths. 24/24 Sprint 13; project 14/19 (73.68%). All AC below pending evidence, 14A scope is candidate only.

## 1. Scope and normative sources

14A is documentation only. The independent public MIT guide remains canonical; EN primary, PT-BR and ES parity. Standard is already materialized, not yet released or integrated externally. Architecture & Integration v1.17 (including Assessment Standard v1.0), Curriculum & Learning Paths v1.1, Master Checklist v1.3 (gates 01/02, especially 02.03/06/07/09/10/12), constitution and ADRs 0001–0009 govern this proposal. Private Drive URLs are not published. Later release, central registry/profile/reciprocal links, career path authoring, website/runtime, visual identity, README presentation and administration require their own approval. No paid infrastructure, mandatory learner Python/Git, AI grading or simulator.

Read-only comparison: registry catalog schema 1.0.0 and catalog.py at commit 40e80eecc2463679b5378c6899336bae590762f4 admit only python/git adapters; Python precedes Git. Terminal is not a published catalog entry. Proposed future adapter name terminal-cli is a design candidate, not a supported enum or approved registry change. Keep its native contracts, reference-category kind, difficulty and assessment formats; later reviewed registry/consumer extension must map them explicitly (including challenge rather than coding-exercise), append after existing published entries, and preserve their pins. No placeholder catalog entry, CTA or invented release. Junior Python Backend curriculum may later reference actual guide/module/entry IDs and approved pin; no career path authored or activated here.

Reference precedents: Python release v2.0.0 and Git v1.0.0 use separate immutable content revisions (03e91ff9952f2b02293f16a11260d166eb00ea8a and 03c30438a5490d6c8f9b22dbf457a644658e042f), release commits and trusted tooling; do not copy their schemas blindly. Registry AC-27 isolates pinned read-only acquisition and disposable synchronization from offline quality. This sprint prepares a guide-side contract only; no cross-repository writes.

[Sprint 13 closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/14#issuecomment-7650246463) · [CI push/main 48933483400](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/48933483400) · [Registry catalog](https://github.com/RamonRDR/learning-hub/blob/40e80eecc2463679b5378c6899336bae590762f4/catalog/technologies.json) · [Registry schema](https://github.com/RamonRDR/learning-hub/blob/40e80eecc2463679b5378c6899336bae590762f4/schemas/technology-catalog.schema.json) · [Registry AC-27](https://github.com/RamonRDR/learning-hub/blob/40e80eecc2463679b5378c6899336bae590762f4/docs/integration-qa-ac27.md) · [Python reference](https://github.com/RamonRDR/python-study-guide/blob/36e13115cac25af90f604a54983f240b5000884e/docs/specs/learning-hub-foundation/handoff.md) · [Git reference](https://github.com/RamonRDR/git-study-guide/blob/706105ee5ef51befd2282a143e7deafd256c61a8/docs/specs/project-foundation/handoff.md)

## 2. Canonical content and consumer mapping

Source snapshot is the signed Sprint 13 closure commit, not floating main: 10 modules, 88 entries (58 lessons, 8 projects, 14 reference categories, 8 assessment navigation entries), 264 localized paths, 88/0 published, 75 canonical assessment records (36 quizzes, 12 challenges, 24 technical questions, 3 mocks) plus 8 projects, 120 command intents/14 categories/6 environments. Do not count translations, variants or navigation entries as additional activities. Preserve one-based explicit module/entry order, exact native IDs, locale maps, earlier prerequisites, independent difficulty/recommendedSeniority. Use namespace guideId + entity kind + stable ID; navigation derives from manifest order, null at endpoints; preserve source paths, sourceIds and ownership (entryId for quiz/challenge/interview; parentEntryId and round IDs for mock; categoryId and intentId/variantId for commands). Do not infer associations or migrate IDs. All 264 curriculum files and existing catalogs/schemas remain byte-identical.

Standard distributions Junior/Mid-level/Senior: quizzes 12/12/12, challenges 4/4/4, questions 8/8/8, projects 3/3/2, mocks 1/1/1 (30/45/60 min). Quiz 24 choice, 6 boolean, 6 exact text: reuse existing grade semantics (exact typed option ID/bool/accepted string; no coercion, trim, eval or answer execution). Manual challenges use native human rubric and critical veto; interviews C/J/V/S 0–8, mocks 0–24. Preserve public solutions, follow-ups and human feedback; no hidden answer guarantee, certification or proficiency aggregation. No browser-compatible assertion: challenges local_only, documentary/native evidence fields retain original meaning, interviews/mocks local_only/manual/documentary verified=false/nativeCredit=false. Fixed CI scenarios are not learner execution or catalog credit. Preserve command variant status/evidence and evidence-map classifications without promotion.

## 3. External lock and trust boundary

Propose exact lockVersion 1.0.0, guideId terminal-cli-study-guide, revision and tree (full lowercase 40-hex SHA-1), versions object with manifest 0.2.0, commands/assessments/interviews/mocks each 1.0.0, blobs object keyed by the eleven fixed repository paths in the table below (exact Git blob IDs). All fields required, no extra fields, duplicate keys, nonfinite or fractional numbers, unsupported versions, mixed revisions or abbreviated/symbolic refs. Strict UTF-8 JSON; restricted documented Draft 2020-12 keyword subset, not general JSON Schema certification. Lock remains outside content snapshot; a checked-in reference fixture is not an active lock. The initial reference lock names the already approved Sprint 13 content, never embeds the future tooling or release SHA in itself. The future maintainer-approved full tooling revision, handoff revision and release tag/commit are distinct and externally recorded after actual gates. No tag or active site/registry lock now.

Trust independently approved lock and tooling checkout, local trusted Git object database and resolved Git binary; verify lock against expected approved full pin before adoption (a self-consistent untrusted lock is not authorization). Read raw objects by full ID with replacement objects disabled, no fetch or network protocols, no checkout filters/hooks or snapshot imports, no executing content. Validate requested commit object and tree, full recursive path/mode/blob identity, and raw Git blob hashes/lengths; compare trusted supported schema bytes and exact semantic contracts, not schemas supplied by untrusted snapshot. Git identity is not signature verification; signed baseline provenance recorded separately. Stage only into new private single-writer disposable directory disjoint from source/tooling/lock. Reject symlinks, submodules, non-100644 file modes, hard-link aliases/reparse points, path traversal, case/prefix collisions, reserved Windows names, control/ambiguous path characters and unexpected files; validate POSIX relative paths and all parents before materialization. All source files are inert data, not execution allowlist.

| Path | Git blob SHA |
| --- | --- |
| `curriculum/manifest.json` | `8b3e22dce9d3d5719b94bdf35de56c11ee657758` |
| `curriculum/command-catalog.json` | `a76c60380bf19cf6bf9ee4f518081494d71366b5` |
| `curriculum/assessment-catalog.json` | `16735c1a0665f9983ebc54307837da562033df5a` |
| `curriculum/interview-catalog.json` | `e8ad6bd834473102b46eec2039fc425a5f8e9aae` |
| `curriculum/mock-catalog.json` | `617b883336ed645dfdbaaee1564a1962e23e6ebc` |
| `schemas/curriculum-manifest.schema.json` | `c7fa193986d5adf437b2fbb353e78fb5d3084023` |
| `schemas/command-catalog.schema.json` | `f49e46c634880bc25217c736702333e0a7be78a0` |
| `schemas/assessment-catalog.schema.json` | `de14afdbc3c5eb752d4b42e0f02eb13d9536dd7f` |
| `schemas/interview-catalog.schema.json` | `dfbd93140eb8ec5905a2fe0ad3e252bd2e833d8a` |
| `schemas/mock-catalog.schema.json` | `bbd6bf543e1a1cbc852a30aa3bac30c9434ea620` |
| `docs/specs/command-reference/evidence-map.json` | `d996f99f19bc20d016b089cb2b1222539785390a` |

## 4. Import, validation and rollback

Proposed read-only reference CLI: python -m scripts.learning_hub_consumer --repository PATH --lock PATH (run only from separately approved tooling). Local Git acquisition is out of scope; no network in validator or required CI beyond existing checkout. Use explicit environment/absolute trusted binary, shell=False, disabled replace objects and network, reject partial/promisor fetch, bound elapsed time and output before allocation, check errors and cleanup. Baseline tree observed: 432 regular blobs, 128 directories, 6,083,711 bytes, largest blob 617,794 bytes. Proposed conservative resource ceilings for this fixed scope: 1024 files, 16 MiB total, 2 MiB per blob, 60 seconds per Git operation; justify bounded batching and total run deadline in 14B and test limits without claiming hostile-code isolation. Reject any extra/missing/changed staged file against full tree, not just eleven lock blobs; compare source inventory before/after without mutating source; do not rely on working tree filters or Git index of exported snapshot. Return nonzero and bounded sanitized reason on invalid input, success only after exact validation and safe cleanup. No persistent output, install, scheduler, arbitrary execution or deployment.

Reuse trusted pure validators: validate_manifest, validate_catalog, validate_gap_adjudication, assessment strict_json/check_node/check_catalog/check_projection, interview/mock check_repository(manifest, tracked, read). Pass verified in-memory/path inventory and raw bytes; do not call tracked_regular_files or git ls-files on staged content; adapt the orchestration in the new consumer, retain historical validators and renderers unchanged. Verify all five schema/catalog version pairs and nominal relationships, locale/order, counts, published status, byte-exact projections (commands, quizzes/challenges, interviews, mocks), evidence map, links and required sources; use existing trusted Markdown/path helpers where suitable. Resolve local links/assets in same pin; do not fetch external references, do not treat Markdown/HTML as executable. Future site owns sanitization, rendering, accessible fallback and local progress by stable ID/revision, never per-visitor GitHub requests or server shell. No runtime enabled. Semantic quality remains separate human review.

Rollback test is local/synthetic: validate approved A, attempt B with a wrong/missing/modified lock or snapshot and show A is retained; validate a distinct explicitly permitted synthetic B, select B only after PASS, reselect A and prove byte/inventory identity. No production activation, mutable site lock or deployment; model the selection as test-local state only. Test real Sprint 13 full pin using existing checkout history; require the object present, never fetch in validator; if CI shallow checkout lacks it, plan narrowly scoped history acquisition in 14C with explicit approval, fail closed on absence. No claim of real rollback or atomicity under hostile concurrency.

## 5. Deliverables and phase gates

T01–T06 (14A): verify signed baseline/closure, standards and read-only precedents; define inventory, trust boundary, contract, plan, criteria; three specs and three roadmaps only, one English commit, no PR. T07–T09 (14B): new schemas/revision-lock.schema.json, tests/fixtures/learning-hub/reference-lock.json, scripts/learning_hub_consumer.py, localized integration-contract and handoff in this directory; no new runtime or existing curriculum/validator mutation. Contract/handoff distinguish reference pin from future reviewed tooling/release; document exact CLI and examples as data only. T10–T12 (14C): discriminating tests/test_learning_hub_consumer.py and minimally necessary existing quality workflow adaptation if history is needed; no test quota; preserve 223 historical methods per runner and existing 63 steps, document any necessary additional step rather than hiding it. Real pinned snapshot, strict lock/schema/identity/path/size/timeout/relations, missing/extra/modified files, negative and repeat/rollback fixtures, no snapshot execution and no source mutation. Open PR Draft, record trilingual implementation, Codex on exact HEAD and read completed logs from all three OSs. T13–T14 (14D): separate independent audit and criteria AC-14.01–22, semantic parity, test effectiveness, real pin and evidence, HOLD on findings. T15 (14E): explicit guarded Ready/Codex/squash authorization, signed main, exact tree, parent, branch deletion and actual push/main CI; AC-14.23–24 only then. Each phase separate authorization; no automatic corrections or reruns.

## 6. Risk and evidence policy

Risks: mixed revision or trust confusion → full external lock and independently trusted code; path/mode/size attack → fail closed before writing; hidden schema drift → exact trusted schemas plus semantics; incomplete shallow history → explicit controlled checkout acquisition or HOLD; partial activation → validate before selection and synthetic rollback; inflated compatibility → preserve documentary labels and exact scope; coupling → future adapter review only. Preserve OBS-12.01/OBS-13.01, OBS-07.01/08.01, CI-06.03 coverage exception, two PS5.1 illustrative cases, CMD ver/file metadata rather than certutil invocation/localized banner reconstruction, scheduling documentary, no WSL/Git Bash/emulator credit, single-writer not hostile-concurrency sandbox, atime/runtime cache exclusions. No new native credit.

## 7. Acceptance criteria

- [ ] AC-14.01 Signed baseline and official Sprint 13 closure verified
- [ ] AC-14.02 Three specifications, scope, sources and phase separation
- [ ] AC-14.03 All 264 curricular paths preserved by SHA/mode; 255/252/240 historical subsets
- [ ] AC-14.04 Manifest 0.2.0 Standard 10/88/264, 88/0, exact kinds
- [ ] AC-14.05 75 assessment records, 8 projects, 120 intents/14 categories and distributions
- [ ] AC-14.06 Exact native IDs, explicit order, locale and typed associations; no invented mapping
- [ ] AC-14.07 External lock schema 1.0.0 strict shape, exact versions and 11 blob fields
- [ ] AC-14.08 Reference lock names real Sprint 13 pin and tree, not active or self-referential
- [ ] AC-14.09 Independent trusted tooling and schema bytes, no snapshot code execution
- [ ] AC-14.10 Raw Git object identity, no replacement/fetch/filter, fail closed on missing/mixed object
- [ ] AC-14.11 Full tree regular paths/modes/blob hashes, strict confinement and collision rejection
- [ ] AC-14.12 Bounded resource consumption, timeout, output and sanitized diagnostics
- [ ] AC-14.13 Isolated staging exact inventory; missing/extra/changed rejected; source preserved
- [ ] AC-14.14 Strict trusted manifest/catalog/schema and evidence-map semantic validation
- [ ] AC-14.15 Exact deterministic projections and internal reference validation
- [ ] AC-14.16 Quiz semantics, manual rubrics and execution classification preserved
- [ ] AC-14.17 Three localized integration contracts and handoffs; release/tooling/content distinctions
- [ ] AC-14.18 Real pinned positive, discriminating negatives, repeat and synthetic rollback
- [ ] AC-14.19 Historical 223 methods/runner and 63 steps retained; all native evidence and limitations
- [ ] AC-14.20 No registry/site/runtime/release activation or new native credit; ownership explicit
- [ ] AC-14.21 Actual completed three-OS CI, nominal comparisons and discriminating tests
- [ ] AC-14.22 Exact HEAD Codex PASS and independent Final Pre-Merge Audit
- [ ] AC-14.23 Explicit protected squash with signed main, exact tree/parent and branch deletion
- [ ] AC-14.24 Actual postmerge CI and official trilingual closure 24/24
