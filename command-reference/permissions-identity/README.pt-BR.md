# Permissões e identidade

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar operações de inspeção de identidade e acesso somente leitura

## Escopo

Uma entrada por intenção lógica. Só operandos fictícios fixos. Tipos de saída descrevem forma pretendida, não resultados capturados. Encoding, locale, erros e objetos diferem. Nenhuma compatibilidade nativa inferida pelo nome.

Aulas e projetos relacionados (apenas consulta): [Permissões e acesso](../../modules/m04/permissions/README.pt-BR.md) · [Identidade e privilégio mínimo](../../modules/m04/identity/README.pt-BR.md)

[Catálogo canônico](../../curriculum/command-catalog.json) · [Especificação técnica](../../docs/specs/command-reference/README.pt-BR.md)

## Operações

### Consultar usuário atual (m08.permissions-identity.current-user)

Consulte identidade atual localmente; oculte nomes e domínios reais antes de compartilhar saída.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Identidade local somente leitura ou note.txt regular próprio; nunca altere ACL, modo ou proprietário; oculte identidades reais.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.permissions-identity.current-user.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `whoami`
  - Operandos fixos: `(none)`
  - Dependências: `whoami` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.permissions` · `lookup-only`
- **macos-bash** · `m08.permissions-identity.current-user.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `whoami`
  - Operandos fixos: `(none)`
  - Dependências: `whoami` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.permissions` · `lookup-only`
- **macos-zsh** · `m08.permissions-identity.current-user.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `whoami`
  - Operandos fixos: `(none)`
  - Dependências: `whoami` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.permissions` · `lookup-only`
- **windows-cmd** · `m08.permissions-identity.current-user.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `whoami`
  - Operandos fixos: `(none)`
  - Dependências: `whoami.exe` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-5.1** · `m08.permissions-identity.current-user.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `whoami.exe`
  - Operandos fixos: `(none)`
  - Dependências: `whoami.exe` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `text`
  - Resultado / erro: Confira LASTEXITCODE imediato de executável nativo; saída textual não é registro de erro PowerShell.
  - Evidência: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-7** · `m08.permissions-identity.current-user.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `whoami.exe`
  - Operandos fixos: `(none)`
  - Dependências: `whoami.exe` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `text`
  - Resultado / erro: Confira LASTEXITCODE imediato de executável nativo; saída textual não é registro de erro PowerShell.
  - Evidência: `none` · `m04.permissions` · `lookup-only`

### Consultar identificador do usuário (m08.permissions-identity.user-id)

Consulte UID numérico efetivo POSIX ou SID do usuário Windows; formatos e modelos de identidade diferem.

Detalhes: POSIX id -u informa UID efetivo por padrão; saída de usuário do whoami no Windows descreve SID do usuário do token, não UID POSIX numérico.

Fixture: Identidade local somente leitura ou note.txt regular próprio; nunca altere ACL, modo ou proprietário; oculte identidades reais.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.permissions-identity.user-id.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `id -u`
  - Operandos fixos: `-u`
  - Dependências: `id` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `text:number`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.permissions` · `lookup-only`
- **macos-bash** · `m08.permissions-identity.user-id.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `id -u`
  - Operandos fixos: `-u`
  - Dependências: `id` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `text:number`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.permissions` · `lookup-only`
- **macos-zsh** · `m08.permissions-identity.user-id.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `id -u`
  - Operandos fixos: `-u`
  - Dependências: `id` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `text:number`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.permissions` · `lookup-only`
- **windows-cmd** · `m08.permissions-identity.user-id.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `whoami /user`
  - Operandos fixos: `/user`
  - Dependências: `whoami.exe` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-5.1** · `m08.permissions-identity.user-id.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `whoami.exe /user`
  - Operandos fixos: `/user`
  - Dependências: `whoami.exe` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `text`
  - Resultado / erro: Confira LASTEXITCODE imediato de executável nativo; saída textual não é registro de erro PowerShell.
  - Evidência: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-7** · `m08.permissions-identity.user-id.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `whoami.exe /user`
  - Operandos fixos: `/user`
  - Dependências: `whoami.exe` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `text`
  - Resultado / erro: Confira LASTEXITCODE imediato de executável nativo; saída textual não é registro de erro PowerShell.
  - Evidência: `none` · `m04.permissions` · `lookup-only`

