# Developer workflows

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Compare local development and diagnostic operations

## Scope

One entry per logical intent. Fixed fictional operands only. Output types describe intended shape, not captured results. Encoding, locale, errors and object semantics differ. No native compatibility is inferred from a name.

Related lessons and projects (lookup only): [Developer tool discovery](../../modules/m06/tool-discovery/README.md) · [Local application lifecycle](../../modules/m06/local-app/README.md) · [Git CLI context](../../modules/m06/git-cli-context/README.md) · [Structured data at the CLI](../../modules/m06/structured-data/README.md) · [Reproducible CLI workflows](../../modules/m06/reproducibility/README.md) · [Local Application Runner](../../projects/local-application-runner/README.md)

[Canonical catalog](../../curriculum/command-catalog.json) · [Technical specification](../../docs/specs/command-reference/README.md)

## Operations

### Inspect workspace layout (m08.developer-workflows.inspect-workspace)

Inspect the small fictional workspace before a developer command; verify cwd and expected file layout separately.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Disposable demo/ workspace; fixed app emits demo, demo.json object count=2, demo.csv name,count with quoted comma in name. Optional Git only in isolated repo without external helpers/network; Python optional.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.developer-workflows.inspect-workspace.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `pwd; ls demo`
  - Fixed operands: `ls demo`
  - Dependencies: `builtin`, `ls` · `tool`
  - Input: `workspace/structured-fixture` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-bash** · `m08.developer-workflows.inspect-workspace.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `pwd; ls demo`
  - Fixed operands: `ls demo`
  - Dependencies: `builtin`, `ls` · `tool`
  - Input: `workspace/structured-fixture` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-zsh** · `m08.developer-workflows.inspect-workspace.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `pwd; ls demo`
  - Fixed operands: `ls demo`
  - Dependencies: `builtin`, `ls` · `tool`
  - Input: `workspace/structured-fixture` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-cmd** · `m08.developer-workflows.inspect-workspace.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `cd & dir demo`
  - Fixed operands: `& dir demo`
  - Dependencies: `builtin` · `shell`
  - Input: `workspace/structured-fixture` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.developer-workflows.inspect-workspace.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Location; Get-ChildItem -LiteralPath demo`
  - Fixed operands: `Get-ChildItem -LiteralPath demo`
  - Dependencies: `Get-Location`, `Get-ChildItem` · `tool`
  - Input: `workspace/structured-fixture` · Output: `object`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.developer-workflows.inspect-workspace.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Location; Get-ChildItem -LiteralPath demo`
  - Fixed operands: `Get-ChildItem -LiteralPath demo`
  - Dependencies: `Get-Location`, `Get-ChildItem` · `tool`
  - Input: `workspace/structured-fixture` · Output: `object`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`

### Discover optional runtime (m08.developer-workflows.discover-runtime)

Discover an optional local Python runtime without installing it; presence or version does not prove application compatibility.

Details: Candidate discovery only: CMD where.exe also searches the current directory and PowerShell Get-Command without -CommandType Application can match other command kinds. Use the M06 trusted lookup before running anything.

Fixture: Disposable demo/ workspace; fixed app emits demo, demo.json object count=2, demo.csv name,count with quoted comma in name. Optional Git only in isolated repo without external helpers/network; Python optional.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.developer-workflows.discover-runtime.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `command -v python3`
  - Fixed operands: `-v python3`
  - Dependencies: `builtin` · `optional` · Optional; no installation required
  - Input: `workspace/structured-fixture` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-bash** · `m08.developer-workflows.discover-runtime.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `command -v python3`
  - Fixed operands: `-v python3`
  - Dependencies: `builtin` · `optional` · Optional; no installation required
  - Input: `workspace/structured-fixture` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-zsh** · `m08.developer-workflows.discover-runtime.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `command -v python3`
  - Fixed operands: `-v python3`
  - Dependencies: `builtin` · `optional` · Optional; no installation required
  - Input: `workspace/structured-fixture` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-cmd** · `m08.developer-workflows.discover-runtime.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `where.exe python.exe`
  - Fixed operands: `python.exe`
  - Dependencies: `where.exe` · `optional` · Optional; no installation required
  - Input: `workspace/structured-fixture` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.developer-workflows.discover-runtime.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Command python -ErrorAction Stop`
  - Fixed operands: `python -ErrorAction Stop`
  - Dependencies: `Get-Command` · `optional` · Optional; no installation required
  - Input: `workspace/structured-fixture` · Output: `object:CommandInfo`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.developer-workflows.discover-runtime.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Command python -ErrorAction Stop`
  - Fixed operands: `python -ErrorAction Stop`
  - Dependencies: `Get-Command` · `optional` · Optional; no installation required
  - Input: `workspace/structured-fixture` · Output: `object:CommandInfo`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`

