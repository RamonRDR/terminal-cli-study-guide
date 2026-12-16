# Gerenciamento de arquivos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar operações seguras de criação, cópia, movimentação e remoção

## Escopo

Uma entrada por intenção lógica. Só operandos fictícios fixos. Tipos de saída descrevem forma pretendida, não resultados capturados. Encoding, locale, erros e objetos diferem. Nenhuma compatibilidade nativa inferida pelo nome.

Aulas e projetos relacionados (apenas consulta): [Criação de arquivos e diretórios](../../modules/m01/create-files/README.pt-BR.md) · [Cópia e movimentação](../../modules/m01/copy-move/README.pt-BR.md) · [Exclusão segura](../../modules/m01/delete-safely/README.pt-BR.md)

[Catálogo canônico](../../curriculum/command-catalog.json) · [Especificação técnica](../../docs/specs/command-reference/README.pt-BR.md)

## Operações

### Criar diretório (m08.file-management.create-directory)

Crie um filho vazio fresh; o pai deve ser o workspace verificado e o filho deve estar ausente.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: note.txt próprio com bytes fictícios e demo/ sem links. Destinos fresh ou renamed ausentes salvo fixture existente de append/exclusão.

Efeito: Cria ou altera caminhos próprios da fixture.

Segurança: Confira raiz confiável, pai e alvo exato; rejeite links, junctions e destinos novos ocupados. Append só em regular próprio. Compare estado anterior e limpe.

- **ubuntu-bash** · `m08.file-management.create-directory.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `mkdir fresh`
  - Operandos fixos: `fresh`
  - Dependências: `mkdir` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **macos-bash** · `m08.file-management.create-directory.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `mkdir fresh`
  - Operandos fixos: `fresh`
  - Dependências: `mkdir` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **macos-zsh** · `m08.file-management.create-directory.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `mkdir fresh`
  - Operandos fixos: `fresh`
  - Dependências: `mkdir` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **windows-cmd** · `m08.file-management.create-directory.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `mkdir fresh`
  - Operandos fixos: `fresh`
  - Dependências: `builtin` · `shell`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-management.create-directory.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `New-Item -ItemType Directory -Path fresh`
  - Operandos fixos: `-ItemType Directory -Path fresh`
  - Dependências: `New-Item` · `tool`
  - Entrada: `fixture-path` · Saída: `object:DirectoryInfo`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-management.create-directory.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `New-Item -ItemType Directory -Path fresh`
  - Operandos fixos: `-ItemType Directory -Path fresh`
  - Dependências: `New-Item` · `tool`
  - Entrada: `fixture-path` · Saída: `object:DirectoryInfo`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.create-files` · `lookup-only`

### Criar arquivo (m08.file-management.create-file)

Crie fresh.txt vazio só após confirmar ausência; touch pode alterar o timestamp de arquivo existente.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: note.txt próprio com bytes fictícios e demo/ sem links. Destinos fresh ou renamed ausentes salvo fixture existente de append/exclusão.

Efeito: Cria ou altera caminhos próprios da fixture.

Segurança: Confira raiz confiável, pai e alvo exato; rejeite links, junctions e destinos novos ocupados. Append só em regular próprio. Compare estado anterior e limpe.

- **ubuntu-bash** · `m08.file-management.create-file.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `touch fresh.txt`
  - Operandos fixos: `fresh.txt`
  - Dependências: `touch` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **macos-bash** · `m08.file-management.create-file.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `touch fresh.txt`
  - Operandos fixos: `fresh.txt`
  - Dependências: `touch` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **macos-zsh** · `m08.file-management.create-file.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `touch fresh.txt`
  - Operandos fixos: `fresh.txt`
  - Dependências: `touch` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **windows-cmd** · `m08.file-management.create-file.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `type nul > fresh.txt`
  - Operandos fixos: `nul > fresh.txt`
  - Dependências: `builtin` · `shell`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-management.create-file.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `New-Item -ItemType File -Path fresh.txt`
  - Operandos fixos: `-ItemType File -Path fresh.txt`
  - Dependências: `New-Item` · `tool`
  - Entrada: `fixture-path` · Saída: `object:FileInfo`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-management.create-file.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `New-Item -ItemType File -Path fresh.txt`
  - Operandos fixos: `-ItemType File -Path fresh.txt`
  - Dependências: `New-Item` · `tool`
  - Entrada: `fixture-path` · Saída: `object:FileInfo`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.create-files` · `lookup-only`

### Escrever arquivo (m08.file-management.write-file)

Escreva o literal demo em uma nova saída própria; redirecionamento trunca alvo existente.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: note.txt próprio com bytes fictícios e demo/ sem links. Destinos fresh ou renamed ausentes salvo fixture existente de append/exclusão.

Efeito: Cria ou altera caminhos próprios da fixture.

