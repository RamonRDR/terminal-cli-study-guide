# Fluxos e pipelines

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar redirecionamento e pipelines sem assumir tipos de saída equivalentes

## Escopo

Uma entrada por intenção lógica. Só operandos fictícios fixos. Tipos de saída descrevem forma pretendida, não resultados capturados. Encoding, locale, erros e objetos diferem. Nenhuma compatibilidade nativa inferida pelo nome.

Aulas e projetos relacionados (apenas consulta): [Fluxos de entrada e saída](../../modules/m02/streams/README.pt-BR.md) · [Redirecionamento](../../modules/m02/redirection/README.pt-BR.md) · [Pipelines e objetos](../../modules/m02/pipelines/README.pt-BR.md)

[Catálogo canônico](../../curriculum/command-catalog.json) · [Especificação técnica](../../docs/specs/command-reference/README.pt-BR.md)

## Operações

### Escrever na saída padrão (m08.streams-pipelines.write-stdout)

Emita marcador fixo na saída padrão; saída de sucesso PowerShell é fluxo de objetos antes de conversão nativa.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Marcadores fictícios demo/error; note.txt regular com linhas conhecidas e fresh.txt ausente salvo alvo append próprio. Compare bytes só sob encoding definido.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.streams-pipelines.write-stdout.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printf '%s\n' demo`
  - Operandos fixos: `'%s\n' demo`
  - Dependências: `builtin` · `shell`
  - Entrada: `literal-marker` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.streams` · `lookup-only`
- **macos-bash** · `m08.streams-pipelines.write-stdout.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printf '%s\n' demo`
  - Operandos fixos: `'%s\n' demo`
  - Dependências: `builtin` · `shell`
  - Entrada: `literal-marker` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.streams` · `lookup-only`
- **macos-zsh** · `m08.streams-pipelines.write-stdout.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printf '%s\n' demo`
  - Operandos fixos: `'%s\n' demo`
  - Dependências: `builtin` · `shell`
  - Entrada: `literal-marker` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.streams` · `lookup-only`
- **windows-cmd** · `m08.streams-pipelines.write-stdout.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `echo demo`
  - Operandos fixos: `demo`
  - Dependências: `builtin` · `shell`
  - Entrada: `literal-marker` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-5.1** · `m08.streams-pipelines.write-stdout.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Write-Output 'demo'`
  - Operandos fixos: `'demo'`
  - Dependências: `Write-Output` · `tool`
  - Entrada: `literal-marker` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-7** · `m08.streams-pipelines.write-stdout.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Write-Output 'demo'`
  - Operandos fixos: `'demo'`
  - Dependências: `Write-Output` · `tool`
  - Entrada: `literal-marker` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m02.streams` · `lookup-only`

### Escrever na saída de erro (m08.streams-pipelines.write-stderr)

Emita diagnóstico fictício; registros de erro PowerShell não equivalem aos bytes stderr nativos.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Marcadores fictícios demo/error; note.txt regular com linhas conhecidas e fresh.txt ausente salvo alvo append próprio. Compare bytes só sob encoding definido.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.streams-pipelines.write-stderr.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printf '%s\n' demo-error >&2`
  - Operandos fixos: `'%s\n' demo-error >&2`
  - Dependências: `builtin` · `shell`
  - Entrada: `literal-marker` · Saída: `text:stderr`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.streams` · `lookup-only`
- **macos-bash** · `m08.streams-pipelines.write-stderr.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printf '%s\n' demo-error >&2`
  - Operandos fixos: `'%s\n' demo-error >&2`
  - Dependências: `builtin` · `shell`
  - Entrada: `literal-marker` · Saída: `text:stderr`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.streams` · `lookup-only`
- **macos-zsh** · `m08.streams-pipelines.write-stderr.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printf '%s\n' demo-error >&2`
  - Operandos fixos: `'%s\n' demo-error >&2`
  - Dependências: `builtin` · `shell`
  - Entrada: `literal-marker` · Saída: `text:stderr`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.streams` · `lookup-only`