### Consultar grupos (m08.permissions-identity.group-memberships)

Consulte grupos locais; a listagem não é uma decisão completa de acesso efetivo.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Identidade local somente leitura ou note.txt regular próprio; nunca altere ACL, modo ou proprietário; oculte identidades reais.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.permissions-identity.group-memberships.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `id -Gn`
  - Operandos fixos: `-Gn`
  - Dependências: `id` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.permissions` · `lookup-only`
- **macos-bash** · `m08.permissions-identity.group-memberships.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `id -Gn`
  - Operandos fixos: `-Gn`
  - Dependências: `id` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.permissions` · `lookup-only`
- **macos-zsh** · `m08.permissions-identity.group-memberships.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `id -Gn`
  - Operandos fixos: `-Gn`
  - Dependências: `id` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.permissions` · `lookup-only`
- **windows-cmd** · `m08.permissions-identity.group-memberships.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `whoami /groups`
  - Operandos fixos: `/groups`
  - Dependências: `whoami.exe` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-5.1** · `m08.permissions-identity.group-memberships.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `whoami.exe /groups`
  - Operandos fixos: `/groups`
  - Dependências: `whoami.exe` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `text`
  - Resultado / erro: Confira LASTEXITCODE imediato de executável nativo; saída textual não é registro de erro PowerShell.
  - Evidência: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-7** · `m08.permissions-identity.group-memberships.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `whoami.exe /groups`
  - Operandos fixos: `/groups`
  - Dependências: `whoami.exe` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `text`
  - Resultado / erro: Confira LASTEXITCODE imediato de executável nativo; saída textual não é registro de erro PowerShell.
  - Evidência: `none` · `m04.permissions` · `lookup-only`

### Consultar identidade efetiva (m08.permissions-identity.effective-identity)

Consulte identidade efetiva e atributos do token sem igualar UID efetivo POSIX a token Windows.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Identidade local somente leitura ou note.txt regular próprio; nunca altere ACL, modo ou proprietário; oculte identidades reais.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.permissions-identity.effective-identity.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `id`
  - Operandos fixos: `(none)`
  - Dependências: `id` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.permissions` · `lookup-only`
- **macos-bash** · `m08.permissions-identity.effective-identity.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `id`
  - Operandos fixos: `(none)`
  - Dependências: `id` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.permissions` · `lookup-only`
- **macos-zsh** · `m08.permissions-identity.effective-identity.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `id`
  - Operandos fixos: `(none)`
  - Dependências: `id` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.permissions` · `lookup-only`
- **windows-cmd** · `m08.permissions-identity.effective-identity.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `whoami /all`
  - Operandos fixos: `/all`
  - Dependências: `whoami.exe` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-5.1** · `m08.permissions-identity.effective-identity.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `whoami.exe /all`
  - Operandos fixos: `/all`
  - Dependências: `whoami.exe` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `text`
  - Resultado / erro: Confira LASTEXITCODE imediato de executável nativo; saída textual não é registro de erro PowerShell.
  - Evidência: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-7** · `m08.permissions-identity.effective-identity.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `whoami.exe /all`
  - Operandos fixos: `/all`
  - Dependências: `whoami.exe` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `text`
  - Resultado / erro: Confira LASTEXITCODE imediato de executável nativo; saída textual não é registro de erro PowerShell.
  - Evidência: `none` · `m04.permissions` · `lookup-only`

### Consultar modo de permissões (m08.permissions-identity.inspect-mode)

