# Ajuda e descoberta de comandos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar operações de localização de comandos e ajuda

## Escopo

Uma entrada por intenção lógica. Só operandos fictícios fixos. Tipos de saída descrevem forma pretendida, não resultados capturados. Encoding, locale, erros e objetos diferem. Nenhuma compatibilidade nativa inferida pelo nome.

Aulas e projetos relacionados (apenas consulta): [Ajuda e descoberta](../../modules/m00/help-discovery/README.pt-BR.md) · [Descoberta de ferramentas](../../modules/m06/tool-discovery/README.pt-BR.md)

[Catálogo canônico](../../curriculum/command-catalog.json) · [Especificação técnica](../../docs/specs/command-reference/README.pt-BR.md)

## Operações

### Localizar comando (m08.command-discovery.locate-command)

Localize o executável ou comando resolvido pelo shell; confira o resultado antes de executar.

Detalhes: Resultados são candidatos, não prova da identidade do executável: where.exe no CMD sem qualificador PATH também pesquisa o diretório atual. Para resolução confiável de aplicação use a consulta mais restrita do M06.

Fixture: Shell local descartável e nomes conhecidos; ajuda pode estar ausente.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.command-discovery.locate-command.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `command -v printf`
  - Operandos fixos: `-v printf`
  - Dependências: `builtin` · `shell`
  - Entrada: `command-name` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`
- **macos-bash** · `m08.command-discovery.locate-command.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `command -v printf`
  - Operandos fixos: `-v printf`
  - Dependências: `builtin` · `shell`
  - Entrada: `command-name` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`
- **macos-zsh** · `m08.command-discovery.locate-command.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `command -v printf`
  - Operandos fixos: `-v printf`
  - Dependências: `builtin` · `shell`
  - Entrada: `command-name` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`
- **windows-cmd** · `m08.command-discovery.locate-command.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `where.exe cmd.exe`
  - Operandos fixos: `cmd.exe`
  - Dependências: `where.exe` · `tool`
  - Entrada: `command-name` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.command-discovery.locate-command.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Command Get-Location`
  - Operandos fixos: `Get-Location`
  - Dependências: `Get-Command` · `tool`
  - Entrada: `command-name` · Saída: `object:CommandInfo`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.command-discovery.locate-command.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Command Get-Location`
  - Operandos fixos: `Get-Location`
  - Dependências: `Get-Command` · `tool`
  - Entrada: `command-name` · Saída: `object:CommandInfo`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`

### Identificar tipo de comando (m08.command-discovery.identify-command-kind)

Diferencie builtin, alias, função ou executável; não infira equivalência pelo nome.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Shell local descartável e nomes conhecidos; ajuda pode estar ausente.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.command-discovery.identify-command-kind.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `type printf`
  - Operandos fixos: `printf`
  - Dependências: `builtin` · `shell`
  - Entrada: `command-name` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`
- **macos-bash** · `m08.command-discovery.identify-command-kind.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `type printf`
  - Operandos fixos: `printf`
  - Dependências: `builtin` · `shell`
  - Entrada: `command-name` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`
- **macos-zsh** · `m08.command-discovery.identify-command-kind.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `type printf`
  - Operandos fixos: `printf`
  - Dependências: `builtin` · `shell`
  - Entrada: `command-name` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`
- **windows-cmd** · `m08.command-discovery.identify-command-kind.windows-cmd` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.command-discovery.identify-command-kind.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Command Get-Location | Select-Object CommandType`
  - Operandos fixos: `Get-Location | Select-Object CommandType`
  - Dependências: `Get-Command`, `Select-Object` · `tool`
  - Entrada: `command-name` · Saída: `object`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.command-discovery.identify-command-kind.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Command Get-Location | Select-Object CommandType`
  - Operandos fixos: `Get-Location | Select-Object CommandType`
  - Dependências: `Get-Command`, `Select-Object` · `tool`
  - Entrada: `command-name` · Saída: `object`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`

### Listar candidatos de comando (m08.command-discovery.list-command-candidates)

Consulte as correspondências de um comando; a ordem de busca importa.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Shell local descartável e nomes conhecidos; ajuda pode estar ausente.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.command-discovery.list-command-candidates.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `type -a printf`
  - Operandos fixos: `-a printf`
  - Dependências: `builtin` · `shell`
  - Entrada: `command-name` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`