Segurança: Confira raiz confiável, pai e alvo exato; rejeite links, junctions e destinos novos ocupados. Append só em regular próprio. Compare estado anterior e limpe.

- **ubuntu-bash** · `m08.file-management.write-file.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printf '%s\n' demo > fresh.txt`
  - Operandos fixos: `'%s\n' demo > fresh.txt`
  - Dependências: `builtin` · `shell`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **macos-bash** · `m08.file-management.write-file.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printf '%s\n' demo > fresh.txt`
  - Operandos fixos: `'%s\n' demo > fresh.txt`
  - Dependências: `builtin` · `shell`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **macos-zsh** · `m08.file-management.write-file.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printf '%s\n' demo > fresh.txt`
  - Operandos fixos: `'%s\n' demo > fresh.txt`
  - Dependências: `builtin` · `shell`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **windows-cmd** · `m08.file-management.write-file.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `echo demo>fresh.txt`
  - Operandos fixos: `demo>fresh.txt`
  - Dependências: `builtin` · `shell`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-management.write-file.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Set-Content -LiteralPath fresh.txt -Value 'demo' -Encoding ascii`
  - Operandos fixos: `-LiteralPath fresh.txt -Value 'demo' -Encoding ascii`
  - Dependências: `Set-Content` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-management.write-file.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Set-Content -LiteralPath fresh.txt -Value 'demo' -Encoding ascii`
  - Operandos fixos: `-LiteralPath fresh.txt -Value 'demo' -Encoding ascii`
  - Dependências: `Set-Content` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.create-files` · `lookup-only`

### Acrescentar conteúdo (m08.file-management.append-file)

Acrescente um registro fictício a arquivo regular próprio; confira bytes anteriores e encoding.

Detalhes: Acrescente novo registro somente a arquivo vazio ou cujos bytes anteriores usem encoding compatível e terminem com quebra de linha nativa; caso contrário o texto se une ao último registro.

Fixture: note.txt próprio com bytes fictícios e demo/ sem links. Destinos fresh ou renamed ausentes salvo fixture existente de append/exclusão.

Efeito: Cria ou altera caminhos próprios da fixture.

Segurança: Confira raiz confiável, pai e alvo exato; rejeite links, junctions e destinos novos ocupados. Append só em regular próprio. Compare estado anterior e limpe.

- **ubuntu-bash** · `m08.file-management.append-file.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printf '%s\n' demo >> note.txt`
  - Operandos fixos: `'%s\n' demo >> note.txt`
  - Dependências: `builtin` · `shell`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **macos-bash** · `m08.file-management.append-file.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printf '%s\n' demo >> note.txt`
  - Operandos fixos: `'%s\n' demo >> note.txt`
  - Dependências: `builtin` · `shell`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **macos-zsh** · `m08.file-management.append-file.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printf '%s\n' demo >> note.txt`
  - Operandos fixos: `'%s\n' demo >> note.txt`
  - Dependências: `builtin` · `shell`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **windows-cmd** · `m08.file-management.append-file.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `echo demo>>note.txt`
  - Operandos fixos: `demo>>note.txt`
  - Dependências: `builtin` · `shell`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-management.append-file.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Add-Content -LiteralPath note.txt -Value 'demo' -Encoding ascii`
  - Operandos fixos: `-LiteralPath note.txt -Value 'demo' -Encoding ascii`
  - Dependências: `Add-Content` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-management.append-file.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Add-Content -LiteralPath note.txt -Value 'demo' -Encoding ascii`
  - Operandos fixos: `-LiteralPath note.txt -Value 'demo' -Encoding ascii`
  - Dependências: `Add-Content` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.create-files` · `lookup-only`

### Copiar arquivo (m08.file-management.copy-file)

Copie a origem regular note.txt ao destino ausente fresh.txt; confira bytes exatos depois.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: note.txt próprio com bytes fictícios e demo/ sem links. Destinos fresh ou renamed ausentes salvo fixture existente de append/exclusão.

Efeito: Cria ou altera caminhos próprios da fixture.

Segurança: Confira raiz confiável, pai e alvo exato; rejeite links, junctions e destinos novos ocupados. Append só em regular próprio. Compare estado anterior e limpe.