Consulte bits de permissão ou atributos Windows exibidos para fixture conhecida; atributos Windows não são bits POSIX.

Detalhes: Alternativas Windows exibem atributos, não bits POSIX; consulte ACL separadamente.

Fixture: Identidade local somente leitura ou note.txt regular próprio; nunca altere ACL, modo ou proprietário; oculte identidades reais.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.permissions-identity.inspect-mode.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `stat -c '%a' note.txt`
  - Operandos fixos: `-c '%a' note.txt`
  - Dependências: `stat` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.permissions` · `lookup-only`
- **macos-bash** · `m08.permissions-identity.inspect-mode.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `stat -f '%Lp' note.txt`
  - Operandos fixos: `-f '%Lp' note.txt`
  - Dependências: `stat` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.permissions` · `lookup-only`
- **macos-zsh** · `m08.permissions-identity.inspect-mode.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `stat -f '%Lp' note.txt`
  - Operandos fixos: `-f '%Lp' note.txt`
  - Dependências: `stat` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.permissions` · `lookup-only`
- **windows-cmd** · `m08.permissions-identity.inspect-mode.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `attrib note.txt`
  - Operandos fixos: `note.txt`
  - Dependências: `attrib.exe` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-5.1** · `m08.permissions-identity.inspect-mode.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `(Get-Item -LiteralPath note.txt).Attributes`
  - Operandos fixos: `-LiteralPath note.txt).Attributes`
  - Dependências: `Get-Item` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `object:FileAttributes`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-7** · `m08.permissions-identity.inspect-mode.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `(Get-Item -LiteralPath note.txt).Attributes`
  - Operandos fixos: `-LiteralPath note.txt).Attributes`
  - Dependências: `Get-Item` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `object:FileAttributes`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.permissions` · `lookup-only`

### Consultar proprietário (m08.permissions-identity.inspect-owner)

Consulte proprietário de note.txt fictício; propriedade não equivale a permissões efetivas completas.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Identidade local somente leitura ou note.txt regular próprio; nunca altere ACL, modo ou proprietário; oculte identidades reais.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.permissions-identity.inspect-owner.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `stat -c '%U' note.txt`
  - Operandos fixos: `-c '%U' note.txt`
  - Dependências: `stat` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.permissions` · `lookup-only`
- **macos-bash** · `m08.permissions-identity.inspect-owner.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `stat -f '%Su' note.txt`
  - Operandos fixos: `-f '%Su' note.txt`
  - Dependências: `stat` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.permissions` · `lookup-only`
- **macos-zsh** · `m08.permissions-identity.inspect-owner.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `stat -f '%Su' note.txt`
  - Operandos fixos: `-f '%Su' note.txt`
  - Dependências: `stat` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.permissions` · `lookup-only`
- **windows-cmd** · `m08.permissions-identity.inspect-owner.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `dir /q note.txt`
  - Operandos fixos: `/q note.txt`
  - Dependências: `builtin` · `shell`
  - Entrada: `local-identity/fixture` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-5.1** · `m08.permissions-identity.inspect-owner.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `(Get-Acl -LiteralPath note.txt).Owner`
  - Operandos fixos: `-LiteralPath note.txt).Owner`
  - Dependências: `Get-Acl` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-7** · `m08.permissions-identity.inspect-owner.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `(Get-Acl -LiteralPath note.txt).Owner`
  - Operandos fixos: `-LiteralPath note.txt).Owner`
  - Dependências: `Get-Acl` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.permissions` · `lookup-only`

### Consultar ACL (m08.permissions-identity.inspect-acl)

Leia ACL apenas da fixture; ferramentas e filesystem variam, listagem não simula acesso.

Detalhes: getfacl opcional; não instale apenas pelo exemplo.

