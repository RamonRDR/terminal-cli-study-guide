# Ambiente e configuração

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar operações de ambiente e configuração

## Escopo

Uma entrada por intenção lógica. Só operandos fictícios fixos. Tipos de saída descrevem forma pretendida, não resultados capturados. Encoding, locale, erros e objetos diferem. Nenhuma compatibilidade nativa inferida pelo nome.

Aulas e projetos relacionados (apenas consulta): [Variáveis de ambiente](../../modules/m03/environment/README.pt-BR.md) · [PATH e resolução](../../modules/m03/path-variable/README.pt-BR.md) · [Perfis e inicialização](../../modules/m03/profiles/README.pt-BR.md) · [Histórico e privacidade](../../modules/m03/shell-history/README.pt-BR.md)

[Catálogo canônico](../../curriculum/command-catalog.json) · [Especificação técnica](../../docs/specs/command-reference/README.pt-BR.md)

## Operações

### Ler variável de ambiente (m08.environment-config.read-env)

Leia apenas variável fictícia CLI_DEMO em filho descartável; diferencie ausente de vazia.

Detalhes: set CLI_DEMO no CMD é consulta por prefixo, não verificação de nome exato: confira antes que só as variáveis fictícias CLI_ existem no filho isolado. O CMD não mantém variável vazia, então ausente e vazia não se distinguem nele.

Fixture: Filho isolado com CLI_DEMO=demo e CLI_MODE=test fictícios; tools vazio confiável, sem perfis/histórico reais.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.environment-config.read-env.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printenv CLI_DEMO`
  - Operandos fixos: `CLI_DEMO`
  - Dependências: `printenv` · `tool`
  - Entrada: `session-environment` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m03.environment` · `lookup-only`
- **macos-bash** · `m08.environment-config.read-env.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printenv CLI_DEMO`
  - Operandos fixos: `CLI_DEMO`
  - Dependências: `printenv` · `tool`
  - Entrada: `session-environment` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m03.environment` · `lookup-only`
- **macos-zsh** · `m08.environment-config.read-env.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printenv CLI_DEMO`
  - Operandos fixos: `CLI_DEMO`
  - Dependências: `printenv` · `tool`
  - Entrada: `session-environment` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m03.environment` · `lookup-only`
- **windows-cmd** · `m08.environment-config.read-env.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `set CLI_DEMO`
  - Operandos fixos: `CLI_DEMO`
  - Dependências: `builtin` · `shell`
  - Entrada: `session-environment` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-5.1** · `m08.environment-config.read-env.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `$env:CLI_DEMO`
  - Operandos fixos: `(none)`
  - Dependências: `builtin` · `shell`
  - Entrada: `session-environment` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-7** · `m08.environment-config.read-env.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `$env:CLI_DEMO`
  - Operandos fixos: `(none)`
  - Dependências: `builtin` · `shell`
  - Entrada: `session-environment` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m03.environment` · `lookup-only`

### Definir ambiente da sessão (m08.environment-config.set-session-env)

Defina CLI_DEMO no processo descartável e filhos, nunca valor persistente de usuário ou máquina.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Filho isolado com CLI_DEMO=demo e CLI_MODE=test fictícios; tools vazio confiável, sem perfis/histórico reais.

Efeito: Altera apenas a sessão descartável.

Segurança: Use shell descartável separado com home e ambiente isolados. Confira alvos e encerre sessão.

- **ubuntu-bash** · `m08.environment-config.set-session-env.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `export CLI_DEMO=demo`
  - Operandos fixos: `CLI_DEMO=demo`
  - Dependências: `builtin` · `shell`
  - Entrada: `session-environment` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m03.environment` · `lookup-only`
- **macos-bash** · `m08.environment-config.set-session-env.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `export CLI_DEMO=demo`
  - Operandos fixos: `CLI_DEMO=demo`
  - Dependências: `builtin` · `shell`
  - Entrada: `session-environment` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m03.environment` · `lookup-only`
- **macos-zsh** · `m08.environment-config.set-session-env.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `export CLI_DEMO=demo`
  - Operandos fixos: `CLI_DEMO=demo`
  - Dependências: `builtin` · `shell`
  - Entrada: `session-environment` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m03.environment` · `lookup-only`