- **windows-cmd** · `m08.streams-pipelines.write-stderr.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `echo demo-error 1>&2`
  - Operandos fixos: `demo-error 1>&2`
  - Dependências: `builtin` · `shell`
  - Entrada: `literal-marker` · Saída: `text:stderr`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-5.1** · `m08.streams-pipelines.write-stderr.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Write-Error 'demo-error'`
  - Operandos fixos: `'demo-error'`
  - Dependências: `Write-Error` · `tool`
  - Entrada: `literal-marker` · Saída: `object:ErrorRecord`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-7** · `m08.streams-pipelines.write-stderr.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Write-Error 'demo-error'`
  - Operandos fixos: `'demo-error'`
  - Dependências: `Write-Error` · `tool`
  - Entrada: `literal-marker` · Saída: `object:ErrorRecord`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m02.streams` · `lookup-only`

### Redirecionar saída padrão (m08.streams-pipelines.redirect-stdout)

Redirecione marcador fixo a arquivo próprio novo; pode truncar e encoding difere.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Marcadores fictícios demo/error; note.txt regular com linhas conhecidas e fresh.txt ausente salvo alvo append próprio. Compare bytes só sob encoding definido.

Efeito: Cria ou altera caminhos próprios da fixture.

Segurança: Confira raiz confiável, pai e alvo exato; rejeite links, junctions e destinos novos ocupados. Append só em regular próprio. Compare estado anterior e limpe.

- **ubuntu-bash** · `m08.streams-pipelines.redirect-stdout.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printf '%s\n' demo > fresh.txt`
  - Operandos fixos: `'%s\n' demo > fresh.txt`
  - Dependências: `builtin` · `shell`
  - Entrada: `literal-marker` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.streams` · `lookup-only`
- **macos-bash** · `m08.streams-pipelines.redirect-stdout.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printf '%s\n' demo > fresh.txt`
  - Operandos fixos: `'%s\n' demo > fresh.txt`
  - Dependências: `builtin` · `shell`
  - Entrada: `literal-marker` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.streams` · `lookup-only`
- **macos-zsh** · `m08.streams-pipelines.redirect-stdout.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printf '%s\n' demo > fresh.txt`
  - Operandos fixos: `'%s\n' demo > fresh.txt`
  - Dependências: `builtin` · `shell`
  - Entrada: `literal-marker` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.streams` · `lookup-only`
- **windows-cmd** · `m08.streams-pipelines.redirect-stdout.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `echo demo>fresh.txt`
  - Operandos fixos: `demo>fresh.txt`
  - Dependências: `builtin` · `shell`
  - Entrada: `literal-marker` · Saída: `state`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-5.1** · `m08.streams-pipelines.redirect-stdout.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Write-Output 'demo' > fresh.txt`
  - Operandos fixos: `'demo' > fresh.txt`
  - Dependências: `Write-Output` · `tool`
  - Entrada: `literal-marker` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-7** · `m08.streams-pipelines.redirect-stdout.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Write-Output 'demo' > fresh.txt`
  - Operandos fixos: `'demo' > fresh.txt`
  - Dependências: `Write-Output` · `tool`
  - Entrada: `literal-marker` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m02.streams` · `lookup-only`

### Acrescentar saída padrão (m08.streams-pipelines.append-stdout)

Acrescente saída de sucesso a arquivo próprio verificado; confira encoding anterior antes de misturar fluxos.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Marcadores fictícios demo/error; note.txt regular com linhas conhecidas e fresh.txt ausente salvo alvo append próprio. Compare bytes só sob encoding definido.

Efeito: Cria ou altera caminhos próprios da fixture.

Segurança: Confira raiz confiável, pai e alvo exato; rejeite links, junctions e destinos novos ocupados. Append só em regular próprio. Compare estado anterior e limpe.

- **ubuntu-bash** · `m08.streams-pipelines.append-stdout.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printf '%s\n' demo >> note.txt`
  - Operandos fixos: `'%s\n' demo >> note.txt`
  - Dependências: `builtin` · `shell`
  - Entrada: `literal-marker` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.streams` · `lookup-only`