- **macos-bash** · `m08.command-discovery.list-command-candidates.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `type -a printf`
  - Operandos fixos: `-a printf`
  - Dependências: `builtin` · `shell`
  - Entrada: `command-name` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`
- **macos-zsh** · `m08.command-discovery.list-command-candidates.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `type -a printf`
  - Operandos fixos: `-a printf`
  - Dependências: `builtin` · `shell`
  - Entrada: `command-name` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`
- **windows-cmd** · `m08.command-discovery.list-command-candidates.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `where.exe cmd.exe`
  - Operandos fixos: `cmd.exe`
  - Dependências: `where.exe` · `tool`
  - Entrada: `command-name` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.command-discovery.list-command-candidates.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Command Get-Location -All`
  - Operandos fixos: `Get-Location -All`
  - Dependências: `Get-Command` · `tool`
  - Entrada: `command-name` · Saída: `object:CommandInfo`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.command-discovery.list-command-candidates.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Command Get-Location -All`
  - Operandos fixos: `Get-Location -All`
  - Dependências: `Get-Command` · `tool`
  - Entrada: `command-name` · Saída: `object:CommandInfo`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`

### Consultar uso (m08.command-discovery.view-usage)

Leia um resumo de uso da ferramenta; as opções dependem da ferramenta.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Shell local descartável e nomes conhecidos; ajuda pode estar ausente.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.command-discovery.view-usage.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `ls --help`
  - Operandos fixos: `--help`
  - Dependências: `ls` · `tool`
  - Entrada: `command-name` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`
- **macos-bash** · `m08.command-discovery.view-usage.macos-bash` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`
- **macos-zsh** · `m08.command-discovery.view-usage.macos-zsh` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`
- **windows-cmd** · `m08.command-discovery.view-usage.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `dir /?`
  - Operandos fixos: `/?`
  - Dependências: `builtin` · `shell`
  - Entrada: `command-name` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.command-discovery.view-usage.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Help Get-Location`
  - Operandos fixos: `Get-Location`
  - Dependências: `Get-Help` · `tool`
  - Entrada: `command-name` · Saída: `object`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.command-discovery.view-usage.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Help Get-Location`
  - Operandos fixos: `Get-Location`
  - Dependências: `Get-Help` · `tool`
  - Entrada: `command-name` · Saída: `object`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`

### Ler ajuda detalhada (m08.command-discovery.read-help)

Leia a documentação local detalhada; a ajuda pode estar ausente ou desatualizada.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Shell local descartável e nomes conhecidos; ajuda pode estar ausente.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.command-discovery.read-help.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `man ls`
  - Operandos fixos: `ls`
  - Dependências: `man` · `tool`
  - Entrada: `command-name` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`
- **macos-bash** · `m08.command-discovery.read-help.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `man ls`
  - Operandos fixos: `ls`
  - Dependências: `man` · `tool`
  - Entrada: `command-name` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`
- **macos-zsh** · `m08.command-discovery.read-help.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `man ls`
  - Operandos fixos: `ls`
  - Dependências: `man` · `tool`
  - Entrada: `command-name` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`
- **windows-cmd** · `m08.command-discovery.read-help.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `help dir`
  - Operandos fixos: `dir`
  - Dependências: `help.exe` · `tool`
  - Entrada: `command-name` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.command-discovery.read-help.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Help Get-Location -Full`
  - Operandos fixos: `Get-Location -Full`
  - Dependências: `Get-Help` · `tool`
  - Entrada: `command-name` · Saída: `object`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.command-discovery.read-help.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Help Get-Location -Full`
  - Operandos fixos: `Get-Location -Full`
  - Dependências: `Get-Help` · `tool`
  - Entrada: `command-name` · Saída: `object`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`

### Buscar tópico de ajuda (m08.command-discovery.find-help-topic)

