# Fluxos de desenvolvimento

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar operações de desenvolvimento local e diagnóstico

## Escopo

Uma entrada por intenção lógica. Só operandos fictícios fixos. Tipos de saída descrevem forma pretendida, não resultados capturados. Encoding, locale, erros e objetos diferem. Nenhuma compatibilidade nativa inferida pelo nome.

Aulas e projetos relacionados (apenas consulta): [Descoberta de ferramentas](../../modules/m06/tool-discovery/README.pt-BR.md) · [Ciclo de aplicação local](../../modules/m06/local-app/README.pt-BR.md) · [Contexto da CLI do Git](../../modules/m06/git-cli-context/README.pt-BR.md) · [Dados estruturados na CLI](../../modules/m06/structured-data/README.pt-BR.md) · [Fluxos CLI reproduzíveis](../../modules/m06/reproducibility/README.pt-BR.md) · [Executor de aplicação local](../../projects/local-application-runner/README.pt-BR.md)

[Catálogo canônico](../../curriculum/command-catalog.json) · [Especificação técnica](../../docs/specs/command-reference/README.pt-BR.md)

## Operações

### Consultar estrutura do workspace (m08.developer-workflows.inspect-workspace)

Consulte workspace fictício pequeno antes de comando dev; confira cwd e estrutura esperada separadamente.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Workspace demo/ descartável; app fixo emite demo, demo.json objeto count=2, demo.csv name,count com vírgula entre aspas no nome. Git opcional só repo isolado sem helpers externos/rede; Python opcional.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.developer-workflows.inspect-workspace.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `pwd; ls demo`
  - Operandos fixos: `ls demo`
  - Dependências: `builtin`, `ls` · `tool`
  - Entrada: `workspace/structured-fixture` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-bash** · `m08.developer-workflows.inspect-workspace.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `pwd; ls demo`
  - Operandos fixos: `ls demo`
  - Dependências: `builtin`, `ls` · `tool`
  - Entrada: `workspace/structured-fixture` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-zsh** · `m08.developer-workflows.inspect-workspace.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `pwd; ls demo`
  - Operandos fixos: `ls demo`
  - Dependências: `builtin`, `ls` · `tool`
  - Entrada: `workspace/structured-fixture` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-cmd** · `m08.developer-workflows.inspect-workspace.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `cd & dir demo`
  - Operandos fixos: `& dir demo`
  - Dependências: `builtin` · `shell`
  - Entrada: `workspace/structured-fixture` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.developer-workflows.inspect-workspace.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Location; Get-ChildItem -LiteralPath demo`
  - Operandos fixos: `Get-ChildItem -LiteralPath demo`
  - Dependências: `Get-Location`, `Get-ChildItem` · `tool`
  - Entrada: `workspace/structured-fixture` · Saída: `object`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.developer-workflows.inspect-workspace.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Location; Get-ChildItem -LiteralPath demo`
  - Operandos fixos: `Get-ChildItem -LiteralPath demo`
  - Dependências: `Get-Location`, `Get-ChildItem` · `tool`
  - Entrada: `workspace/structured-fixture` · Saída: `object`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`

### Descobrir runtime opcional (m08.developer-workflows.discover-runtime)

Descubra runtime Python local opcional sem instalar; presença ou versão não prova compatibilidade da aplicação.

Detalhes: Somente descoberta de candidatos: where.exe no CMD também pesquisa o diretório atual e Get-Command no PowerShell sem -CommandType Application pode casar outros tipos de comando. Use a consulta confiável do M06 antes de executar algo.