- **macos-bash** · `m08.streams-pipelines.append-stdout.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printf '%s\n' demo >> note.txt`
  - Operandos fixos: `'%s\n' demo >> note.txt`
  - Dependências: `builtin` · `shell`
  - Entrada: `literal-marker` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.streams` · `lookup-only`
- **macos-zsh** · `m08.streams-pipelines.append-stdout.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printf '%s\n' demo >> note.txt`
  - Operandos fixos: `'%s\n' demo >> note.txt`
  - Dependências: `builtin` · `shell`
  - Entrada: `literal-marker` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.streams` · `lookup-only`
- **windows-cmd** · `m08.streams-pipelines.append-stdout.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `echo demo>>note.txt`
  - Operandos fixos: `demo>>note.txt`
  - Dependências: `builtin` · `shell`
  - Entrada: `literal-marker` · Saída: `state`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-5.1** · `m08.streams-pipelines.append-stdout.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Write-Output 'demo' >> note.txt`
  - Operandos fixos: `'demo' >> note.txt`
  - Dependências: `Write-Output` · `tool`
  - Entrada: `literal-marker` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-7** · `m08.streams-pipelines.append-stdout.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Write-Output 'demo' >> note.txt`
  - Operandos fixos: `'demo' >> note.txt`
  - Dependências: `Write-Output` · `tool`
  - Entrada: `literal-marker` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m02.streams` · `lookup-only`

### Redirecionar saída de erro (m08.streams-pipelines.redirect-stderr)

Capture diagnóstico fixo em arquivo novo; PowerShell formata registros de erro em vez de preservar bytes nativos.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Marcadores fictícios demo/error; note.txt regular com linhas conhecidas e fresh.txt ausente salvo alvo append próprio. Compare bytes só sob encoding definido.

Efeito: Cria ou altera caminhos próprios da fixture.

Segurança: Confira raiz confiável, pai e alvo exato; rejeite links, junctions e destinos novos ocupados. Append só em regular próprio. Compare estado anterior e limpe.

- **ubuntu-bash** · `m08.streams-pipelines.redirect-stderr.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `(printf '%s\n' demo-error >&2) 2> fresh.txt`
  - Operandos fixos: `'%s\n' demo-error >&2) 2> fresh.txt`
  - Dependências: `builtin` · `shell`
  - Entrada: `literal-marker` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.streams` · `lookup-only`
- **macos-bash** · `m08.streams-pipelines.redirect-stderr.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `(printf '%s\n' demo-error >&2) 2> fresh.txt`
  - Operandos fixos: `'%s\n' demo-error >&2) 2> fresh.txt`
  - Dependências: `builtin` · `shell`
  - Entrada: `literal-marker` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.streams` · `lookup-only`
- **macos-zsh** · `m08.streams-pipelines.redirect-stderr.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `(printf '%s\n' demo-error >&2) 2> fresh.txt`
  - Operandos fixos: `'%s\n' demo-error >&2) 2> fresh.txt`
  - Dependências: `builtin` · `shell`
  - Entrada: `literal-marker` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.streams` · `lookup-only`
- **windows-cmd** · `m08.streams-pipelines.redirect-stderr.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `(echo demo-error 1>&2) 2>fresh.txt`
  - Operandos fixos: `demo-error 1>&2) 2>fresh.txt`
  - Dependências: `builtin` · `shell`
  - Entrada: `literal-marker` · Saída: `state`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-5.1** · `m08.streams-pipelines.redirect-stderr.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Write-Error 'demo-error' 2> fresh.txt`
  - Operandos fixos: `'demo-error' 2> fresh.txt`
  - Dependências: `Write-Error` · `tool`
  - Entrada: `literal-marker` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-7** · `m08.streams-pipelines.redirect-stderr.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Write-Error 'demo-error' 2> fresh.txt`
  - Operandos fixos: `'demo-error' 2> fresh.txt`
  - Dependências: `Write-Error` · `tool`
  - Entrada: `literal-marker` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m02.streams` · `lookup-only`

