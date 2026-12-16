# Sprint 16 · Visual Identity

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Main `c2a9fd836f039998d2fcf50516a7ca3b32730a21` · Tree `eea883c402b65cde19d8d084d236c9fc8c4e4676` · Parent `5efb1615bc86330c8740594371e025d20c4ded6d` · Ruleset 28407104 · PR #16 MERGED · [Sprint 15 closure 7770864806](https://github.com/RamonRDR/terminal-cli-study-guide/pull/16#issuecomment-7770864806) · [push/main 49795490541](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/49795490541) attempt 1 SUCCESS, 852/852, 63/63.

## 1. Scope and normative sources

16A is a specification candidate only: no asset, README, curriculum, catalog, test or workflow change, no PR, release or integration. EN primary, PT-BR and ES parity; independent MIT guide. Normative sources read by title and version (private Drive URLs excluded): Brand Book v1.13, README Standard v1.16, Architecture & Integration v1.17, Master Checklist v1.3; constitution CONST-01–12; ADR 0001–0009. Approved references: Learning Hub parent mark V1 and the Git Study Guide V1 submark (22 approved exports), both public.

## 2. Approved direction

The maintainer approved the visual direction on 2026-12-16 from a proposal sheet (in chat). Parent-mark V1 geometry is preserved: hexagon, code braces, small code mark and open book. Only the central glyph and the accent change: a terminal prompt `>_` replaces the technology glyph. No third-party logo, no shell or vendor trademark, no implied endorsement. The proposal sheet is a direction, not a final export; 16B produces exports without redrawing the approved parent geometry.

| Token | Value | Use | Contrast (WCAG) |
| --- | --- | --- | --- |
| Terminal accent (dark) | `#17C964` (Brand Book candidate) | glyph, slogan on Deep Navy | 8.64:1 on `#06111F`; 6.69:1 on `#1F2937` |
| Terminal accent (light) | `#0E7A3C` (new, proposed) | glyph on light backgrounds | 4.96:1 on `#F1F5F9` |
| Hexagon on light | `#007F7A` (new, proposed) | frame and braces on light variant | 4.44:1 on `#F1F5F9` |
| Book on light | `#1F2937` Slate | book strokes on light variant | 13.40:1 on `#F1F5F9` |
| Shared | `#06111F`, `#F1F5F9`, `#00D0C9` (9.81:1 on navy), `#B7C9DA`, `#31475C` | parent tokens | unchanged |

`#17C964` alone fails on light backgrounds (2.00:1 on `#F1F5F9`), so it is never used for text or thin strokes on light surfaces. The two new tokens need explicit Brand Book acceptance before 16D; the Brand Book is not edited by this guide.

## 3. Asset inventory (16B target)

Paths follow the Brand Book: `docs/assets/learning-hub/` and `docs/assets/language-badges/`. 22 own exports, as in Git V1: horizontal logo (SVG/PNG); symbol dark, light, monochrome dark and monochrome light (SVG/PNG each); banner 1280 × 400; social preview 1280 × 640; card 640 × 400; study badges `study-terminal-{en,pt-br,es}` 207 × 34 (SVG/PNG). Copied byte-for-byte with source hashes, not redrawn: `badge-{en,pt-br,es}.svg`, `study-python-*.svg`, `study-git-*.svg`, `language-{en,pt-br,es}-v2.svg`. Localized asset README (EN/PT-BR/ES) with alt text, licence and authorship.

Card metrics from the manifest and catalogs only (no variable counts on permanent identity): 10 modules, 120 command intents, 8 projects, 36 quizzes. Recalculate if the catalog changes.

Divergence to settle in 16B: Brand Book lists the parent horizontal logo as 900 × 240; the approved Git submark uses 1000 × 300. Resolved in 16B: 1000 × 300, following the approved submark; exception recorded in the asset provenance. Light symbol: the existing parent tokens `#007D80` (4.52:1 on `#F1F5F9`) and `#06111F` replace the proposed `#007F7A` and `#1F2937`, following the Git V1 light symbol; `#0E7A3C` stays the only new token.

