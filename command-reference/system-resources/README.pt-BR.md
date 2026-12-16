# Sistema e recursos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar operações de inspeção de sistema e recursos

## Escopo

Uma entrada por intenção lógica. Só operandos fictícios fixos. Tipos de saída descrevem forma pretendida, não resultados capturados. Encoding, locale, erros e objetos diferem. Nenhuma compatibilidade nativa inferida pelo nome.

Aulas e projetos relacionados (apenas consulta): [Informações de sistema e recursos](../../modules/m04/system-info/README.pt-BR.md)

[Catálogo canônico](../../curriculum/command-catalog.json) · [Especificação técnica](../../docs/specs/command-reference/README.pt-BR.md)

## Operações

### Consultar versão do SO (m08.system-resources.os-version)

Leia informações locais de versão do sistema; versões do kernel e distribuição são distintas.

Detalhes: Windows PowerShell 5.1 lê OSVersion pelo .NET Framework legado, que pode informar versão de compatibilidade; é metadado informado pelo runtime, não oracle independente do SO.

Fixture: Informação local somente leitura; consulte volume do workspace descartável, oculte detalhes reais.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.system-resources.os-version.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `cat /etc/os-release`
  - Operandos fixos: `/etc/os-release`
  - Dependências: `cat` · `tool`
  - Entrada: `local-system` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.system-info` · `lookup-only`
- **macos-bash** · `m08.system-resources.os-version.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `sw_vers`
  - Operandos fixos: `(none)`
  - Dependências: `sw_vers` · `tool`
  - Entrada: `local-system` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.system-info` · `lookup-only`
- **macos-zsh** · `m08.system-resources.os-version.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `sw_vers`
  - Operandos fixos: `(none)`
  - Dependências: `sw_vers` · `tool`
  - Entrada: `local-system` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.system-info` · `lookup-only`
- **windows-cmd** · `m08.system-resources.os-version.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `ver`
  - Operandos fixos: `(none)`
  - Dependências: `builtin` · `shell`
  - Entrada: `local-system` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-5.1** · `m08.system-resources.os-version.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `[Environment]::OSVersion.Version`
  - Operandos fixos: `(none)`
  - Dependências: `dotnet` · `tool`
  - Entrada: `local-system` · Saída: `object:Version`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-7** · `m08.system-resources.os-version.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `[Environment]::OSVersion.Version`
  - Operandos fixos: `(none)`
  - Dependências: `dotnet` · `tool`
  - Entrada: `local-system` · Saída: `object:Version`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.system-info` · `lookup-only`

### Consultar versão do kernel (m08.system-resources.kernel-version)

Consulte kernel ou build do SO informado; não equipare metadados Windows a release de kernel POSIX.

Detalhes: Windows PowerShell 5.1 lê OSVersion pelo .NET Framework legado, que pode informar versão de compatibilidade; trate como metadado informado pelo runtime.

Fixture: Informação local somente leitura; consulte volume do workspace descartável, oculte detalhes reais.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.system-resources.kernel-version.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `uname -r`
  - Operandos fixos: `-r`
  - Dependências: `uname` · `tool`
  - Entrada: `local-system` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.system-info` · `lookup-only`
- **macos-bash** · `m08.system-resources.kernel-version.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `uname -r`
  - Operandos fixos: `-r`
  - Dependências: `uname` · `tool`
  - Entrada: `local-system` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.system-info` · `lookup-only`
- **macos-zsh** · `m08.system-resources.kernel-version.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `uname -r`
  - Operandos fixos: `-r`
  - Dependências: `uname` · `tool`
  - Entrada: `local-system` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.system-info` · `lookup-only`
