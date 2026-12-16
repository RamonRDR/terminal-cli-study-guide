# Junior quizzes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Assess foundational command and safety knowledge

## Prerequisites

[Safe practice workspace](../../modules/m00/safe-workspace/README.md)

## Instructions

Answer before consulting the public answer key. Each correct answer earns one point, otherwise zero; report x/12. Single-choice answers are stable option IDs, Boolean answers are actual true/false values, and text answers match an accepted string exactly. No shell execution, AI grading or career certification is implied.

## Questions

### QJ01 · Distinguish terminal, shell and OS

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [Terminal, shell and CLI](../../modules/m00/terminal-concepts/README.md)

Which statement distinguishes terminal, shell and OS?

- A. Terminal is the OS.
- B. Terminal provides the interface, shell interprets commands, OS manages resources.
- C. Shell is only the window.
- D. CLI requires graphics.

### QJ02 · Identify the actual shell, not its emulator

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [Choosing a shell](../../modules/m00/shell-selection/README.md)

A Windows Terminal tab is open. How do you distinguish Windows PowerShell 5.1 from PowerShell 7?

- A. Color scheme.
- B. Terminal application name.
- C. Current folder.
- D. Inspect actual shell version and executable identity.

### QJ03 · Identify command, option and argument

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [Command anatomy](../../modules/m00/command-anatomy/README.md)

In Bash, identify command, option and path operand in `ls -l notes`, respectively.

- A. `ls`, `-l`, `notes`
- B. `notes`, `ls`, `-l`
- C. `-l`, `notes`, `ls`
- D. All three are commands.

### QJ04 · Predict a literal path with spaces in a named shell

Difficulty: Intermediate · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [Quoting and escaping](../../modules/m00/quoting-escaping/README.md)

In Bash, with verified `cat` and a regular lab file `task note.txt`, which spelling sends one literal filename without expansion?

- A. `cat task note.txt`
- B. `cat task*`
- C. `cat 'task note.txt'`
- D. `cat '$filename'`

### QJ05 · Resolve a relative path from a fictional cwd

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [Paths and locations](../../modules/m01/paths/README.md)

Fictional POSIX cwd is `/lab/data`, without links. Where does `../notes` resolve?

- A. `/lab/data/notes`
- B. `/lab/data`
- C. `/notes`
- D. `/lab/notes`

### QJ06 · Distinguish hidden names and Windows attributes

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [Directory listing](../../modules/m01/listing/README.md)

Which correctly compares POSIX dotfiles and Windows Hidden attributes?

- A. All dotfiles have Windows Hidden.
- B. Leading dot is a POSIX naming convention; Windows Hidden is metadata.
- C. Name alone proves Windows attribute.
- D. Hidden files cannot be listed.

### QJ07 · Choose a verified, non-overwriting copy

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [Copying and moving](../../modules/m01/copy-move/README.md)

A verified regular source has an unexpected existing copy destination. What is safe?

- A. Stop; inspect conflict and verify a separate absent destination.
- B. Force overwrite.
- C. Automatically delete destination.
- D. Copy to every nearby directory.

### QJ08 · Distinguish append from overwrite without touching input

Difficulty: Intermediate · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [Redirection](../../modules/m02/redirection/README.md)

In Bash, verified private `out.txt` contains one line. Which operator appends stdout without touching input `records.txt`?

- A. `> out.txt`
- B. `< out.txt`
- C. `>> out.txt`
- D. `> records.txt`

### QJ09 · Judge whether an unexpected directory is a safe deletion target

Difficulty: Foundational · Recommended seniority: Junior · Format: True or false.

Curriculum references: [Safe deletion](../../modules/m01/delete-safely/README.md)

A disposable file path unexpectedly resolves to a directory. It is safe to pass it to a deletion command without checks.

Choose a Boolean value: true or false.

### QJ10 · Recognize why full environment dumps expose secrets

Difficulty: Foundational · Recommended seniority: Junior · Format: True or false.

Curriculum references: [Environment variables](../../modules/m03/environment/README.md)

A complete environment dump can expose credentials even when only one fictional marker is needed.

Choose a Boolean value: true or false.

### QJ11 · Return the exact observed child status token

Difficulty: Foundational · Recommended seniority: Junior · Format: Exact text.

Curriculum references: [Exit status](../../modules/m00/exit-status/README.md)

A Bash subshell `(exit 7)` completes. Enter the immediate `$?` decimal token, no whitespace.

Enter only the exact requested text (case-sensitive, no implicit trimming or type conversion).

### QJ12 · Return the exact fixed help/discovery command in a specified shell

Difficulty: Foundational · Recommended seniority: Junior · Format: Exact text.

Curriculum references: [Help and command discovery](../../command-reference/command-discovery/README.md)

Enter the exact Bash fixed M08 discovery command: `command` with option `-v` and operand `printf`, single ASCII spaces, no outer quotes.

Enter only the exact requested text (case-sensitive, no implicit trimming or type conversion).

## Answer key

**QJ01 · Answer:** B.

B separates interface, interpreter and resources. A confuses interface with OS; C confuses shell with emulator; D incorrectly requires graphics.

**QJ02 · Answer:** D.

D checks the interpreter; `$PSVersionTable.PSVersion` reports its version. A is cosmetic; B identifies emulator; C identifies location.

**QJ03 · Answer:** A.

A identifies the command name, long-list option and path operand; whether ls resolves to an executable, alias or function depends on the shell. B makes the path the command; C makes the option the command; D ignores argument roles.

**QJ04 · Answer:** C.

C groups the literal name. A splits into two arguments; B expands a glob; D supplies literal `$filename`, not the name. CMD quoting differs.

**QJ05 · Answer:** D.

D moves one parent then selects notes. A omits parent; C moves two levels; B omits child. This does not prove existence or permission.

**QJ06 · Answer:** B.

B distinguishes naming from metadata. A and C infer attributes from names; D ignores explicit listing options.

**QJ07 · Answer:** A.

A preserves the unexpected entry; verify copied bytes after approved copy. B destroys prior data; C deletes an unverified item; D expands scope.

**QJ08 · Answer:** C.

C appends to verified output. A truncates; B redirects input; D risks truncating source. Encoding rules differ by shell.

**QJ09 · Answer:** false.

False: stop and preserve the target; CMD `del` may act on directory contents. True ignores type and ownership.

**QJ10 · Answer:** true.

True: unrelated variables may contain secrets; use a fictional allowlist in a disposable child. False assumes inherited values are safe.

**QJ11 · Answer:** `7`.

The child explicitly exits 7; capture immediately. `0` and `True` do not represent this status; it does not diagnose a cause.

**QJ12 · Answer:** `command -v printf`.

This documented invocation observes resolution, not trusted identity or cross-shell certification. Other spellings may work but are not the requested exact transcription.

## Navigation

[Guide](../../README.md) · [Next: Mid-level quizzes](../mid/README.md)