- **windows-cmd** · `m08.environment-config.set-session-env.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `set "CLI_DEMO=demo"`
  - Operandos fixos: `"CLI_DEMO=demo"`
  - Dependências: `builtin` · `shell`
  - Entrada: `session-environment` · Saída: `state`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-5.1** · `m08.environment-config.set-session-env.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `$env:CLI_DEMO = 'demo'`
  - Operandos fixos: `= 'demo'`
  - Dependências: `builtin` · `shell`
  - Entrada: `session-environment` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-7** · `m08.environment-config.set-session-env.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `$env:CLI_DEMO = 'demo'`
  - Operandos fixos: `= 'demo'`
  - Dependências: `builtin` · `shell`
  - Entrada: `session-environment` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m03.environment` · `lookup-only`

### Remover variável da sessão (m08.environment-config.unset-session-env)

Remova apenas a variável fictícia da sessão descartável; confirme ausência depois.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Filho isolado com CLI_DEMO=demo e CLI_MODE=test fictícios; tools vazio confiável, sem perfis/histórico reais.

Efeito: Altera apenas a sessão descartável.

Segurança: Use shell descartável separado com home e ambiente isolados. Confira alvos e encerre sessão.

- **ubuntu-bash** · `m08.environment-config.unset-session-env.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `unset CLI_DEMO`
  - Operandos fixos: `CLI_DEMO`
  - Dependências: `builtin` · `shell`
  - Entrada: `session-environment` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m03.environment` · `lookup-only`
- **macos-bash** · `m08.environment-config.unset-session-env.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `unset CLI_DEMO`
  - Operandos fixos: `CLI_DEMO`
  - Dependências: `builtin` · `shell`
  - Entrada: `session-environment` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m03.environment` · `lookup-only`
- **macos-zsh** · `m08.environment-config.unset-session-env.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `unset CLI_DEMO`
  - Operandos fixos: `CLI_DEMO`
  - Dependências: `builtin` · `shell`
  - Entrada: `session-environment` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m03.environment` · `lookup-only`
- **windows-cmd** · `m08.environment-config.unset-session-env.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `set "CLI_DEMO="`
  - Operandos fixos: `"CLI_DEMO="`
  - Dependências: `builtin` · `shell`
  - Entrada: `session-environment` · Saída: `state`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-5.1** · `m08.environment-config.unset-session-env.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Remove-Item -LiteralPath Env:CLI_DEMO`
  - Operandos fixos: `-LiteralPath Env:CLI_DEMO`
  - Dependências: `Remove-Item` · `tool`
  - Entrada: `session-environment` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-7** · `m08.environment-config.unset-session-env.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Remove-Item -LiteralPath Env:CLI_DEMO`
  - Operandos fixos: `-LiteralPath Env:CLI_DEMO`
  - Dependências: `Remove-Item` · `tool`
  - Entrada: `session-environment` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m03.environment` · `lookup-only`

### Listar variáveis com segurança (m08.environment-config.list-env)

Liste apenas valores de ambiente fictícios conhecidos; não despeje ambiente real com segredos.

Detalhes: set CLI_ no CMD lista toda variável cujo nome começa com CLI_; execute somente após conferir que o filho isolado contém apenas CLI_DEMO e CLI_MODE fictícias.

Fixture: Filho isolado com CLI_DEMO=demo e CLI_MODE=test fictícios; tools vazio confiável, sem perfis/histórico reais.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.environment-config.list-env.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printenv CLI_DEMO CLI_MODE`
  - Operandos fixos: `CLI_DEMO CLI_MODE`
  - Dependências: `printenv` · `tool`
  - Entrada: `session-environment` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m03.environment` · `lookup-only`
- **macos-bash** · `m08.environment-config.list-env.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printenv CLI_DEMO CLI_MODE`
  - Operandos fixos: `CLI_DEMO CLI_MODE`
  - Dependências: `printenv` · `tool`
  - Entrada: `session-environment` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m03.environment` · `lookup-only`
- **macos-zsh** · `m08.environment-config.list-env.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printenv CLI_DEMO CLI_MODE`
  - Operandos fixos: `CLI_DEMO CLI_MODE`
  - Dependências: `printenv` · `tool`
  - Entrada: `session-environment` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m03.environment` · `lookup-only`
- **windows-cmd** · `m08.environment-config.list-env.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `set CLI_`
  - Operandos fixos: `CLI_`
  - Dependências: `builtin` · `shell`
  - Entrada: `session-environment` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-5.1** · `m08.environment-config.list-env.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-ChildItem Env:CLI_DEMO,Env:CLI_MODE`
  - Operandos fixos: `Env:CLI_DEMO,Env:CLI_MODE`
  - Dependências: `Get-ChildItem` · `tool`
  - Entrada: `session-environment` · Saída: `object:DictionaryEntry`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-7** · `m08.environment-config.list-env.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-ChildItem Env:CLI_DEMO,Env:CLI_MODE`
  - Operandos fixos: `Env:CLI_DEMO,Env:CLI_MODE`
  - Dependências: `Get-ChildItem` · `tool`
  - Entrada: `session-environment` · Saída: `object:DictionaryEntry`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m03.environment` · `lookup-only`