- **windows-cmd** · `m08.system-resources.kernel-version.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `ver`
  - Operandos fixos: `(none)`
  - Dependências: `builtin` · `shell`
  - Entrada: `local-system` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-5.1** · `m08.system-resources.kernel-version.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `[Environment]::OSVersion.Version`
  - Operandos fixos: `(none)`
  - Dependências: `dotnet` · `tool`
  - Entrada: `local-system` · Saída: `object:Version`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-7** · `m08.system-resources.kernel-version.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `[Environment]::OSVersion.Version`
  - Operandos fixos: `(none)`
  - Dependências: `dotnet` · `tool`
  - Entrada: `local-system` · Saída: `object:Version`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.system-info` · `lookup-only`

### Consultar arquitetura (m08.system-resources.architecture)

Consulte a arquitetura informada pelo ambiente selecionado; arquitetura de máquina, SO e processo podem divergir sob emulação ou camadas de compatibilidade.

Detalhes: O valor de ambiente PROCESSOR_ARCHITECTURE no Windows é metadado do ambiente do processo, não prova independente da arquitetura nativa do host. Consulte M04 para o oráculo nativo supervisionado separado.

Fixture: Informação local somente leitura; consulte volume do workspace descartável, oculte detalhes reais.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.system-resources.architecture.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `uname -m`
  - Operandos fixos: `-m`
  - Dependências: `uname` · `tool`
  - Entrada: `local-system` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.system-info` · `lookup-only`
- **macos-bash** · `m08.system-resources.architecture.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `uname -m`
  - Operandos fixos: `-m`
  - Dependências: `uname` · `tool`
  - Entrada: `local-system` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.system-info` · `lookup-only`
- **macos-zsh** · `m08.system-resources.architecture.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `uname -m`
  - Operandos fixos: `-m`
  - Dependências: `uname` · `tool`
  - Entrada: `local-system` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.system-info` · `lookup-only`
- **windows-cmd** · `m08.system-resources.architecture.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `echo %PROCESSOR_ARCHITECTURE%`
  - Operandos fixos: `%PROCESSOR_ARCHITECTURE%`
  - Dependências: `builtin` · `shell`
  - Entrada: `local-system` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-5.1** · `m08.system-resources.architecture.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `$env:PROCESSOR_ARCHITECTURE`
  - Operandos fixos: `(none)`
  - Dependências: `builtin` · `shell`
  - Entrada: `local-system` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-7** · `m08.system-resources.architecture.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `$env:PROCESSOR_ARCHITECTURE`
  - Operandos fixos: `(none)`
  - Dependências: `builtin` · `shell`
  - Entrada: `local-system` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.system-info` · `lookup-only`

### Consultar nome do host (m08.system-resources.hostname)

Leia nome local do host sem enviar pedido de rede; trate identificadores reais como privados.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Informação local somente leitura; consulte volume do workspace descartável, oculte detalhes reais.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.system-resources.hostname.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `hostname`
  - Operandos fixos: `(none)`
  - Dependências: `hostname` · `tool`
  - Entrada: `local-system` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.system-info` · `lookup-only`
- **macos-bash** · `m08.system-resources.hostname.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `hostname`
  - Operandos fixos: `(none)`
  - Dependências: `hostname` · `tool`
  - Entrada: `local-system` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.system-info` · `lookup-only`
- **macos-zsh** · `m08.system-resources.hostname.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `hostname`
  - Operandos fixos: `(none)`
  - Dependências: `hostname` · `tool`
  - Entrada: `local-system` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.system-info` · `lookup-only`
- **windows-cmd** · `m08.system-resources.hostname.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `hostname`
  - Operandos fixos: `(none)`
  - Dependências: `hostname.exe` · `tool`
  - Entrada: `local-system` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-5.1** · `m08.system-resources.hostname.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `[Environment]::MachineName`
  - Operandos fixos: `(none)`
  - Dependências: `dotnet` · `tool`
  - Entrada: `local-system` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-7** · `m08.system-resources.hostname.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `[Environment]::MachineName`
  - Operandos fixos: `(none)`
  - Dependências: `dotnet` · `tool`
  - Entrada: `local-system` · Saída: `object:String`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.system-info` · `lookup-only`

