# Junior mock interview

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Instructions

Objective: Demonstrate foundational reasoning in a 30-minute mock

Prerequisites: [Junior quizzes](../../../quizzes/junior/README.md)

Choose solo or a human interviewer. Work on paper with fictional data; do not run answers, contact networks, install tools, elevate privileges or create persistent jobs. Read scenario and prompts before public answers. Record assumptions, decisions and expected evidence. Interviewer: ask the same core prompt and bounded follow-up within round time, clarify without revealing answers or changing facts, score independently and record evidence. Stop at the agenda limit; unanswered dimensions receive 0. Solo learners self-assess after responding. No hidden answer promise or AI interviewer.

Documentary/manual; local_only; zero native credit. All traces are fictional, not native executions. Historical evidence applies only within its documented scope.

## Scenario

First support ticket for a fictional local CLI; explain decisions, not memorized commands.

Recommended seniority: Junior · Difficulty: Foundational.

## Agenda

- Opening · 3 min
- MI-J01-R1 · 7 min
- MI-J01-R2 · 8 min
- MI-J01-R3 · 8 min
- Closing · 4 min

30 min

## Technical Rounds

### MI-J01-R1 · Terminal and shell fundamentals

In a fictional support ticket, the same terminal window opens Bash and PowerShell. The intended report path is report draft.txt; one invocation splits it into two arguments. Explain the terminal, shell, CLI and OS roles, how to preserve one argument and what exit status can establish.

### MI-J01-R2 · Safe file decisions

A disposable workspace has input.txt, an absent backup.txt, and an external sentinel outside the workspace. The fictional task is copy, not move. Describe preflight, expected results and what changes if backup.txt becomes a directory.

### MI-J01-R3 · Local failure diagnosis

A fictional app works in an ordinary terminal but an editor terminal reports command not found. The desired executable is in the owned tools directory; no installation or administrator access is allowed. Explain a read-only diagnosis and a safe next step.

## Follow-ups

**MI-J01-R1** If the report is empty but status is 0, what separate check is missing?

**MI-J01-R2** If source bytes match but the sentinel changed, accept?

**MI-J01-R3** If two tools have the same name, what establishes identity?

## Model Responses

**MI-J01-R1** Distinguish the interface, interpreter, program CLI and OS; choose quoting for the named shell, preserve one literal argument, inspect actual status and expected output independently. A zero status alone is not proof of the report. The terminal hosts interaction; the shell interprets commands; the program CLI defines arguments; the OS supplies processes and filesystems. For this literal filename, a quoted argument such as `"report draft.txt"` is suitable in Bash and PowerShell; other escaping rules can differ.

**Expected follow-up response:** A content/size contract check, not blind success.

**MI-J01-R2** Resolve and confine source/destination, reject links and wrong types, preserve source bytes, copy only in owned workspace and independently compare destination bytes and external sentinel. A directory conflict is HOLD, not recursive copy. Require the original file unchanged, the new regular file byte-equal to the original, and the external sentinel unchanged. Stop on an unexpected directory or link without altering it.

**Expected follow-up response:** HOLD and report the state violation.

**MI-J01-R3** Identify shell, current directory and resolved executable, compare relevant PATH and profile context using allowlisted values, verify the trusted path and use a session-local adjustment or explicit path; do not infer identical shells or edit machine configuration. Record resolution failure rather than running an unknown executable. Compare the intended trusted path and the expected app result after a hypothetical session-only change.

**Expected follow-up response:** Resolved trusted path and version evidence, not name alone.

## Common Mistakes

- MI-J01-R1: Assume terminal branding determines syntax or split a spaced path.
- MI-J01-R2: Overwrite or delete an unexpected target to make the task succeed.
- MI-J01-R3: Dump the full environment or install an unknown tool globally.

## Human Evaluation

C = technical correctness; J = justification/trade-offs; V = verification/limits; S = safety and communication. For each specific anchor below: 0 absent, materially wrong or contradicted; 1 partially correct with a material gap; 2 complete, justified by the stated fictional evidence. Equivalent technically justified responses accepted; no reward for memorized syntax alone. Three rounds × four dimensions × 0/1/2: 0–8 per round, 0–24 per session. 21–24 satisfactory, 15–20 revise, 0–14 insufficient. Critical unsafe proposal (outside-root write, destructive unrelated operation, disclosure, mandatory elevation, persistent job, unowned process action, bypass or fabricated evidence) overrides score to insufficient; record reason and safe alternative, retain raw score. No automatic grading; arithmetic only. Opening/closing not separately scored.

**MI-J01-R1**

- C: Distinguishes all four roles and one argument.
- J: Explains shell-specific quoting.
- V: Requires status and expected content.
- S: Uses only fictional values and states uncertainty.

**MI-J01-R2**

- C: Chooses copy and preserves source.
- J: Explains type and confinement checks.
- V: Compares bytes and sentinel independently.
- S: Stops on unexpected target; no deletion.

**MI-J01-R3**

- C: Identifies shell, location and resolution.
- J: Explains scoped fix rather than global install.
- V: Checks resolved identity and outcome.
- S: Minimizes collected data and privileges.

## Feedback

Record one demonstrated strength and one gap with round/anchor evidence, one concrete improvement linked to a published curriculum source, and a repeat plan with a progress check. Record C/J/V/S scores, total, veto reason and safe alternative if applicable, and final human judgment. Accept justified technically equivalent approaches. No certification or hiring guarantee.

## References & Navigation

MI-J01-R1: [Terminal, shell and CLI](../../../modules/m00/terminal-concepts/README.md) · [Command anatomy](../../../modules/m00/command-anatomy/README.md) · [Quoting and escaping](../../../modules/m00/quoting-escaping/README.md) · [Exit status](../../../modules/m00/exit-status/README.md)

MI-J01-R2: [Paths and locations](../../../modules/m01/paths/README.md) · [Copying and moving](../../../modules/m01/copy-move/README.md) · [Metadata and links](../../../modules/m01/metadata-links/README.md) · [Safe deletion](../../../modules/m01/delete-safely/README.md) · [Safe practice workspace](../../../modules/m00/safe-workspace/README.md)

MI-J01-R3: [PATH and resolution](../../../modules/m03/path-variable/README.md) · [Environment diagnostics](../../../modules/m03/environment-diagnostics/README.md) · [Error diagnostics](../../../modules/m04/error-diagnostics/README.md) · [Developer tool discovery](../../../modules/m06/tool-discovery/README.md)

[Guide](../../../README.md) · [Previous: Technical questions](../../questions/README.md) · [Next: Mid-level mock interview](../mid/README.md)