Busque um assunto no índice local; ausência de resultado não prova ausência do comando.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Shell local descartável e nomes conhecidos; ajuda pode estar ausente.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.command-discovery.find-help-topic.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `man -k printf`
  - Operandos fixos: `-k printf`
  - Dependências: `man` · `tool`
  - Entrada: `command-name` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`
- **macos-bash** · `m08.command-discovery.find-help-topic.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `man -k printf`
  - Operandos fixos: `-k printf`
  - Dependências: `man` · `tool`
  - Entrada: `command-name` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`
- **macos-zsh** · `m08.command-discovery.find-help-topic.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `man -k printf`
  - Operandos fixos: `-k printf`
  - Dependências: `man` · `tool`
  - Entrada: `command-name` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`
- **windows-cmd** · `m08.command-discovery.find-help-topic.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `help | findstr /I "copy"`
  - Operandos fixos: `| findstr /I "copy"`
  - Dependências: `help.exe`, `findstr.exe` · `tool`
  - Entrada: `command-name` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.command-discovery.find-help-topic.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Help *Location*`
  - Operandos fixos: `*Location*`
  - Dependências: `Get-Help` · `tool`
  - Entrada: `command-name` · Saída: `object`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.command-discovery.find-help-topic.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Help *Location*`
  - Operandos fixos: `*Location*`
  - Dependências: `Get-Help` · `tool`
  - Entrada: `command-name` · Saída: `object`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`

### Consultar versão do comando (m08.command-discovery.inspect-command-version)

Consulte a versão do shell selecionado ou o build do Windows informado pelo CMD; isso não é a versão de todos os utilitários externos.

Detalhes: CMD ver informa versão/build do Windows, não versão de produto independente de cmd.exe. Sondas Bash e Zsh referem-se ao executável resolvido; PowerShell informa versão do runtime.

Fixture: Shell local descartável e nomes conhecidos; ajuda pode estar ausente.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.command-discovery.inspect-command-version.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `bash --version`
  - Operandos fixos: `--version`
  - Dependências: `bash` · `tool`
  - Entrada: `command-name` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`
- **macos-bash** · `m08.command-discovery.inspect-command-version.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `bash --version`
  - Operandos fixos: `--version`
  - Dependências: `bash` · `tool`
  - Entrada: `command-name` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`
- **macos-zsh** · `m08.command-discovery.inspect-command-version.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `zsh --version`
  - Operandos fixos: `--version`
  - Dependências: `zsh` · `tool`
  - Entrada: `command-name` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`
- **windows-cmd** · `m08.command-discovery.inspect-command-version.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `ver`
  - Operandos fixos: `(none)`
  - Dependências: `builtin` · `shell`
  - Entrada: `command-name` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.command-discovery.inspect-command-version.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `$PSVersionTable.PSVersion`
  - Operandos fixos: `(none)`
  - Dependências: `builtin` · `shell`
  - Entrada: `command-name` · Saída: `object:Version`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.command-discovery.inspect-command-version.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `$PSVersionTable.PSVersion`
  - Operandos fixos: `(none)`
  - Dependências: `builtin` · `shell`
  - Entrada: `command-name` · Saída: `object:Version`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`

### Resolver alias (m08.command-discovery.resolve-alias)

Inspecione a definição do alias, não uma implementação presumida; o alias pode não existir.

Detalhes: doskey /macros no CMD lista todas as macros do console atual; execute somente em console novo e isolado com apenas macros fictícias verificadas. Macros DOSKEY substituem entrada do console, não são aliases POSIX.

Fixture: Shell local descartável e nomes conhecidos; ajuda pode estar ausente.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.command-discovery.resolve-alias.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `alias ll`
  - Operandos fixos: `ll`
  - Dependências: `builtin` · `shell`
  - Entrada: `command-name` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`
- **macos-bash** · `m08.command-discovery.resolve-alias.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `alias ll`
  - Operandos fixos: `ll`
  - Dependências: `builtin` · `shell`
  - Entrada: `command-name` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`
- **macos-zsh** · `m08.command-discovery.resolve-alias.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `alias ll`
  - Operandos fixos: `ll`
  - Dependências: `builtin` · `shell`
  - Entrada: `command-name` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`
- **windows-cmd** · `m08.command-discovery.resolve-alias.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `doskey /macros`
  - Operandos fixos: `/macros`
  - Dependências: `doskey.exe` · `tool`
  - Entrada: `command-name` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.command-discovery.resolve-alias.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Alias dir`
  - Operandos fixos: `dir`
  - Dependências: `Get-Alias` · `tool`
  - Entrada: `command-name` · Saída: `object:AliasInfo`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.command-discovery.resolve-alias.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Alias dir`
  - Operandos fixos: `dir`
  - Dependências: `Get-Alias` · `tool`
  - Entrada: `command-name` · Saída: `object:AliasInfo`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m00.help-discovery` · `lookup-only`

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Próximo](../filesystem-navigation/README.pt-BR.md)