### Consultar CPU (m08.system-resources.cpu-info)

Consulte CPU local; quantidade de processadores lógicos não é necessariamente núcleos físicos.

Detalhes: A contagem é de processadores lógicos visíveis a este processo; pode variar com versão do SO, grupos de processadores, afinidade e valores herdados do ambiente como NUMBER_OF_PROCESSORS.

Fixture: Informação local somente leitura; consulte volume do workspace descartável, oculte detalhes reais.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.system-resources.cpu-info.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `getconf _NPROCESSORS_ONLN`
  - Operandos fixos: `_NPROCESSORS_ONLN`
  - Dependências: `getconf` · `tool`
  - Entrada: `local-system` · Saída: `text:number`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.system-info` · `lookup-only`
- **macos-bash** · `m08.system-resources.cpu-info.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `sysctl -n hw.logicalcpu`
  - Operandos fixos: `-n hw.logicalcpu`
  - Dependências: `sysctl` · `tool`
  - Entrada: `local-system` · Saída: `text:number`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.system-info` · `lookup-only`
- **macos-zsh** · `m08.system-resources.cpu-info.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `sysctl -n hw.logicalcpu`
  - Operandos fixos: `-n hw.logicalcpu`
  - Dependências: `sysctl` · `tool`
  - Entrada: `local-system` · Saída: `text:number`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.system-info` · `lookup-only`
- **windows-cmd** · `m08.system-resources.cpu-info.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `echo %NUMBER_OF_PROCESSORS%`
  - Operandos fixos: `%NUMBER_OF_PROCESSORS%`
  - Dependências: `builtin` · `shell`
  - Entrada: `local-system` · Saída: `text:number`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-5.1** · `m08.system-resources.cpu-info.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `[Environment]::ProcessorCount`
  - Operandos fixos: `(none)`
  - Dependências: `dotnet` · `tool`
  - Entrada: `local-system` · Saída: `object:Int32`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-7** · `m08.system-resources.cpu-info.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `[Environment]::ProcessorCount`
  - Operandos fixos: `(none)`
  - Dependências: `dotnet` · `tool`
  - Entrada: `local-system` · Saída: `object:Int32`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.system-info` · `lookup-only`

### Consultar memória (m08.system-resources.memory-info)

Consulte informação local de memória; livre, disponível e total não são intercambiáveis.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Informação local somente leitura; consulte volume do workspace descartável, oculte detalhes reais.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.system-resources.memory-info.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `free -b`
  - Operandos fixos: `-b`
  - Dependências: `free` · `tool`
  - Entrada: `local-system` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.system-info` · `lookup-only`
- **macos-bash** · `m08.system-resources.memory-info.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `sysctl -n hw.memsize`
  - Operandos fixos: `-n hw.memsize`
  - Dependências: `sysctl` · `tool`
  - Entrada: `local-system` · Saída: `text:number`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.system-info` · `lookup-only`
- **macos-zsh** · `m08.system-resources.memory-info.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `sysctl -n hw.memsize`
  - Operandos fixos: `-n hw.memsize`
  - Dependências: `sysctl` · `tool`
  - Entrada: `local-system` · Saída: `text:number`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.system-info` · `lookup-only`