## 4. Technical rules

SVG is true vector: no embedded raster, scripts, animation, fonts or remote references; text as outlines (Inter, SIL OFL 1.1; fonts not versioned). Consistent viewBox, localized `<title>` alt text, safe area. PNG exported from the same SVG at native size. Check legibility at 24/32/64 px, dark and light themes, GitHub desktop and mobile. Masters, editable sources, review sheet, hashes and acceptance archived in the guide's Drive folder by the maintainer.

## 5. Tasks and gates

- 16A (this): specification; separate approval to start 16B.
- 16B: produce the 22 exports and copies on a dedicated branch, deterministic generator script kept out of CI unless approved; maintainer visual acceptance of the final sheet.
- 16C: validator for asset inventory, dimensions, SVG safety, hashes and alt-text parity; focused positive/negative tests; Draft PR.
- 16D: three-runner CI logs, Codex on exact HEAD, independent final audit.
- 16E: separately authorized guarded squash, post-merge CI and closure.

README presentation (banner placement, Learning Hub block, badges) is Sprint 17. Social preview configuration in Settings is a manual maintainer action before v1.0.0 (Sprint 18); preparing the file is not configuring it.

## 6. Acceptance criteria

All 24 criteria await phase-specific evidence; 16A does not mark them accepted.

| AC | Required evidence | State |
| --- | --- | --- |
| AC-16.01 | Signed baseline, Sprint 15 closure and protected governance verified; no drift. | PENDING |
| AC-16.02 | Norm versions, divergences and this specification in three locales. | PENDING |
| AC-16.03 | Maintainer acceptance of the direction and of the two new light tokens. | PENDING |
| AC-16.04 | Parent geometry preserved; only glyph and accent adapted. | PENDING |
| AC-16.05 | No third-party logo or implied endorsement; licence and authorship stated. | PENDING |
| AC-16.06 | WCAG AA for text and 3:1 for graphics in every variant; table of measured ratios. | PENDING |
| AC-16.07 | 22 own exports at exact dimensions. | PENDING |
| AC-16.08 | Copied shared badges byte-identical to recorded sources. | PENDING |
| AC-16.09 | SVG safety: vector only, no raster, script, animation, font or remote reference. | PENDING |
| AC-16.10 | PNGs derived from the approved SVGs; hashes recorded. | PENDING |
| AC-16.11 | Localized alt text and asset README parity EN/PT-BR/ES. | PENDING |
| AC-16.12 | Legibility at 24/32/64 px, light and dark. | PENDING |
| AC-16.13 | Card metrics equal to manifest and catalogs. | PENDING |
| AC-16.14 | Logo size divergence resolved and recorded. | PENDING |
| AC-16.15 | Maintainer visual acceptance of the final export sheet. | PENDING |
| AC-16.16 | Masters and review sheet archived privately; no private URL in the repository. | PENDING |
| AC-16.17 | Asset validator with discriminating positive and negative tests. | PENDING |
| AC-16.18 | Curriculum, catalogs, lock, contract 0.2.0 and Sprint 15 evidence unchanged. | PENDING |
| AC-16.19 | No paid service, mandatory AI or new mandatory tooling for learners. | PENDING |
| AC-16.20 | Findings ledger with severities; no silent exception. | PENDING |
| AC-16.21 | Exact candidate CI on three runners; 852 baseline executions preserved plus justified additions. | PENDING |
| AC-16.22 | Codex on exact HEAD, threads adjudicated, independent final audit. | PENDING |
| AC-16.23 | Separately authorized squash, signed main, exact tree, sole parent, branch deleted, ruleset unchanged. | PENDING |
| AC-16.24 | Push/main logs and trilingual closure 24/24; no release or Settings change. | PENDING |