- **ubuntu-bash** · `m08.file-management.copy-file.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `cp note.txt fresh.txt`
  - Operandos fixos: `note.txt fresh.txt`
  - Dependências: `cp` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **macos-bash** · `m08.file-management.copy-file.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `cp note.txt fresh.txt`
  - Operandos fixos: `note.txt fresh.txt`
  - Dependências: `cp` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **macos-zsh** · `m08.file-management.copy-file.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `cp note.txt fresh.txt`
  - Operandos fixos: `note.txt fresh.txt`
  - Dependências: `cp` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **windows-cmd** · `m08.file-management.copy-file.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `copy /b note.txt fresh.txt`
  - Operandos fixos: `/b note.txt fresh.txt`
  - Dependências: `builtin` · `shell`
  - Entrada: `fixture-path` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-management.copy-file.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Copy-Item -LiteralPath note.txt -Destination fresh.txt`
  - Operandos fixos: `-LiteralPath note.txt -Destination fresh.txt`
  - Dependências: `Copy-Item` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-management.copy-file.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Copy-Item -LiteralPath note.txt -Destination fresh.txt`
  - Operandos fixos: `-LiteralPath note.txt -Destination fresh.txt`
  - Dependências: `Copy-Item` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.create-files` · `lookup-only`

### Copiar diretório (m08.file-management.copy-directory)

Copie árvore demo pequena sem links ao diretório fresh ausente; confira árvore e bytes independentemente.

Detalhes: XCOPY /E /I ignora arquivos ocultos e de sistema sem /H; limite a fixture a entradas comuns visíveis e não de sistema e compare membros, diretórios vazios e bytes.

Fixture: note.txt próprio com bytes fictícios e demo/ sem links. Destinos fresh ou renamed ausentes salvo fixture existente de append/exclusão.

Efeito: Cria ou altera caminhos próprios da fixture.

Segurança: Confira raiz confiável, pai e alvo exato; rejeite links, junctions e destinos novos ocupados. Append só em regular próprio. Compare estado anterior e limpe.

- **ubuntu-bash** · `m08.file-management.copy-directory.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `cp -R demo fresh`
  - Operandos fixos: `-R demo fresh`
  - Dependências: `cp` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **macos-bash** · `m08.file-management.copy-directory.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `cp -R demo fresh`
  - Operandos fixos: `-R demo fresh`
  - Dependências: `cp` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **macos-zsh** · `m08.file-management.copy-directory.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `cp -R demo fresh`
  - Operandos fixos: `-R demo fresh`
  - Dependências: `cp` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **windows-cmd** · `m08.file-management.copy-directory.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `xcopy demo fresh /E /I`
  - Operandos fixos: `demo fresh /E /I`
  - Dependências: `xcopy.exe` · `tool`
  - Entrada: `fixture-path` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-management.copy-directory.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Copy-Item -LiteralPath demo -Destination fresh -Recurse`
  - Operandos fixos: `-LiteralPath demo -Destination fresh -Recurse`
  - Dependências: `Copy-Item` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-management.copy-directory.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Copy-Item -LiteralPath demo -Destination fresh -Recurse`
  - Operandos fixos: `-LiteralPath demo -Destination fresh -Recurse`
  - Dependências: `Copy-Item` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.create-files` · `lookup-only`

### Mover arquivo (m08.file-management.move-file)

Mova note.txt regular próprio para fresh.txt ausente no mesmo workspace; confira ambos os caminhos.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: note.txt próprio com bytes fictícios e demo/ sem links. Destinos fresh ou renamed ausentes salvo fixture existente de append/exclusão.

Efeito: Cria ou altera caminhos próprios da fixture.

Segurança: Confira raiz confiável, pai e alvo exato; rejeite links, junctions e destinos novos ocupados. Append só em regular próprio. Compare estado anterior e limpe.

- **ubuntu-bash** · `m08.file-management.move-file.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `mv note.txt fresh.txt`
  - Operandos fixos: `note.txt fresh.txt`
  - Dependências: `mv` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **macos-bash** · `m08.file-management.move-file.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `mv note.txt fresh.txt`
  - Operandos fixos: `note.txt fresh.txt`
  - Dependências: `mv` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **macos-zsh** · `m08.file-management.move-file.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `mv note.txt fresh.txt`
  - Operandos fixos: `note.txt fresh.txt`
  - Dependências: `mv` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **windows-cmd** · `m08.file-management.move-file.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `move note.txt fresh.txt`
  - Operandos fixos: `note.txt fresh.txt`
  - Dependências: `builtin` · `shell`
  - Entrada: `fixture-path` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-management.move-file.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Move-Item -LiteralPath note.txt -Destination fresh.txt`
  - Operandos fixos: `-LiteralPath note.txt -Destination fresh.txt`
  - Dependências: `Move-Item` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-management.move-file.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Move-Item -LiteralPath note.txt -Destination fresh.txt`
  - Operandos fixos: `-LiteralPath note.txt -Destination fresh.txt`
  - Dependências: `Move-Item` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.create-files` · `lookup-only`

### Renomear item (m08.file-management.rename-entry)

Renomeie arquivo regular próprio no diretório atual; o novo nome deve estar livre.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: note.txt próprio com bytes fictícios e demo/ sem links. Destinos fresh ou renamed ausentes salvo fixture existente de append/exclusão.

Efeito: Cria ou altera caminhos próprios da fixture.

Segurança: Confira raiz confiável, pai e alvo exato; rejeite links, junctions e destinos novos ocupados. Append só em regular próprio. Compare estado anterior e limpe.

- **ubuntu-bash** · `m08.file-management.rename-entry.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `mv note.txt renamed.txt`
  - Operandos fixos: `note.txt renamed.txt`
  - Dependências: `mv` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **macos-bash** · `m08.file-management.rename-entry.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `mv note.txt renamed.txt`
  - Operandos fixos: `note.txt renamed.txt`
  - Dependências: `mv` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **macos-zsh** · `m08.file-management.rename-entry.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `mv note.txt renamed.txt`
  - Operandos fixos: `note.txt renamed.txt`
  - Dependências: `mv` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **windows-cmd** · `m08.file-management.rename-entry.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `ren note.txt renamed.txt`
  - Operandos fixos: `note.txt renamed.txt`
  - Dependências: `builtin` · `shell`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-management.rename-entry.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Rename-Item -LiteralPath note.txt -NewName renamed.txt`
  - Operandos fixos: `-LiteralPath note.txt -NewName renamed.txt`
  - Dependências: `Rename-Item` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-management.rename-entry.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Rename-Item -LiteralPath note.txt -NewName renamed.txt`
  - Operandos fixos: `-LiteralPath note.txt -NewName renamed.txt`
  - Dependências: `Rename-Item` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.create-files` · `lookup-only`