- **windows-cmd** · `m08.system-resources.memory-info.windows-cmd` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-5.1** · `m08.system-resources.memory-info.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-CimInstance Win32_OperatingSystem | Select-Object TotalVisibleMemorySize,FreePhysicalMemory`
  - Operandos fixos: `Win32_OperatingSystem | Select-Object TotalVisibleMemorySize,FreePhysicalMemory`
  - Dependências: `Get-CimInstance`, `Select-Object` · `tool`
  - Entrada: `local-system` · Saída: `object`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-7** · `m08.system-resources.memory-info.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-CimInstance Win32_OperatingSystem | Select-Object TotalVisibleMemorySize,FreePhysicalMemory`
  - Operandos fixos: `Win32_OperatingSystem | Select-Object TotalVisibleMemorySize,FreePhysicalMemory`
  - Dependências: `Get-CimInstance`, `Select-Object` · `tool`
  - Entrada: `local-system` · Saída: `object`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.system-info` · `lookup-only`

### Consultar espaço em disco (m08.system-resources.disk-space)

Consulte espaço livre do volume do workspace descartável atual; unidades e propriedades de provedor diferem.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Informação local somente leitura; consulte volume do workspace descartável, oculte detalhes reais.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.system-resources.disk-space.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `df -k .`
  - Operandos fixos: `-k .`
  - Dependências: `df` · `tool`
  - Entrada: `local-system` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.system-info` · `lookup-only`
- **macos-bash** · `m08.system-resources.disk-space.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `df -k .`
  - Operandos fixos: `-k .`
  - Dependências: `df` · `tool`
  - Entrada: `local-system` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.system-info` · `lookup-only`
- **macos-zsh** · `m08.system-resources.disk-space.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `df -k .`
  - Operandos fixos: `-k .`
  - Dependências: `df` · `tool`
  - Entrada: `local-system` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.system-info` · `lookup-only`
- **windows-cmd** · `m08.system-resources.disk-space.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `dir .`
  - Operandos fixos: `.`
  - Dependências: `builtin` · `shell`
  - Entrada: `local-system` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-5.1** · `m08.system-resources.disk-space.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-PSDrive -Name $PWD.Drive.Name`
  - Operandos fixos: `-Name $PWD.Drive.Name`
  - Dependências: `Get-PSDrive` · `tool`
  - Entrada: `local-system` · Saída: `object:PSDriveInfo`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-7** · `m08.system-resources.disk-space.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-PSDrive -Name $PWD.Drive.Name`
  - Operandos fixos: `-Name $PWD.Drive.Name`
  - Dependências: `Get-PSDrive` · `tool`
  - Entrada: `local-system` · Saída: `object:PSDriveInfo`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.system-info` · `lookup-only`

### Consultar tempo de atividade (m08.system-resources.uptime)

Consulte tempo de atividade ou horário de boot local; são medidas relacionadas, não campos idênticos.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Informação local somente leitura; consulte volume do workspace descartável, oculte detalhes reais.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.system-resources.uptime.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `uptime`
  - Operandos fixos: `(none)`
  - Dependências: `uptime` · `tool`
  - Entrada: `local-system` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.system-info` · `lookup-only`
- **macos-bash** · `m08.system-resources.uptime.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `uptime`
  - Operandos fixos: `(none)`
  - Dependências: `uptime` · `tool`
  - Entrada: `local-system` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.system-info` · `lookup-only`
- **macos-zsh** · `m08.system-resources.uptime.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `uptime`
  - Operandos fixos: `(none)`
  - Dependências: `uptime` · `tool`
  - Entrada: `local-system` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.system-info` · `lookup-only`
- **windows-cmd** · `m08.system-resources.uptime.windows-cmd` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-5.1** · `m08.system-resources.uptime.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `(Get-CimInstance Win32_OperatingSystem).LastBootUpTime`
  - Operandos fixos: `Win32_OperatingSystem).LastBootUpTime`
  - Dependências: `Get-CimInstance` · `tool`
  - Entrada: `local-system` · Saída: `object:DateTime`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-7** · `m08.system-resources.uptime.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `(Get-CimInstance Win32_OperatingSystem).LastBootUpTime`
  - Operandos fixos: `Win32_OperatingSystem).LastBootUpTime`
  - Dependências: `Get-CimInstance` · `tool`
  - Entrada: `local-system` · Saída: `object:DateTime`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.system-info` · `lookup-only`

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior](../permissions-identity/README.pt-BR.md) · [Próximo](../network/README.pt-BR.md)