### Run local application (m08.developer-workflows.run-local-app)

Run a fixed fictional local application only after reviewing its contents; Python is optional and a shell-only fixture can be used instead.

Details: Primary variant shell-only; optional Python supplement documented in M07 P06, no Python requirement.

Fixture: Disposable demo/ workspace; fixed app emits demo, demo.json object count=2, demo.csv name,count with quoted comma in name. Optional Git only in isolated repo without external helpers/network; Python optional.

Effect: Runs or controls a bounded owned child.

Safety: Use reviewed fixed fictional worker, retain identity/handle, bound runtime and output, confirm exit and cleanup. Never stop by arbitrary PID.

- **ubuntu-bash** · `m08.developer-workflows.run-local-app.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `bash ./demo.sh`
  - Fixed operands: `./demo.sh`
  - Dependencies: `bash` · `tool`
  - Input: `workspace/structured-fixture` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-bash** · `m08.developer-workflows.run-local-app.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `bash ./demo.sh`
  - Fixed operands: `./demo.sh`
  - Dependencies: `bash` · `tool`
  - Input: `workspace/structured-fixture` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-zsh** · `m08.developer-workflows.run-local-app.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `zsh ./demo.zsh`
  - Fixed operands: `./demo.zsh`
  - Dependencies: `zsh` · `tool`
  - Input: `workspace/structured-fixture` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-cmd** · `m08.developer-workflows.run-local-app.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `cmd.exe /d /c demo.cmd`
  - Fixed operands: `/d /c demo.cmd`
  - Dependencies: `cmd.exe` · `tool`
  - Input: `workspace/structured-fixture` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.developer-workflows.run-local-app.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `powershell.exe -NoProfile -File .\demo.ps1`
  - Fixed operands: `-NoProfile -File .\demo.ps1`
  - Dependencies: `powershell.exe` · `tool`
  - Input: `workspace/structured-fixture` · Output: `text`
  - Outcome / error: Inspect immediate LASTEXITCODE for native executable; text output is not a PowerShell error record.
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.developer-workflows.run-local-app.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `pwsh -NoProfile -File .\demo.ps1`
  - Fixed operands: `-NoProfile -File .\demo.ps1`
  - Dependencies: `pwsh` · `tool`
  - Input: `workspace/structured-fixture` · Output: `text`
  - Outcome / error: Inspect immediate LASTEXITCODE for native executable; text output is not a PowerShell error record.
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`

### Inspect Git status (m08.developer-workflows.inspect-git-status)

Inspect a disposable local Git repository without network access; Git is optional, not a learner requirement.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Disposable demo/ workspace; fixed app emits demo, demo.json object count=2, demo.csv name,count with quoted comma in name. Optional Git only in isolated repo without external helpers/network; Python optional.

Effect: Inspects working-tree and staged state; Git may refresh cached index metadata, so no byte-level no-write guarantee. Output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.developer-workflows.inspect-git-status.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `git status --short`
  - Fixed operands: `status --short`
  - Dependencies: `git` · `optional` · Optional; no installation required
  - Input: `workspace/structured-fixture` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-bash** · `m08.developer-workflows.inspect-git-status.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `git status --short`
  - Fixed operands: `status --short`
  - Dependencies: `git` · `optional` · Optional; no installation required
  - Input: `workspace/structured-fixture` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-zsh** · `m08.developer-workflows.inspect-git-status.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `git status --short`
  - Fixed operands: `status --short`
  - Dependencies: `git` · `optional` · Optional; no installation required
  - Input: `workspace/structured-fixture` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-cmd** · `m08.developer-workflows.inspect-git-status.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `git status --short`
  - Fixed operands: `status --short`
  - Dependencies: `git` · `optional` · Optional; no installation required
  - Input: `workspace/structured-fixture` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.developer-workflows.inspect-git-status.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `git status --short`
  - Fixed operands: `status --short`
  - Dependencies: `git` · `optional` · Optional; no installation required
  - Input: `workspace/structured-fixture` · Output: `text`
  - Outcome / error: Inspect immediate LASTEXITCODE for native executable; text output is not a PowerShell error record.
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.developer-workflows.inspect-git-status.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `git status --short`
  - Fixed operands: `status --short`
  - Dependencies: `git` · `optional` · Optional; no installation required
  - Input: `workspace/structured-fixture` · Output: `text`
  - Outcome / error: Inspect immediate LASTEXITCODE for native executable; text output is not a PowerShell error record.
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`

### Inspect Git diff (m08.developer-workflows.inspect-git-diff)

Inspect the unstaged change to a known fictional tracked file in the disposable repository; no external diff driver.

Details: External diff and textconv are disabled, but a configured pager is not; run with git --no-pager or verify that no pager or other external helper is configured, as in M06.

Fixture: Disposable demo/ workspace; fixed app emits demo, demo.json object count=2, demo.csv name,count with quoted comma in name. Optional Git only in isolated repo without external helpers/network; Python optional.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.developer-workflows.inspect-git-diff.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `git diff --no-ext-diff --no-textconv -- note.txt`
  - Fixed operands: `diff --no-ext-diff --no-textconv -- note.txt`
  - Dependencies: `git` · `optional` · Optional; no installation required
  - Input: `workspace/structured-fixture` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-bash** · `m08.developer-workflows.inspect-git-diff.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `git diff --no-ext-diff --no-textconv -- note.txt`
  - Fixed operands: `diff --no-ext-diff --no-textconv -- note.txt`
  - Dependencies: `git` · `optional` · Optional; no installation required
  - Input: `workspace/structured-fixture` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-zsh** · `m08.developer-workflows.inspect-git-diff.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `git diff --no-ext-diff --no-textconv -- note.txt`
  - Fixed operands: `diff --no-ext-diff --no-textconv -- note.txt`
  - Dependencies: `git` · `optional` · Optional; no installation required
  - Input: `workspace/structured-fixture` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-cmd** · `m08.developer-workflows.inspect-git-diff.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `git diff --no-ext-diff --no-textconv -- note.txt`
  - Fixed operands: `diff --no-ext-diff --no-textconv -- note.txt`
  - Dependencies: `git` · `optional` · Optional; no installation required
  - Input: `workspace/structured-fixture` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.developer-workflows.inspect-git-diff.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `git diff --no-ext-diff --no-textconv -- note.txt`
  - Fixed operands: `diff --no-ext-diff --no-textconv -- note.txt`
  - Dependencies: `git` · `optional` · Optional; no installation required
  - Input: `workspace/structured-fixture` · Output: `text`
  - Outcome / error: Inspect immediate LASTEXITCODE for native executable; text output is not a PowerShell error record.
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.developer-workflows.inspect-git-diff.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `git diff --no-ext-diff --no-textconv -- note.txt`
  - Fixed operands: `diff --no-ext-diff --no-textconv -- note.txt`
  - Dependencies: `git` · `optional` · Optional; no installation required
  - Input: `workspace/structured-fixture` · Output: `text`
  - Outcome / error: Inspect immediate LASTEXITCODE for native executable; text output is not a PowerShell error record.
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`

### Inspect JSON data (m08.developer-workflows.inspect-json)

Inspect the structured field count from a small valid fictional JSON object; a textual match is not a JSON parser.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Disposable demo/ workspace; fixed app emits demo, demo.json object count=2, demo.csv name,count with quoted comma in name. Optional Git only in isolated repo without external helpers/network; Python optional.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.developer-workflows.inspect-json.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `python3 -c "import json; print(json.load(open('demo.json', encoding='utf-8'))['count'])"`
  - Fixed operands: `-c "import json; print(json.load(open('demo.json', encoding='utf-8'))['count'])"`
  - Dependencies: `python3` · `optional` · Optional; no installation required
  - Input: `workspace/structured-fixture` · Output: `text:number`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-bash** · `m08.developer-workflows.inspect-json.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `python3 -c "import json; print(json.load(open('demo.json', encoding='utf-8'))['count'])"`
  - Fixed operands: `-c "import json; print(json.load(open('demo.json', encoding='utf-8'))['count'])"`
  - Dependencies: `python3` · `optional` · Optional; no installation required
  - Input: `workspace/structured-fixture` · Output: `text:number`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-zsh** · `m08.developer-workflows.inspect-json.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `python3 -c "import json; print(json.load(open('demo.json', encoding='utf-8'))['count'])"`
  - Fixed operands: `-c "import json; print(json.load(open('demo.json', encoding='utf-8'))['count'])"`
  - Dependencies: `python3` · `optional` · Optional; no installation required
  - Input: `workspace/structured-fixture` · Output: `text:number`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-cmd** · `m08.developer-workflows.inspect-json.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `python -c "import json; print(json.load(open('demo.json', encoding='utf-8'))['count'])"`
  - Fixed operands: `-c "import json; print(json.load(open('demo.json', encoding='utf-8'))['count'])"`
  - Dependencies: `python` · `optional` · Optional; no installation required
  - Input: `workspace/structured-fixture` · Output: `text:number`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.developer-workflows.inspect-json.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `(Get-Content -LiteralPath demo.json -Raw | ConvertFrom-Json).count`
  - Fixed operands: `-LiteralPath demo.json -Raw | ConvertFrom-Json).count`
  - Dependencies: `Get-Content`, `ConvertFrom-Json` · `tool`
  - Input: `workspace/structured-fixture` · Output: `object`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.developer-workflows.inspect-json.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `(Get-Content -LiteralPath demo.json -Raw | ConvertFrom-Json).count`
  - Fixed operands: `-LiteralPath demo.json -Raw | ConvertFrom-Json).count`
  - Dependencies: `Get-Content`, `ConvertFrom-Json` · `tool`
  - Input: `workspace/structured-fixture` · Output: `object`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`

### Inspect CSV data (m08.developer-workflows.inspect-csv)

Inspect named fields in fictional CSV including a quoted comma; splitting on comma is not a CSV parser.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Disposable demo/ workspace; fixed app emits demo, demo.json object count=2, demo.csv name,count with quoted comma in name. Optional Git only in isolated repo without external helpers/network; Python optional.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.developer-workflows.inspect-csv.ubuntu-bash` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-bash** · `m08.developer-workflows.inspect-csv.macos-bash` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-zsh** · `m08.developer-workflows.inspect-csv.macos-zsh` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-cmd** · `m08.developer-workflows.inspect-csv.windows-cmd` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.developer-workflows.inspect-csv.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Import-Csv -LiteralPath demo.csv`
  - Fixed operands: `-LiteralPath demo.csv`
  - Dependencies: `Import-Csv` · `tool`
  - Input: `workspace/structured-fixture` · Output: `object:PSCustomObject`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.developer-workflows.inspect-csv.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Import-Csv -LiteralPath demo.csv`
  - Fixed operands: `-LiteralPath demo.csv`
  - Dependencies: `Import-Csv` · `tool`
  - Input: `workspace/structured-fixture` · Output: `object:PSCustomObject`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`

### Record reproducibility context (m08.developer-workflows.record-reproducibility)

Record the working directory and selected shell version locally; redact personal paths and record exact external tool versions separately.

Details: CMD ver reports the Windows operating-system version, not an independent version of the shell executable; record the trusted executable identity separately if needed.

Fixture: Disposable demo/ workspace; fixed app emits demo, demo.json object count=2, demo.csv name,count with quoted comma in name. Optional Git only in isolated repo without external helpers/network; Python optional.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.developer-workflows.record-reproducibility.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `pwd; bash --version`
  - Fixed operands: `bash --version`
  - Dependencies: `builtin`, `bash` · `tool`
  - Input: `workspace/structured-fixture` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-bash** · `m08.developer-workflows.record-reproducibility.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `pwd; bash --version`
  - Fixed operands: `bash --version`
  - Dependencies: `builtin`, `bash` · `tool`
  - Input: `workspace/structured-fixture` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-zsh** · `m08.developer-workflows.record-reproducibility.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `pwd; zsh --version`
  - Fixed operands: `zsh --version`
  - Dependencies: `builtin`, `zsh` · `tool`
  - Input: `workspace/structured-fixture` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-cmd** · `m08.developer-workflows.record-reproducibility.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `cd & ver`
  - Fixed operands: `& ver`
  - Dependencies: `builtin` · `shell`
  - Input: `workspace/structured-fixture` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.developer-workflows.record-reproducibility.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Location; $PSVersionTable.PSVersion`
  - Fixed operands: `$PSVersionTable.PSVersion`
  - Dependencies: `Get-Location` · `tool`
  - Input: `workspace/structured-fixture` · Output: `object`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.developer-workflows.record-reproducibility.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Location; $PSVersionTable.PSVersion`
  - Fixed operands: `$PSVersionTable.PSVersion`
  - Dependencies: `Get-Location` · `tool`
  - Input: `workspace/structured-fixture` · Output: `object`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m06.tool-discovery` · `lookup-only`

## Navigation

[Guide](../../README.md) · [Previous](../scripting-control/README.md)
