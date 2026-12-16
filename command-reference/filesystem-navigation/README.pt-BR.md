# Sistema de arquivos e navegação

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar operações de navegação e inspeção

## Escopo

Uma entrada por intenção lógica. Só operandos fictícios fixos. Tipos de saída descrevem forma pretendida, não resultados capturados. Encoding, locale, erros e objetos diferem. Nenhuma compatibilidade nativa inferida pelo nome.

Aulas e projetos relacionados (apenas consulta): [Navegação em diretórios](../../modules/m01/navigation/README.pt-BR.md) · [Listagem de diretórios](../../modules/m01/listing/README.pt-BR.md) · [Caminhos e localizações](../../modules/m01/paths/README.pt-BR.md)

[Catálogo canônico](../../curriculum/command-catalog.json) · [Especificação técnica](../../docs/specs/command-reference/README.pt-BR.md)

## Operações

### Diretório atual (m08.filesystem-navigation.current-directory)

Exiba ou consulte o diretório atual; uma localização PowerShell pode depender do provedor.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Raiz descartável com demo/ sem links e note.txt; home isolado; confira cwd e alvo.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.filesystem-navigation.current-directory.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `pwd`
  - Operandos fixos: `(none)`
  - Dependências: `builtin` · `shell`
  - Entrada: `path/session` · Saída: `text:path`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **macos-bash** · `m08.filesystem-navigation.current-directory.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `pwd`
  - Operandos fixos: `(none)`
  - Dependências: `builtin` · `shell`
  - Entrada: `path/session` · Saída: `text:path`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **macos-zsh** · `m08.filesystem-navigation.current-directory.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `pwd`
  - Operandos fixos: `(none)`
  - Dependências: `builtin` · `shell`
  - Entrada: `path/session` · Saída: `text:path`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **windows-cmd** · `m08.filesystem-navigation.current-directory.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `cd`
  - Operandos fixos: `(none)`
  - Dependências: `builtin` · `shell`
  - Entrada: `path/session` · Saída: `text:path`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-5.1** · `m08.filesystem-navigation.current-directory.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Location`
  - Operandos fixos: `(none)`
  - Dependências: `Get-Location` · `tool`
  - Entrada: `path/session` · Saída: `object:PathInfo`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-7** · `m08.filesystem-navigation.current-directory.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Location`
  - Operandos fixos: `(none)`
  - Dependências: `Get-Location` · `tool`
  - Entrada: `path/session` · Saída: `object:PathInfo`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.navigation` · `lookup-only`

### Mudar diretório (m08.filesystem-navigation.change-directory)

Entre no diretório fictício demo existente; /d no CMD também altera a unidade.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Raiz descartável com demo/ sem links e note.txt; home isolado; confira cwd e alvo.

Efeito: Altera apenas a sessão descartável.

Segurança: Use shell descartável separado com home e ambiente isolados. Confira alvos e encerre sessão.