### Inspecionar PATH (m08.environment-config.inspect-path)

Consulte PATH localmente sem publicar caminhos reais; delimitadores POSIX e Windows diferem.

Detalhes: echo %PATH% no CMD exige valor definido sem caracteres especiais; se PATH estiver indefinido ou vazio, echo informa o modo echo em vez de um valor.

Fixture: Filho isolado com CLI_DEMO=demo e CLI_MODE=test fictícios; tools vazio confiável, sem perfis/histórico reais.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.environment-config.inspect-path.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printf '%s\n' "$PATH"`
  - Operandos fixos: `'%s\n' "$PATH"`
  - Dependências: `builtin` · `shell`
  - Entrada: `session-environment` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m03.environment` · `lookup-only`
- **macos-bash** · `m08.environment-config.inspect-path.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printf '%s\n' "$PATH"`
  - Operandos fixos: `'%s\n' "$PATH"`
  - Dependências: `builtin` · `shell`
  - Entrada: `session-environment` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m03.environment` · `lookup-only`
- **macos-zsh** · `m08.environment-config.inspect-path.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printf '%s\n' "$PATH"`
  - Operandos fixos: `'%s\n' "$PATH"`
  - Dependências: `builtin` · `shell`
  - Entrada: `session-environment` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m03.environment` · `lookup-only`
- **windows-cmd** · `m08.environment-config.inspect-path.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `echo %PATH%`
  - Operandos fixos: `%PATH%`
  - Dependências: `builtin` · `shell`
  - Entrada: `session-environment` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-5.1** · `m08.environment-config.inspect-path.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `$env:PATH -split ';'`
  - Operandos fixos: `-split ';'`
  - Dependências: `builtin` · `shell`
  - Entrada: `session-environment` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-7** · `m08.environment-config.inspect-path.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `$env:PATH -split ';'`
  - Operandos fixos: `-split ';'`
  - Dependências: `builtin` · `shell`
  - Entrada: `session-environment` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m03.environment` · `lookup-only`

### Adicionar ao PATH do filho isolado (m08.environment-config.prepend-child-path)

Anteponha caminho absoluto verificado de tools vazio e confiável apenas em filho descartável; nunca adicione diretório atual ou executáveis desconhecidos.

Detalhes: Confira antes que o PATH herdado não está vazio e não tem entradas vazias ou relativas; PATH vazio deixa componente vazio final que pesquisa o diretório atual.

Fixture: Filho isolado com CLI_DEMO=demo e CLI_MODE=test fictícios; tools vazio confiável, sem perfis/histórico reais.

Efeito: Altera apenas a sessão descartável.

Segurança: Use shell descartável separado com home e ambiente isolados. Confira alvos e encerre sessão.

- **ubuntu-bash** · `m08.environment-config.prepend-child-path.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `export PATH="$PWD/tools:$PATH"`
  - Operandos fixos: `PATH="$PWD/tools:$PATH"`
  - Dependências: `builtin` · `shell`
  - Entrada: `session-environment` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m03.environment` · `lookup-only`
- **macos-bash** · `m08.environment-config.prepend-child-path.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `export PATH="$PWD/tools:$PATH"`
  - Operandos fixos: `PATH="$PWD/tools:$PATH"`
  - Dependências: `builtin` · `shell`
  - Entrada: `session-environment` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m03.environment` · `lookup-only`
- **macos-zsh** · `m08.environment-config.prepend-child-path.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `export PATH="$PWD/tools:$PATH"`
  - Operandos fixos: `PATH="$PWD/tools:$PATH"`
  - Dependências: `builtin` · `shell`
  - Entrada: `session-environment` · Saída: `state`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m03.environment` · `lookup-only`