### Combinar fluxos (m08.streams-pipelines.merge-streams)

Combine fluxos de sucesso e diagnóstico em arquivo próprio novo; ordem e tipo dependem do ambiente.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Marcadores fictícios demo/error; note.txt regular com linhas conhecidas e fresh.txt ausente salvo alvo append próprio. Compare bytes só sob encoding definido.

Efeito: Cria ou altera caminhos próprios da fixture.

Segurança: Confira raiz confiável, pai e alvo exato; rejeite links, junctions e destinos novos ocupados. Append só em regular próprio. Compare estado anterior e limpe.

- **ubuntu-bash** · `m08.streams-pipelines.merge-streams.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `(printf '%s\n' demo; printf '%s\n' error >&2) > fresh.txt 2>&1`
  - Operandos fixos: `'%s\n' demo; printf '%s\n' error >&2) > fresh.txt 2>&1`
  - Dependências: `builtin` · `shell`
  - Entrada: `literal-marker` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.streams` · `lookup-only`
- **macos-bash** · `m08.streams-pipelines.merge-streams.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `(printf '%s\n' demo; printf '%s\n' error >&2) > fresh.txt 2>&1`
  - Operandos fixos: `'%s\n' demo; printf '%s\n' error >&2) > fresh.txt 2>&1`
  - Dependências: `builtin` · `shell`
  - Entrada: `literal-marker` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.streams` · `lookup-only`
- **macos-zsh** · `m08.streams-pipelines.merge-streams.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `(printf '%s\n' demo; printf '%s\n' error >&2) > fresh.txt 2>&1`
  - Operandos fixos: `'%s\n' demo; printf '%s\n' error >&2) > fresh.txt 2>&1`
  - Dependências: `builtin` · `shell`
  - Entrada: `literal-marker` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.streams` · `lookup-only`
- **windows-cmd** · `m08.streams-pipelines.merge-streams.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `(echo demo & echo error 1>&2) >fresh.txt 2>&1`
  - Operandos fixos: `demo & echo error 1>&2) >fresh.txt 2>&1`
  - Dependências: `builtin` · `shell`
  - Entrada: `literal-marker` · Saída: `state`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-5.1** · `m08.streams-pipelines.merge-streams.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `& { Write-Output 'demo'; Write-Error 'error' } > fresh.txt 2>&1`
  - Operandos fixos: `{ Write-Output 'demo'; Write-Error 'error' } > fresh.txt 2>&1`
  - Dependências: `Write-Output`, `Write-Error` · `tool`
  - Entrada: `literal-marker` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-7** · `m08.streams-pipelines.merge-streams.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `& { Write-Output 'demo'; Write-Error 'error' } > fresh.txt 2>&1`
  - Operandos fixos: `{ Write-Output 'demo'; Write-Error 'error' } > fresh.txt 2>&1`
  - Dependências: `Write-Output`, `Write-Error` · `tool`
  - Entrada: `literal-marker` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m02.streams` · `lookup-only`

### Encadear saída (m08.streams-pipelines.pipe-output)