- **ubuntu-bash** · `m08.filesystem-navigation.change-directory.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `cd demo`
  - Operandos fixos: `demo`
  - Dependências: `builtin` · `shell`
  - Entrada: `path/session` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **macos-bash** · `m08.filesystem-navigation.change-directory.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `cd demo`
  - Operandos fixos: `demo`
  - Dependências: `builtin` · `shell`
  - Entrada: `path/session` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **macos-zsh** · `m08.filesystem-navigation.change-directory.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `cd demo`
  - Operandos fixos: `demo`
  - Dependências: `builtin` · `shell`
  - Entrada: `path/session` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **windows-cmd** · `m08.filesystem-navigation.change-directory.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `cd /d demo`
  - Operandos fixos: `/d demo`
  - Dependências: `builtin` · `shell`
  - Entrada: `path/session` · Saída: `state`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-5.1** · `m08.filesystem-navigation.change-directory.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Set-Location -LiteralPath demo`
  - Operandos fixos: `-LiteralPath demo`
  - Dependências: `Set-Location` · `tool`
  - Entrada: `path/session` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-7** · `m08.filesystem-navigation.change-directory.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Set-Location -LiteralPath demo`
  - Operandos fixos: `-LiteralPath demo`
  - Dependências: `Set-Location` · `tool`
  - Entrada: `path/session` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.navigation` · `lookup-only`

### Ir ao diretório pai (m08.filesystem-navigation.parent-directory)

Suba um nível a partir de um filho do workspace descartável; confira o destino antes.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Raiz descartável com demo/ sem links e note.txt; home isolado; confira cwd e alvo.

Efeito: Altera apenas a sessão descartável.

Segurança: Use shell descartável separado com home e ambiente isolados. Confira alvos e encerre sessão.

- **ubuntu-bash** · `m08.filesystem-navigation.parent-directory.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `cd ..`
  - Operandos fixos: `..`
  - Dependências: `builtin` · `shell`
  - Entrada: `path/session` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **macos-bash** · `m08.filesystem-navigation.parent-directory.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `cd ..`
  - Operandos fixos: `..`
  - Dependências: `builtin` · `shell`
  - Entrada: `path/session` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **macos-zsh** · `m08.filesystem-navigation.parent-directory.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `cd ..`
  - Operandos fixos: `..`
  - Dependências: `builtin` · `shell`
  - Entrada: `path/session` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **windows-cmd** · `m08.filesystem-navigation.parent-directory.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `cd ..`
  - Operandos fixos: `..`
  - Dependências: `builtin` · `shell`
  - Entrada: `path/session` · Saída: `state`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-5.1** · `m08.filesystem-navigation.parent-directory.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Set-Location ..`
  - Operandos fixos: `..`
  - Dependências: `Set-Location` · `tool`
  - Entrada: `path/session` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-7** · `m08.filesystem-navigation.parent-directory.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Set-Location ..`
  - Operandos fixos: `..`
  - Dependências: `Set-Location` · `tool`
  - Entrada: `path/session` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.navigation` · `lookup-only`

### Ir ao diretório pessoal (m08.filesystem-navigation.home-directory)

Resolva e entre em um home isolado, não o home real; CMD e PowerShell usam sintaxes diferentes.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Raiz descartável com demo/ sem links e note.txt; home isolado; confira cwd e alvo.

Efeito: Altera apenas a sessão descartável.

Segurança: Use shell descartável separado com home e ambiente isolados. Confira alvos e encerre sessão.