Fixture: Workspace demo/ descartável; app fixo emite demo, demo.json objeto count=2, demo.csv name,count com vírgula entre aspas no nome. Git opcional só repo isolado sem helpers externos/rede; Python opcional.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.developer-workflows.discover-runtime.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `command -v python3`
  - Operandos fixos: `-v python3`
  - Dependências: `builtin` · `optional` · Opcional; instalação não exigida
  - Entrada: `workspace/structured-fixture` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-bash** · `m08.developer-workflows.discover-runtime.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `command -v python3`
  - Operandos fixos: `-v python3`
  - Dependências: `builtin` · `optional` · Opcional; instalação não exigida
  - Entrada: `workspace/structured-fixture` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-zsh** · `m08.developer-workflows.discover-runtime.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `command -v python3`
  - Operandos fixos: `-v python3`
  - Dependências: `builtin` · `optional` · Opcional; instalação não exigida
  - Entrada: `workspace/structured-fixture` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-cmd** · `m08.developer-workflows.discover-runtime.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `where.exe python.exe`
  - Operandos fixos: `python.exe`
  - Dependências: `where.exe` · `optional` · Opcional; instalação não exigida
  - Entrada: `workspace/structured-fixture` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.developer-workflows.discover-runtime.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Command python -ErrorAction Stop`
  - Operandos fixos: `python -ErrorAction Stop`
  - Dependências: `Get-Command` · `optional` · Opcional; instalação não exigida
  - Entrada: `workspace/structured-fixture` · Saída: `object:CommandInfo`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.developer-workflows.discover-runtime.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Command python -ErrorAction Stop`
  - Operandos fixos: `python -ErrorAction Stop`
  - Dependências: `Get-Command` · `optional` · Opcional; instalação não exigida
  - Entrada: `workspace/structured-fixture` · Saída: `object:CommandInfo`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`

### Executar aplicação local (m08.developer-workflows.run-local-app)

Execute aplicação local fictícia fixa após revisar conteúdo; Python é opcional e fixture só shell pode substituí-la.

Detalhes: Variante principal só shell; suplemento Python opcional documentado em M07 P06, sem requisito Python.

Fixture: Workspace demo/ descartável; app fixo emite demo, demo.json objeto count=2, demo.csv name,count com vírgula entre aspas no nome. Git opcional só repo isolado sem helpers externos/rede; Python opcional.

Efeito: Executa ou controla filho próprio limitado.

Segurança: Use worker fixo fictício revisado, retenha identidade/handle, limite tempo e saída, confirme término e limpeza. Nunca encerre por PID arbitrário.