- **windows-cmd** · `m08.environment-config.prepend-child-path.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `set "PATH=%CD%\tools;%PATH%"`
  - Operandos fixos: `"PATH=%CD%\tools;%PATH%"`
  - Dependências: `builtin` · `shell`
  - Entrada: `session-environment` · Saída: `state`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-5.1** · `m08.environment-config.prepend-child-path.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `$env:PATH = (Join-Path $PWD.Path 'tools') + ';' + $env:PATH`
  - Operandos fixos: `= (Join-Path $PWD.Path 'tools') + ';' + $env:PATH`
  - Dependências: `Join-Path` · `tool`
  - Entrada: `session-environment` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-7** · `m08.environment-config.prepend-child-path.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `$env:PATH = (Join-Path $PWD.Path 'tools') + ';' + $env:PATH`
  - Operandos fixos: `= (Join-Path $PWD.Path 'tools') + ';' + $env:PATH`
  - Dependências: `Join-Path` · `tool`
  - Entrada: `session-environment` · Saída: `state`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m03.environment` · `lookup-only`

### Consultar local do perfil (m08.environment-config.inspect-profile)

Consulte apenas o caminho esperado do perfil isolado; não execute ou edite arquivo real de inicialização.

Detalhes: Somente caminhos esperados de exemplo, não prova do arquivo carregado.

Fixture: Filho isolado com CLI_DEMO=demo e CLI_MODE=test fictícios; tools vazio confiável, sem perfis/histórico reais.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.environment-config.inspect-profile.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printf '%s\n' "$HOME/.bashrc"`
  - Operandos fixos: `'%s\n' "$HOME/.bashrc"`
  - Dependências: `builtin` · `shell`
  - Entrada: `session-environment` · Saída: `text:path`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m03.environment` · `lookup-only`
- **macos-bash** · `m08.environment-config.inspect-profile.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printf '%s\n' "$HOME/.bashrc"`
  - Operandos fixos: `'%s\n' "$HOME/.bashrc"`
  - Dependências: `builtin` · `shell`
  - Entrada: `session-environment` · Saída: `text:path`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m03.environment` · `lookup-only`
- **macos-zsh** · `m08.environment-config.inspect-profile.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `printf '%s\n' "$HOME/.zshrc"`
  - Operandos fixos: `'%s\n' "$HOME/.zshrc"`
  - Dependências: `builtin` · `shell`
  - Entrada: `session-environment` · Saída: `text:path`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m03.environment` · `lookup-only`
- **windows-cmd** · `m08.environment-config.inspect-profile.windows-cmd` · `unavailable`. Sem recurso diretamente correspondente no shell; fluxos externos distintos podem existir.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-5.1** · `m08.environment-config.inspect-profile.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `$PROFILE`
  - Operandos fixos: `(none)`
  - Dependências: `builtin` · `shell`
  - Entrada: `session-environment` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-7** · `m08.environment-config.inspect-profile.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `$PROFILE`
  - Operandos fixos: `(none)`
  - Dependências: `builtin` · `shell`
  - Entrada: `session-environment` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m03.environment` · `lookup-only`

### Consultar histórico fictício (m08.environment-config.inspect-history)

Consulte sessão isolada contendo apenas comandos fictícios; sem alteração persistente ou divulgação de histórico real.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Filho isolado com CLI_DEMO=demo e CLI_MODE=test fictícios; tools vazio confiável, sem perfis/histórico reais.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.environment-config.inspect-history.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `history`
  - Operandos fixos: `(none)`
  - Dependências: `builtin` · `shell`
  - Entrada: `session-environment` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m03.environment` · `lookup-only`
- **macos-bash** · `m08.environment-config.inspect-history.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `history`
  - Operandos fixos: `(none)`
  - Dependências: `builtin` · `shell`
  - Entrada: `session-environment` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m03.environment` · `lookup-only`
- **macos-zsh** · `m08.environment-config.inspect-history.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `history`
  - Operandos fixos: `(none)`
  - Dependências: `builtin` · `shell`
  - Entrada: `session-environment` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m03.environment` · `lookup-only`
- **windows-cmd** · `m08.environment-config.inspect-history.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `doskey /history`
  - Operandos fixos: `/history`
  - Dependências: `doskey.exe` · `tool`
  - Entrada: `session-environment` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-5.1** · `m08.environment-config.inspect-history.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-History`
  - Operandos fixos: `(none)`
  - Dependências: `Get-History` · `tool`
  - Entrada: `session-environment` · Saída: `object:HistoryInfo`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-7** · `m08.environment-config.inspect-history.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-History`
  - Operandos fixos: `(none)`
  - Dependências: `Get-History` · `tool`
  - Entrada: `session-environment` · Saída: `object:HistoryInfo`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m03.environment` · `lookup-only`

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior](../streams-pipelines/README.pt-BR.md) · [Próximo](../process-job-control/README.pt-BR.md)