- **ubuntu-bash** · `m08.filesystem-navigation.home-directory.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `cd "$HOME"`
  - Operandos fixos: `"$HOME"`
  - Dependências: `builtin` · `shell`
  - Entrada: `path/session` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **macos-bash** · `m08.filesystem-navigation.home-directory.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `cd "$HOME"`
  - Operandos fixos: `"$HOME"`
  - Dependências: `builtin` · `shell`
  - Entrada: `path/session` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **macos-zsh** · `m08.filesystem-navigation.home-directory.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `cd "$HOME"`
  - Operandos fixos: `"$HOME"`
  - Dependências: `builtin` · `shell`
  - Entrada: `path/session` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **windows-cmd** · `m08.filesystem-navigation.home-directory.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `cd /d "%USERPROFILE%"`
  - Operandos fixos: `/d "%USERPROFILE%"`
  - Dependências: `builtin` · `shell`
  - Entrada: `path/session` · Saída: `state`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-5.1** · `m08.filesystem-navigation.home-directory.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Set-Location -LiteralPath $env:USERPROFILE`
  - Operandos fixos: `-LiteralPath $env:USERPROFILE`
  - Dependências: `Set-Location` · `tool`
  - Entrada: `path/session` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-7** · `m08.filesystem-navigation.home-directory.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Set-Location -LiteralPath $env:USERPROFILE`
  - Operandos fixos: `-LiteralPath $env:USERPROFILE`
  - Dependências: `Set-Location` · `tool`
  - Entrada: `path/session` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.navigation` · `lookup-only`

### Listar diretório (m08.filesystem-navigation.list-directory)

Liste filhos imediatos de demo; formatação e inclusão de ocultos variam.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Raiz descartável com demo/ sem links e note.txt; home isolado; confira cwd e alvo.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.filesystem-navigation.list-directory.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `ls demo`
  - Operandos fixos: `demo`
  - Dependências: `ls` · `tool`
  - Entrada: `path/session` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **macos-bash** · `m08.filesystem-navigation.list-directory.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `ls demo`
  - Operandos fixos: `demo`
  - Dependências: `ls` · `tool`
  - Entrada: `path/session` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **macos-zsh** · `m08.filesystem-navigation.list-directory.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `ls demo`
  - Operandos fixos: `demo`
  - Dependências: `ls` · `tool`
  - Entrada: `path/session` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **windows-cmd** · `m08.filesystem-navigation.list-directory.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `dir demo`
  - Operandos fixos: `demo`
  - Dependências: `builtin` · `shell`
  - Entrada: `path/session` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-5.1** · `m08.filesystem-navigation.list-directory.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-ChildItem -LiteralPath demo`
  - Operandos fixos: `-LiteralPath demo`
  - Dependências: `Get-ChildItem` · `tool`
  - Entrada: `path/session` · Saída: `object:FileSystemInfo`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-7** · `m08.filesystem-navigation.list-directory.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-ChildItem -LiteralPath demo`
  - Operandos fixos: `-LiteralPath demo`
  - Dependências: `Get-ChildItem` · `tool`
  - Entrada: `path/session` · Saída: `object:FileSystemInfo`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.navigation` · `lookup-only`

### Listar itens ocultos (m08.filesystem-navigation.list-hidden)

Inclua itens ocultos; nomes iniciados por ponto e atributos Windows são distintos.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Raiz descartável com demo/ sem links e note.txt; home isolado; confira cwd e alvo.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.filesystem-navigation.list-hidden.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `ls -a demo`
  - Operandos fixos: `-a demo`
  - Dependências: `ls` · `tool`
  - Entrada: `path/session` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **macos-bash** · `m08.filesystem-navigation.list-hidden.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `ls -a demo`
  - Operandos fixos: `-a demo`
  - Dependências: `ls` · `tool`
  - Entrada: `path/session` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **macos-zsh** · `m08.filesystem-navigation.list-hidden.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `ls -a demo`
  - Operandos fixos: `-a demo`
  - Dependências: `ls` · `tool`
  - Entrada: `path/session` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **windows-cmd** · `m08.filesystem-navigation.list-hidden.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `dir /a demo`
  - Operandos fixos: `/a demo`
  - Dependências: `builtin` · `shell`
  - Entrada: `path/session` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-5.1** · `m08.filesystem-navigation.list-hidden.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-ChildItem -LiteralPath demo -Force`
  - Operandos fixos: `-LiteralPath demo -Force`
  - Dependências: `Get-ChildItem` · `tool`
  - Entrada: `path/session` · Saída: `object:FileSystemInfo`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-7** · `m08.filesystem-navigation.list-hidden.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-ChildItem -LiteralPath demo -Force`
  - Operandos fixos: `-LiteralPath demo -Force`
  - Dependências: `Get-ChildItem` · `tool`
  - Entrada: `path/session` · Saída: `object:FileSystemInfo`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.navigation` · `lookup-only`

### Listar recursivamente (m08.filesystem-navigation.list-recursive)

Percorra uma árvore fictícia comum sem seguir links; controle profundidade e tamanho da saída.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Raiz descartável com demo/ sem links e note.txt; home isolado; confira cwd e alvo.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.filesystem-navigation.list-recursive.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `find demo -print`
  - Operandos fixos: `demo -print`
  - Dependências: `find` · `tool`
  - Entrada: `path/session` · Saída: `text:path`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **macos-bash** · `m08.filesystem-navigation.list-recursive.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `find demo -print`
  - Operandos fixos: `demo -print`
  - Dependências: `find` · `tool`
  - Entrada: `path/session` · Saída: `text:path`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **macos-zsh** · `m08.filesystem-navigation.list-recursive.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `find demo -print`
  - Operandos fixos: `demo -print`
  - Dependências: `find` · `tool`
  - Entrada: `path/session` · Saída: `text:path`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **windows-cmd** · `m08.filesystem-navigation.list-recursive.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `dir /s /b demo`
  - Operandos fixos: `/s /b demo`
  - Dependências: `builtin` · `shell`
  - Entrada: `path/session` · Saída: `text:path`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-5.1** · `m08.filesystem-navigation.list-recursive.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-ChildItem -LiteralPath demo -Recurse`
  - Operandos fixos: `-LiteralPath demo -Recurse`
  - Dependências: `Get-ChildItem` · `tool`
  - Entrada: `path/session` · Saída: `object:FileSystemInfo`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-7** · `m08.filesystem-navigation.list-recursive.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-ChildItem -LiteralPath demo -Recurse`
  - Operandos fixos: `-LiteralPath demo -Recurse`
  - Dependências: `Get-ChildItem` · `tool`
  - Entrada: `path/session` · Saída: `object:FileSystemInfo`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.navigation` · `lookup-only`

### Listar detalhes (m08.filesystem-navigation.list-details)

Consulte nomes e metadados exibidos; colunas Windows e POSIX não são intercambiáveis.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Raiz descartável com demo/ sem links e note.txt; home isolado; confira cwd e alvo.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.filesystem-navigation.list-details.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `ls -l demo`
  - Operandos fixos: `-l demo`
  - Dependências: `ls` · `tool`
  - Entrada: `path/session` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **macos-bash** · `m08.filesystem-navigation.list-details.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `ls -l demo`
  - Operandos fixos: `-l demo`
  - Dependências: `ls` · `tool`
  - Entrada: `path/session` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **macos-zsh** · `m08.filesystem-navigation.list-details.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `ls -l demo`
  - Operandos fixos: `-l demo`
  - Dependências: `ls` · `tool`
  - Entrada: `path/session` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **windows-cmd** · `m08.filesystem-navigation.list-details.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `dir demo`
  - Operandos fixos: `demo`
  - Dependências: `builtin` · `shell`
  - Entrada: `path/session` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-5.1** · `m08.filesystem-navigation.list-details.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-ChildItem -LiteralPath demo | Select-Object Name,Length,LastWriteTime`
  - Operandos fixos: `-LiteralPath demo | Select-Object Name,Length,LastWriteTime`
  - Dependências: `Get-ChildItem`, `Select-Object` · `tool`
  - Entrada: `path/session` · Saída: `object`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-7** · `m08.filesystem-navigation.list-details.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-ChildItem -LiteralPath demo | Select-Object Name,Length,LastWriteTime`
  - Operandos fixos: `-LiteralPath demo | Select-Object Name,Length,LastWriteTime`
  - Dependências: `Get-ChildItem`, `Select-Object` · `tool`
  - Entrada: `path/session` · Saída: `object`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.navigation` · `lookup-only`

### Resolver caminho absoluto (m08.filesystem-navigation.absolute-path)

Resolva um diretório existente em caminho absoluto; caminhos lexicais e físicos podem diferir.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Raiz descartável com demo/ sem links e note.txt; home isolado; confira cwd e alvo.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.filesystem-navigation.absolute-path.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `(cd demo && pwd -P)`
  - Operandos fixos: `demo && pwd -P)`
  - Dependências: `builtin` · `shell`
  - Entrada: `path/session` · Saída: `text:path`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **macos-bash** · `m08.filesystem-navigation.absolute-path.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `(cd demo && pwd -P)`
  - Operandos fixos: `demo && pwd -P)`
  - Dependências: `builtin` · `shell`
  - Entrada: `path/session` · Saída: `text:path`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **macos-zsh** · `m08.filesystem-navigation.absolute-path.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `(cd demo && pwd -P)`
  - Operandos fixos: `demo && pwd -P)`
  - Dependências: `builtin` · `shell`
  - Entrada: `path/session` · Saída: `text:path`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **windows-cmd** · `m08.filesystem-navigation.absolute-path.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `for %I in (demo) do @echo %~fI`
  - Operandos fixos: `%I in (demo) do @echo %~fI`
  - Dependências: `builtin` · `shell`
  - Entrada: `path/session` · Saída: `text:path`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-5.1** · `m08.filesystem-navigation.absolute-path.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Resolve-Path -LiteralPath demo`
  - Operandos fixos: `-LiteralPath demo`
  - Dependências: `Resolve-Path` · `tool`
  - Entrada: `path/session` · Saída: `object:PathInfo`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-7** · `m08.filesystem-navigation.absolute-path.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Resolve-Path -LiteralPath demo`
  - Operandos fixos: `-LiteralPath demo`
  - Dependências: `Resolve-Path` · `tool`
  - Entrada: `path/session` · Saída: `object:PathInfo`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.navigation` · `lookup-only`

### Combinar componentes do caminho (m08.filesystem-navigation.join-path)

Combine componentes fixos de diretório e arquivo; juntar não prova existência ou confinamento.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Raiz descartável com demo/ sem links e note.txt; home isolado; confira cwd e alvo.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.filesystem-navigation.join-path.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printf '%s/%s\n' demo note.txt`
  - Operandos fixos: `'%s/%s\n' demo note.txt`
  - Dependências: `builtin` · `shell`
  - Entrada: `path/session` · Saída: `text:path`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **macos-bash** · `m08.filesystem-navigation.join-path.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printf '%s/%s\n' demo note.txt`
  - Operandos fixos: `'%s/%s\n' demo note.txt`
  - Dependências: `builtin` · `shell`
  - Entrada: `path/session` · Saída: `text:path`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **macos-zsh** · `m08.filesystem-navigation.join-path.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printf '%s/%s\n' demo note.txt`
  - Operandos fixos: `'%s/%s\n' demo note.txt`
  - Dependências: `builtin` · `shell`
  - Entrada: `path/session` · Saída: `text:path`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **windows-cmd** · `m08.filesystem-navigation.join-path.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `echo demo\note.txt`
  - Operandos fixos: `demo\note.txt`
  - Dependências: `builtin` · `shell`
  - Entrada: `path/session` · Saída: `text:path`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-5.1** · `m08.filesystem-navigation.join-path.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Join-Path -Path demo -ChildPath note.txt`
  - Operandos fixos: `-Path demo -ChildPath note.txt`
  - Dependências: `Join-Path` · `tool`
  - Entrada: `path/session` · Saída: `text:path`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-7** · `m08.filesystem-navigation.join-path.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Join-Path -Path demo -ChildPath note.txt`
  - Operandos fixos: `-Path demo -ChildPath note.txt`
  - Dependências: `Join-Path` · `tool`
  - Entrada: `path/session` · Saída: `text:path`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.navigation` · `lookup-only`