- **ubuntu-bash** · `m08.developer-workflows.run-local-app.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `bash ./demo.sh`
  - Operandos fixos: `./demo.sh`
  - Dependências: `bash` · `tool`
  - Entrada: `workspace/structured-fixture` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-bash** · `m08.developer-workflows.run-local-app.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `bash ./demo.sh`
  - Operandos fixos: `./demo.sh`
  - Dependências: `bash` · `tool`
  - Entrada: `workspace/structured-fixture` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-zsh** · `m08.developer-workflows.run-local-app.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `zsh ./demo.zsh`
  - Operandos fixos: `./demo.zsh`
  - Dependências: `zsh` · `tool`
  - Entrada: `workspace/structured-fixture` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-cmd** · `m08.developer-workflows.run-local-app.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `cmd.exe /d /c demo.cmd`
  - Operandos fixos: `/d /c demo.cmd`
  - Dependências: `cmd.exe` · `tool`
  - Entrada: `workspace/structured-fixture` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.developer-workflows.run-local-app.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `powershell.exe -NoProfile -File .\demo.ps1`
  - Operandos fixos: `-NoProfile -File .\demo.ps1`
  - Dependências: `powershell.exe` · `tool`
  - Entrada: `workspace/structured-fixture` · Saída: `text`
  - Resultado / erro: Confira LASTEXITCODE imediato de executável nativo; saída textual não é registro de erro PowerShell.
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.developer-workflows.run-local-app.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `pwsh -NoProfile -File .\demo.ps1`
  - Operandos fixos: `-NoProfile -File .\demo.ps1`
  - Dependências: `pwsh` · `tool`
  - Entrada: `workspace/structured-fixture` · Saída: `text`
  - Resultado / erro: Confira LASTEXITCODE imediato de executável nativo; saída textual não é registro de erro PowerShell.
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`

### Consultar estado Git (m08.developer-workflows.inspect-git-status)

Consulte repositório Git local descartável sem rede; Git é opcional, não requisito do aluno.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Workspace demo/ descartável; app fixo emite demo, demo.json objeto count=2, demo.csv name,count com vírgula entre aspas no nome. Git opcional só repo isolado sem helpers externos/rede; Python opcional.

Efeito: Inspeciona estado do working tree e do stage; o Git pode atualizar metadados em cache do índice, então não há garantia de nenhuma escrita. Saída pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.developer-workflows.inspect-git-status.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `git status --short`
  - Operandos fixos: `status --short`
  - Dependências: `git` · `optional` · Opcional; instalação não exigida
  - Entrada: `workspace/structured-fixture` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-bash** · `m08.developer-workflows.inspect-git-status.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `git status --short`
  - Operandos fixos: `status --short`
  - Dependências: `git` · `optional` · Opcional; instalação não exigida
  - Entrada: `workspace/structured-fixture` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-zsh** · `m08.developer-workflows.inspect-git-status.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `git status --short`
  - Operandos fixos: `status --short`
  - Dependências: `git` · `optional` · Opcional; instalação não exigida
  - Entrada: `workspace/structured-fixture` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-cmd** · `m08.developer-workflows.inspect-git-status.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `git status --short`
  - Operandos fixos: `status --short`
  - Dependências: `git` · `optional` · Opcional; instalação não exigida
  - Entrada: `workspace/structured-fixture` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.developer-workflows.inspect-git-status.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `git status --short`
  - Operandos fixos: `status --short`
  - Dependências: `git` · `optional` · Opcional; instalação não exigida
  - Entrada: `workspace/structured-fixture` · Saída: `text`
  - Resultado / erro: Confira LASTEXITCODE imediato de executável nativo; saída textual não é registro de erro PowerShell.
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.developer-workflows.inspect-git-status.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `git status --short`
  - Operandos fixos: `status --short`
  - Dependências: `git` · `optional` · Opcional; instalação não exigida
  - Entrada: `workspace/structured-fixture` · Saída: `text`
  - Resultado / erro: Confira LASTEXITCODE imediato de executável nativo; saída textual não é registro de erro PowerShell.
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`

### Consultar diff Git (m08.developer-workflows.inspect-git-diff)

Consulte alteração não staged de arquivo fictício rastreado no repositório descartável; sem driver diff externo.

Detalhes: Diff externo e textconv estão desabilitados, mas pager configurado não; execute com git --no-pager ou confira que nenhum pager ou outro helper externo está configurado, como no M06.

Fixture: Workspace demo/ descartável; app fixo emite demo, demo.json objeto count=2, demo.csv name,count com vírgula entre aspas no nome. Git opcional só repo isolado sem helpers externos/rede; Python opcional.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.developer-workflows.inspect-git-diff.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `git diff --no-ext-diff --no-textconv -- note.txt`
  - Operandos fixos: `diff --no-ext-diff --no-textconv -- note.txt`
  - Dependências: `git` · `optional` · Opcional; instalação não exigida
  - Entrada: `workspace/structured-fixture` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-bash** · `m08.developer-workflows.inspect-git-diff.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `git diff --no-ext-diff --no-textconv -- note.txt`
  - Operandos fixos: `diff --no-ext-diff --no-textconv -- note.txt`
  - Dependências: `git` · `optional` · Opcional; instalação não exigida
  - Entrada: `workspace/structured-fixture` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-zsh** · `m08.developer-workflows.inspect-git-diff.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `git diff --no-ext-diff --no-textconv -- note.txt`
  - Operandos fixos: `diff --no-ext-diff --no-textconv -- note.txt`
  - Dependências: `git` · `optional` · Opcional; instalação não exigida
  - Entrada: `workspace/structured-fixture` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-cmd** · `m08.developer-workflows.inspect-git-diff.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `git diff --no-ext-diff --no-textconv -- note.txt`
  - Operandos fixos: `diff --no-ext-diff --no-textconv -- note.txt`
  - Dependências: `git` · `optional` · Opcional; instalação não exigida
  - Entrada: `workspace/structured-fixture` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.developer-workflows.inspect-git-diff.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `git diff --no-ext-diff --no-textconv -- note.txt`
  - Operandos fixos: `diff --no-ext-diff --no-textconv -- note.txt`
  - Dependências: `git` · `optional` · Opcional; instalação não exigida
  - Entrada: `workspace/structured-fixture` · Saída: `text`
  - Resultado / erro: Confira LASTEXITCODE imediato de executável nativo; saída textual não é registro de erro PowerShell.
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.developer-workflows.inspect-git-diff.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `git diff --no-ext-diff --no-textconv -- note.txt`
  - Operandos fixos: `diff --no-ext-diff --no-textconv -- note.txt`
  - Dependências: `git` · `optional` · Opcional; instalação não exigida
  - Entrada: `workspace/structured-fixture` · Saída: `text`
  - Resultado / erro: Confira LASTEXITCODE imediato de executável nativo; saída textual não é registro de erro PowerShell.
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`

### Consultar dados JSON (m08.developer-workflows.inspect-json)

Consulte campo estruturado count de objeto JSON fictício válido pequeno; match textual não é parser JSON.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Workspace demo/ descartável; app fixo emite demo, demo.json objeto count=2, demo.csv name,count com vírgula entre aspas no nome. Git opcional só repo isolado sem helpers externos/rede; Python opcional.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.developer-workflows.inspect-json.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `python3 -c "import json; print(json.load(open('demo.json', encoding='utf-8'))['count'])"`
  - Operandos fixos: `-c "import json; print(json.load(open('demo.json', encoding='utf-8'))['count'])"`
  - Dependências: `python3` · `optional` · Opcional; instalação não exigida
  - Entrada: `workspace/structured-fixture` · Saída: `text:number`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-bash** · `m08.developer-workflows.inspect-json.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `python3 -c "import json; print(json.load(open('demo.json', encoding='utf-8'))['count'])"`
  - Operandos fixos: `-c "import json; print(json.load(open('demo.json', encoding='utf-8'))['count'])"`
  - Dependências: `python3` · `optional` · Opcional; instalação não exigida
  - Entrada: `workspace/structured-fixture` · Saída: `text:number`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-zsh** · `m08.developer-workflows.inspect-json.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `python3 -c "import json; print(json.load(open('demo.json', encoding='utf-8'))['count'])"`
  - Operandos fixos: `-c "import json; print(json.load(open('demo.json', encoding='utf-8'))['count'])"`
  - Dependências: `python3` · `optional` · Opcional; instalação não exigida
  - Entrada: `workspace/structured-fixture` · Saída: `text:number`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-cmd** · `m08.developer-workflows.inspect-json.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `python -c "import json; print(json.load(open('demo.json', encoding='utf-8'))['count'])"`
  - Operandos fixos: `-c "import json; print(json.load(open('demo.json', encoding='utf-8'))['count'])"`
  - Dependências: `python` · `optional` · Opcional; instalação não exigida
  - Entrada: `workspace/structured-fixture` · Saída: `text:number`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.developer-workflows.inspect-json.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `(Get-Content -LiteralPath demo.json -Raw | ConvertFrom-Json).count`
  - Operandos fixos: `-LiteralPath demo.json -Raw | ConvertFrom-Json).count`
  - Dependências: `Get-Content`, `ConvertFrom-Json` · `tool`
  - Entrada: `workspace/structured-fixture` · Saída: `object`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.developer-workflows.inspect-json.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `(Get-Content -LiteralPath demo.json -Raw | ConvertFrom-Json).count`
  - Operandos fixos: `-LiteralPath demo.json -Raw | ConvertFrom-Json).count`
  - Dependências: `Get-Content`, `ConvertFrom-Json` · `tool`
  - Entrada: `workspace/structured-fixture` · Saída: `object`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`

### Consultar dados CSV (m08.developer-workflows.inspect-csv)

Consulte campos nomeados de CSV fictício incluindo vírgula entre aspas; dividir por vírgula não é parser CSV.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Workspace demo/ descartável; app fixo emite demo, demo.json objeto count=2, demo.csv name,count com vírgula entre aspas no nome. Git opcional só repo isolado sem helpers externos/rede; Python opcional.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.developer-workflows.inspect-csv.ubuntu-bash` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-bash** · `m08.developer-workflows.inspect-csv.macos-bash` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-zsh** · `m08.developer-workflows.inspect-csv.macos-zsh` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-cmd** · `m08.developer-workflows.inspect-csv.windows-cmd` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.developer-workflows.inspect-csv.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Import-Csv -LiteralPath demo.csv`
  - Operandos fixos: `-LiteralPath demo.csv`
  - Dependências: `Import-Csv` · `tool`
  - Entrada: `workspace/structured-fixture` · Saída: `object:PSCustomObject`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.developer-workflows.inspect-csv.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Import-Csv -LiteralPath demo.csv`
  - Operandos fixos: `-LiteralPath demo.csv`
  - Dependências: `Import-Csv` · `tool`
  - Entrada: `workspace/structured-fixture` · Saída: `object:PSCustomObject`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`

### Registrar contexto de reprodutibilidade (m08.developer-workflows.record-reproducibility)

Registre diretório atual e versão do shell localmente; oculte caminhos pessoais e registre versões exatas de ferramentas externas separadamente.

Detalhes: ver no CMD informa a versão do sistema operacional Windows, não uma versão independente do executável do shell; registre a identidade do executável confiável separadamente se necessário.

Fixture: Workspace demo/ descartável; app fixo emite demo, demo.json objeto count=2, demo.csv name,count com vírgula entre aspas no nome. Git opcional só repo isolado sem helpers externos/rede; Python opcional.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.developer-workflows.record-reproducibility.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `pwd; bash --version`
  - Operandos fixos: `bash --version`
  - Dependências: `builtin`, `bash` · `tool`
  - Entrada: `workspace/structured-fixture` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-bash** · `m08.developer-workflows.record-reproducibility.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `pwd; bash --version`
  - Operandos fixos: `bash --version`
  - Dependências: `builtin`, `bash` · `tool`
  - Entrada: `workspace/structured-fixture` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`
- **macos-zsh** · `m08.developer-workflows.record-reproducibility.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `pwd; zsh --version`
  - Operandos fixos: `zsh --version`
  - Dependências: `builtin`, `zsh` · `tool`
  - Entrada: `workspace/structured-fixture` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-cmd** · `m08.developer-workflows.record-reproducibility.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `cd & ver`
  - Operandos fixos: `& ver`
  - Dependências: `builtin` · `shell`
  - Entrada: `workspace/structured-fixture` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.developer-workflows.record-reproducibility.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Location; $PSVersionTable.PSVersion`
  - Operandos fixos: `$PSVersionTable.PSVersion`
  - Dependências: `Get-Location` · `tool`
  - Entrada: `workspace/structured-fixture` · Saída: `object`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.developer-workflows.record-reproducibility.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Location; $PSVersionTable.PSVersion`
  - Operandos fixos: `$PSVersionTable.PSVersion`
  - Dependências: `Get-Location` · `tool`
  - Entrada: `workspace/structured-fixture` · Saída: `object`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m06.tool-discovery` · `lookup-only`

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior](../scripting-control/README.pt-BR.md)