### Remover arquivo com segurança (m08.file-management.remove-file)

Remova apenas fresh.txt regular descartável após conferir identidade e tipo; sem curinga ou exclusão recursiva.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: note.txt próprio com bytes fictícios e demo/ sem links. Destinos fresh ou renamed ausentes salvo fixture existente de append/exclusão.

Efeito: Remove exatamente a fixture própria conferida.

Segurança: Ilustrativo até verificar independentemente arquivo regular próprio ou diretório vazio. Rejeite links, junctions, curingas e força recursiva. Preserve sentinela externa.

- **ubuntu-bash** · `m08.file-management.remove-file.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `rm -i fresh.txt`
  - Operandos fixos: `-i fresh.txt`
  - Dependências: `rm` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **macos-bash** · `m08.file-management.remove-file.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `rm -i fresh.txt`
  - Operandos fixos: `-i fresh.txt`
  - Dependências: `rm` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **macos-zsh** · `m08.file-management.remove-file.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `rm -i fresh.txt`
  - Operandos fixos: `-i fresh.txt`
  - Dependências: `rm` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **windows-cmd** · `m08.file-management.remove-file.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `del /p fresh.txt`
  - Operandos fixos: `/p fresh.txt`
  - Dependências: `builtin` · `shell`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-management.remove-file.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Remove-Item -LiteralPath fresh.txt -Confirm`
  - Operandos fixos: `-LiteralPath fresh.txt -Confirm`
  - Dependências: `Remove-Item` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-management.remove-file.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Remove-Item -LiteralPath fresh.txt -Confirm`
  - Operandos fixos: `-LiteralPath fresh.txt -Confirm`
  - Dependências: `Remove-Item` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m01.create-files` · `lookup-only`

### Remover diretório vazio (m08.file-management.remove-empty-directory)

Remova apenas o diretório fresh vazio verificado sem link; nunca substitua por opção recursiva forçada.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: note.txt próprio com bytes fictícios e demo/ sem links. Destinos fresh ou renamed ausentes salvo fixture existente de append/exclusão.

Efeito: Remove exatamente a fixture própria conferida.

Segurança: Ilustrativo até verificar independentemente arquivo regular próprio ou diretório vazio. Rejeite links, junctions, curingas e força recursiva. Preserve sentinela externa.

- **ubuntu-bash** · `m08.file-management.remove-empty-directory.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `rmdir fresh`
  - Operandos fixos: `fresh`
  - Dependências: `rmdir` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **macos-bash** · `m08.file-management.remove-empty-directory.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `rmdir fresh`
  - Operandos fixos: `fresh`
  - Dependências: `rmdir` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **macos-zsh** · `m08.file-management.remove-empty-directory.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `rmdir fresh`
  - Operandos fixos: `fresh`
  - Dependências: `rmdir` · `tool`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **windows-cmd** · `m08.file-management.remove-empty-directory.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `rmdir fresh`
  - Operandos fixos: `fresh`
  - Dependências: `builtin` · `shell`
  - Entrada: `fixture-path` · Saída: `state`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-management.remove-empty-directory.windows-powershell-5.1` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-management.remove-empty-directory.windows-powershell-7` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m01.create-files` · `lookup-only`

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior](../filesystem-navigation/README.pt-BR.md) · [Próximo](../file-search/README.pt-BR.md)