### Verificar existência de caminho (m08.filesystem-navigation.path-exists)

Verifique existência de um caminho fictício regular; existência não garante identidade ou tipo.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Raiz descartável com demo/ sem links e note.txt; home isolado; confira cwd e alvo.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.filesystem-navigation.path-exists.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `test -e demo/note.txt`
  - Operandos fixos: `-e demo/note.txt`
  - Dependências: `builtin` · `shell`
  - Entrada: `path/session` · Saída: `status`
  - Resultado / erro: Zero indica condição satisfeita; predicado falso é contraste esperado.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **macos-bash** · `m08.filesystem-navigation.path-exists.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `test -e demo/note.txt`
  - Operandos fixos: `-e demo/note.txt`
  - Dependências: `builtin` · `shell`
  - Entrada: `path/session` · Saída: `status`
  - Resultado / erro: Zero indica condição satisfeita; predicado falso é contraste esperado.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **macos-zsh** · `m08.filesystem-navigation.path-exists.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `test -e demo/note.txt`
  - Operandos fixos: `-e demo/note.txt`
  - Dependências: `builtin` · `shell`
  - Entrada: `path/session` · Saída: `status`
  - Resultado / erro: Zero indica condição satisfeita; predicado falso é contraste esperado.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **windows-cmd** · `m08.filesystem-navigation.path-exists.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `if exist "demo\note.txt" (echo EXISTS) else (echo ABSENT)`
  - Operandos fixos: `exist "demo\note.txt" (echo EXISTS) else (echo ABSENT)`
  - Dependências: `builtin` · `shell`
  - Entrada: `path/session` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-5.1** · `m08.filesystem-navigation.path-exists.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Test-Path -LiteralPath demo/note.txt`
  - Operandos fixos: `-LiteralPath demo/note.txt`
  - Dependências: `Test-Path` · `tool`
  - Entrada: `path/session` · Saída: `object:Boolean`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-7** · `m08.filesystem-navigation.path-exists.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Test-Path -LiteralPath demo/note.txt`
  - Operandos fixos: `-LiteralPath demo/note.txt`
  - Dependências: `Test-Path` · `tool`
  - Entrada: `path/session` · Saída: `object:Boolean`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.navigation` · `lookup-only`