Fixture: Identidade local somente leitura ou note.txt regular próprio; nunca altere ACL, modo ou proprietário; oculte identidades reais.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.permissions-identity.inspect-acl.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `getfacl note.txt`
  - Operandos fixos: `note.txt`
  - Dependências: `getfacl` · `optional` · Opcional; instalação não exigida
  - Entrada: `local-identity/fixture` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.permissions` · `lookup-only`
- **macos-bash** · `m08.permissions-identity.inspect-acl.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `ls -le note.txt`
  - Operandos fixos: `-le note.txt`
  - Dependências: `ls` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.permissions` · `lookup-only`
- **macos-zsh** · `m08.permissions-identity.inspect-acl.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `ls -le note.txt`
  - Operandos fixos: `-le note.txt`
  - Dependências: `ls` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.permissions` · `lookup-only`
- **windows-cmd** · `m08.permissions-identity.inspect-acl.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `icacls note.txt`
  - Operandos fixos: `note.txt`
  - Dependências: `icacls.exe` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-5.1** · `m08.permissions-identity.inspect-acl.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Acl -LiteralPath note.txt`
  - Operandos fixos: `-LiteralPath note.txt`
  - Dependências: `Get-Acl` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `object:FileSecurity`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-7** · `m08.permissions-identity.inspect-acl.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-Acl -LiteralPath note.txt`
  - Operandos fixos: `-LiteralPath note.txt`
  - Dependências: `Get-Acl` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `object:FileSecurity`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.permissions` · `lookup-only`

### Consultar restrições de acesso (m08.permissions-identity.inspect-access)

Consulte predicado de leitura ou restrições ACL exibidas para arquivo conhecido; sem teste de escrita nem garantia posterior.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Identidade local somente leitura ou note.txt regular próprio; nunca altere ACL, modo ou proprietário; oculte identidades reais.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.permissions-identity.inspect-access.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `test -r note.txt`
  - Operandos fixos: `-r note.txt`
  - Dependências: `builtin` · `shell`
  - Entrada: `local-identity/fixture` · Saída: `status`
  - Resultado / erro: Zero indica condição satisfeita; predicado falso é contraste esperado.
  - Evidência: `none` · `m04.permissions` · `lookup-only`
- **macos-bash** · `m08.permissions-identity.inspect-access.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `test -r note.txt`
  - Operandos fixos: `-r note.txt`
  - Dependências: `builtin` · `shell`
  - Entrada: `local-identity/fixture` · Saída: `status`
  - Resultado / erro: Zero indica condição satisfeita; predicado falso é contraste esperado.
  - Evidência: `none` · `m04.permissions` · `lookup-only`
- **macos-zsh** · `m08.permissions-identity.inspect-access.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `test -r note.txt`
  - Operandos fixos: `-r note.txt`
  - Dependências: `builtin` · `shell`
  - Entrada: `local-identity/fixture` · Saída: `status`
  - Resultado / erro: Zero indica condição satisfeita; predicado falso é contraste esperado.
  - Evidência: `none` · `m04.permissions` · `lookup-only`
- **windows-cmd** · `m08.permissions-identity.inspect-access.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `icacls note.txt`
  - Operandos fixos: `note.txt`
  - Dependências: `icacls.exe` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-5.1** · `m08.permissions-identity.inspect-access.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `(Get-Acl -LiteralPath note.txt).Access`
  - Operandos fixos: `-LiteralPath note.txt).Access`
  - Dependências: `Get-Acl` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `object:FileSystemAccessRule`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-7** · `m08.permissions-identity.inspect-access.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `(Get-Acl -LiteralPath note.txt).Access`
  - Operandos fixos: `-LiteralPath note.txt).Access`
  - Dependências: `Get-Acl` · `tool`
  - Entrada: `local-identity/fixture` · Saída: `object:FileSystemAccessRule`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.permissions` · `lookup-only`

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior](../process-job-control/README.pt-BR.md) · [Próximo](../system-resources/README.pt-BR.md)