Encadeie saída fixa a consumidor; confira ambas as etapas e diferencie texto de objetos.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Marcadores fictícios demo/error; note.txt regular com linhas conhecidas e fresh.txt ausente salvo alvo append próprio. Compare bytes só sob encoding definido.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.streams-pipelines.pipe-output.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printf '%s\n' demo | grep -F demo`
  - Operandos fixos: `'%s\n' demo | grep -F demo`
  - Dependências: `builtin`, `grep` · `tool`
  - Entrada: `text-stream` · Saída: `text`
  - Resultado / erro: Diferencie match, ausência e falha de leitura/sintaxe; confira status específicos e registros.
  - Evidência: `none` · `m02.streams` · `lookup-only`
- **macos-bash** · `m08.streams-pipelines.pipe-output.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printf '%s\n' demo | grep -F demo`
  - Operandos fixos: `'%s\n' demo | grep -F demo`
  - Dependências: `builtin`, `grep` · `tool`
  - Entrada: `text-stream` · Saída: `text`
  - Resultado / erro: Diferencie match, ausência e falha de leitura/sintaxe; confira status específicos e registros.
  - Evidência: `none` · `m02.streams` · `lookup-only`
- **macos-zsh** · `m08.streams-pipelines.pipe-output.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printf '%s\n' demo | grep -F demo`
  - Operandos fixos: `'%s\n' demo | grep -F demo`
  - Dependências: `builtin`, `grep` · `tool`
  - Entrada: `text-stream` · Saída: `text`
  - Resultado / erro: Diferencie match, ausência e falha de leitura/sintaxe; confira status específicos e registros.
  - Evidência: `none` · `m02.streams` · `lookup-only`
- **windows-cmd** · `m08.streams-pipelines.pipe-output.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `echo demo|findstr /L demo`
  - Operandos fixos: `demo|findstr /L demo`
  - Dependências: `builtin`, `findstr.exe` · `tool`
  - Entrada: `text-stream` · Saída: `text`
  - Resultado / erro: Diferencie match, ausência e falha de leitura/sintaxe; confira status específicos e registros.
  - Evidência: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-5.1** · `m08.streams-pipelines.pipe-output.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Write-Output 'demo' | Where-Object { $_ -ceq 'demo' }`
  - Operandos fixos: `'demo' | Where-Object { $_ -ceq 'demo' }`
  - Dependências: `Write-Output`, `Where-Object` · `tool`
  - Entrada: `objects` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-7** · `m08.streams-pipelines.pipe-output.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Write-Output 'demo' | Where-Object { $_ -ceq 'demo' }`
  - Operandos fixos: `'demo' | Where-Object { $_ -ceq 'demo' }`
  - Dependências: `Write-Output`, `Where-Object` · `tool`
  - Entrada: `objects` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m02.streams` · `lookup-only`

### Fornecer entrada padrão (m08.streams-pipelines.provide-stdin)

Forneça conteúdo fixo a consumidor que lê stdin; entrada de objetos PowerShell é outro mecanismo.

Detalhes: Entrada PowerShell não equivale ao stdin POSIX portátil; sem variante exata alegada.

Fixture: Marcadores fictícios demo/error; note.txt regular com linhas conhecidas e fresh.txt ausente salvo alvo append próprio. Compare bytes só sob encoding definido.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.streams-pipelines.provide-stdin.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `wc -l < note.txt`
  - Operandos fixos: `-l < note.txt`
  - Dependências: `wc` · `tool`
  - Entrada: `text-stream` · Saída: `text:number`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.streams` · `lookup-only`
- **macos-bash** · `m08.streams-pipelines.provide-stdin.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `wc -l < note.txt`
  - Operandos fixos: `-l < note.txt`
  - Dependências: `wc` · `tool`
  - Entrada: `text-stream` · Saída: `text:number`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.streams` · `lookup-only`
- **macos-zsh** · `m08.streams-pipelines.provide-stdin.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `wc -l < note.txt`
  - Operandos fixos: `-l < note.txt`
  - Dependências: `wc` · `tool`
  - Entrada: `text-stream` · Saída: `text:number`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m02.streams` · `lookup-only`
- **windows-cmd** · `m08.streams-pipelines.provide-stdin.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `find /v /c "" < note.txt`
  - Operandos fixos: `/v /c "" < note.txt`
  - Dependências: `find.exe` · `tool`
  - Entrada: `text-stream` · Saída: `text:number`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-5.1** · `m08.streams-pipelines.provide-stdin.windows-powershell-5.1` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-7** · `m08.streams-pipelines.provide-stdin.windows-powershell-7` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m02.streams` · `lookup-only`

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior](../text-processing/README.pt-BR.md) · [Próximo](../environment-config/README.pt-BR.md)