### Usar pilha de diretórios (m08.filesystem-navigation.directory-stack)

Salve e restaure o diretório na mesma sessão descartável; confira ambas as transições.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Raiz descartável com demo/ sem links e note.txt; home isolado; confira cwd e alvo.

Efeito: Altera apenas a sessão descartável.

Segurança: Use shell descartável separado com home e ambiente isolados. Confira alvos e encerre sessão.

- **ubuntu-bash** · `m08.filesystem-navigation.directory-stack.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `pushd demo && popd`
  - Operandos fixos: `demo && popd`
  - Dependências: `builtin` · `shell`
  - Entrada: `path/session` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **macos-bash** · `m08.filesystem-navigation.directory-stack.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `pushd demo && popd`
  - Operandos fixos: `demo && popd`
  - Dependências: `builtin` · `shell`
  - Entrada: `path/session` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **macos-zsh** · `m08.filesystem-navigation.directory-stack.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `pushd demo && popd`
  - Operandos fixos: `demo && popd`
  - Dependências: `builtin` · `shell`
  - Entrada: `path/session` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **windows-cmd** · `m08.filesystem-navigation.directory-stack.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `pushd demo && popd`
  - Operandos fixos: `demo && popd`
  - Dependências: `builtin` · `shell`
  - Entrada: `path/session` · Saída: `state`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-5.1** · `m08.filesystem-navigation.directory-stack.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Push-Location -LiteralPath demo -ErrorAction Stop; Pop-Location`
  - Operandos fixos: `-LiteralPath demo -ErrorAction Stop; Pop-Location`
  - Dependências: `Push-Location`, `Pop-Location` · `tool`
  - Entrada: `path/session` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-7** · `m08.filesystem-navigation.directory-stack.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Push-Location -LiteralPath demo -ErrorAction Stop; Pop-Location`
  - Operandos fixos: `-LiteralPath demo -ErrorAction Stop; Pop-Location`
  - Dependências: `Push-Location`, `Pop-Location` · `tool`
  - Entrada: `path/session` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.navigation` · `lookup-only`

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior](../command-discovery/README.pt-BR.md) · [Próximo](../file-management/README.pt-BR.md)
