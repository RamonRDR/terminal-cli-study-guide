# Diagnóstico de rede

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar diagnóstico básico de rede local somente leitura

## Escopo

Uma entrada por intenção lógica. Só operandos fictícios fixos. Tipos de saída descrevem forma pretendida, não resultados capturados. Encoding, locale, erros e objetos diferem. Nenhuma compatibilidade nativa inferida pelo nome.

Aulas e projetos relacionados (apenas consulta): [Diagnóstico básico de rede](../../modules/m04/network-diagnostics/README.pt-BR.md)

[Catálogo canônico](../../curriculum/command-catalog.json) · [Especificação técnica](../../docs/specs/command-reference/README.pt-BR.md)

## Operações

### Consultar endereços locais (m08.network.local-addresses)

Consulte endereços de interfaces locais sem consultas externas; não publique IPs reais.

Detalhes: Inventários locais gerais são apenas referência no M08; diagnóstico real segue a atividade restrita do M04 com registros fictícios. Sem contato externo, sem publicar inventários reais, sem crédito nativo.

Fixture: Diagnóstico local somente leitura; loopback numérico só para sonda ativa, timeout externo; sem DNS externo, varredura ou configuração.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.network.local-addresses.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `ip address show`
  - Operandos fixos: `address show`
  - Dependências: `ip` · `tool`
  - Entrada: `local-network` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-bash** · `m08.network.local-addresses.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `ifconfig`
  - Operandos fixos: `(none)`
  - Dependências: `ifconfig` · `tool`
  - Entrada: `local-network` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-zsh** · `m08.network.local-addresses.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `ifconfig`
  - Operandos fixos: `(none)`
  - Dependências: `ifconfig` · `tool`
  - Entrada: `local-network` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-cmd** · `m08.network.local-addresses.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `ipconfig`
  - Operandos fixos: `(none)`
  - Dependências: `ipconfig.exe` · `tool`
  - Entrada: `local-network` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-5.1** · `m08.network.local-addresses.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-NetIPAddress`
  - Operandos fixos: `(none)`
  - Dependências: `Get-NetIPAddress` · `tool`
  - Entrada: `local-network` · Saída: `object`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-7** · `m08.network.local-addresses.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-NetIPAddress`
  - Operandos fixos: `(none)`
  - Dependências: `Get-NetIPAddress` · `tool`
  - Entrada: `local-network` · Saída: `object`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`

### Consultar estado de interfaces (m08.network.interface-state)

Consulte estado de interfaces localmente; sem habilitar, desabilitar ou configurar.

Detalhes: Inventários locais gerais são apenas referência no M08; diagnóstico real segue a atividade restrita do M04 com registros fictícios. Sem contato externo, sem publicar inventários reais, sem crédito nativo.

Fixture: Diagnóstico local somente leitura; loopback numérico só para sonda ativa, timeout externo; sem DNS externo, varredura ou configuração.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.network.interface-state.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `ip link show`
  - Operandos fixos: `link show`
  - Dependências: `ip` · `tool`
  - Entrada: `local-network` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-bash** · `m08.network.interface-state.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `ifconfig`
  - Operandos fixos: `(none)`
  - Dependências: `ifconfig` · `tool`
  - Entrada: `local-network` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-zsh** · `m08.network.interface-state.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `ifconfig`
  - Operandos fixos: `(none)`
  - Dependências: `ifconfig` · `tool`
  - Entrada: `local-network` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-cmd** · `m08.network.interface-state.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `netsh interface show interface`
  - Operandos fixos: `interface show interface`
  - Dependências: `netsh.exe` · `tool`
  - Entrada: `local-network` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-5.1** · `m08.network.interface-state.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-NetAdapter`
  - Operandos fixos: `(none)`
  - Dependências: `Get-NetAdapter` · `tool`
  - Entrada: `local-network` · Saída: `object`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-7** · `m08.network.interface-state.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-NetAdapter`
  - Operandos fixos: `(none)`
  - Dependências: `Get-NetAdapter` · `tool`
  - Entrada: `local-network` · Saída: `object`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`

### Consultar rotas locais (m08.network.local-routes)

Leia rotas locais sem adicionar ou remover rotas; oculte topologia real.

Detalhes: Inventários locais gerais são apenas referência no M08; diagnóstico real segue a atividade restrita do M04 com registros fictícios. Sem contato externo, sem publicar inventários reais, sem crédito nativo.

Fixture: Diagnóstico local somente leitura; loopback numérico só para sonda ativa, timeout externo; sem DNS externo, varredura ou configuração.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.network.local-routes.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `ip route show`
  - Operandos fixos: `route show`
  - Dependências: `ip` · `tool`
  - Entrada: `local-network` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-bash** · `m08.network.local-routes.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `netstat -rn`
  - Operandos fixos: `-rn`
  - Dependências: `netstat` · `tool`
  - Entrada: `local-network` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-zsh** · `m08.network.local-routes.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `netstat -rn`
  - Operandos fixos: `-rn`
  - Dependências: `netstat` · `tool`
  - Entrada: `local-network` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-cmd** · `m08.network.local-routes.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `route print`
  - Operandos fixos: `print`
  - Dependências: `route.exe` · `tool`
  - Entrada: `local-network` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-5.1** · `m08.network.local-routes.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-NetRoute`
  - Operandos fixos: `(none)`
  - Dependências: `Get-NetRoute` · `tool`
  - Entrada: `local-network` · Saída: `object`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-7** · `m08.network.local-routes.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-NetRoute`
  - Operandos fixos: `(none)`
  - Dependências: `Get-NetRoute` · `tool`
  - Entrada: `local-network` · Saída: `object`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`

### Consultar configuração DNS (m08.network.dns-config)

Consulte configuração local do resolvedor, sem consultar DNS externo; configuração real pode ser sensível.

Detalhes: Inventários locais gerais são apenas referência no M08; diagnóstico real segue a atividade restrita do M04 com registros fictícios. Sem contato externo, sem publicar inventários reais, sem crédito nativo.

Fixture: Diagnóstico local somente leitura; loopback numérico só para sonda ativa, timeout externo; sem DNS externo, varredura ou configuração.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.network.dns-config.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `cat /etc/resolv.conf`
  - Operandos fixos: `/etc/resolv.conf`
  - Dependências: `cat` · `tool`
  - Entrada: `local-network` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-bash** · `m08.network.dns-config.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `scutil --dns`
  - Operandos fixos: `--dns`
  - Dependências: `scutil` · `tool`
  - Entrada: `local-network` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-zsh** · `m08.network.dns-config.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `scutil --dns`
  - Operandos fixos: `--dns`
  - Dependências: `scutil` · `tool`
  - Entrada: `local-network` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-cmd** · `m08.network.dns-config.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `ipconfig /all`
  - Operandos fixos: `/all`
  - Dependências: `ipconfig.exe` · `tool`
  - Entrada: `local-network` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-5.1** · `m08.network.dns-config.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-DnsClientServerAddress`
  - Operandos fixos: `(none)`
  - Dependências: `Get-DnsClientServerAddress` · `tool`
  - Entrada: `local-network` · Saída: `object`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-7** · `m08.network.dns-config.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-DnsClientServerAddress`
  - Operandos fixos: `(none)`
  - Dependências: `Get-DnsClientServerAddress` · `tool`
  - Entrada: `local-network` · Saída: `object`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`

### Resolver nome local (m08.network.resolve-local-name)

Resolva apenas localhost da fixture se preflight garantir resolução local; não consulte domínios arbitrários.

Detalhes: Confira resolução local de localhost antes; senão mantenha documental.

Fixture: Diagnóstico local somente leitura; loopback numérico só para sonda ativa, timeout externo; sem DNS externo, varredura ou configuração.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.network.resolve-local-name.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `getent hosts localhost`
  - Operandos fixos: `hosts localhost`
  - Dependências: `getent` · `tool`
  - Entrada: `local-network` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-bash** · `m08.network.resolve-local-name.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `dscacheutil -q host -a name localhost`
  - Operandos fixos: `-q host -a name localhost`
  - Dependências: `dscacheutil` · `tool`
  - Entrada: `local-network` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-zsh** · `m08.network.resolve-local-name.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `dscacheutil -q host -a name localhost`
  - Operandos fixos: `-q host -a name localhost`
  - Dependências: `dscacheutil` · `tool`
  - Entrada: `local-network` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-cmd** · `m08.network.resolve-local-name.windows-cmd` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-5.1** · `m08.network.resolve-local-name.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `[Net.Dns]::GetHostAddresses('localhost')`
  - Operandos fixos: `(none)`
  - Dependências: `dotnet` · `tool`
  - Entrada: `local-network` · Saída: `object:IPAddress`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-7** · `m08.network.resolve-local-name.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `[Net.Dns]::GetHostAddresses('localhost')`
  - Operandos fixos: `(none)`
  - Dependências: `dotnet` · `tool`
  - Entrada: `local-network` · Saída: `object:IPAddress`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`

### Verificar alcance de loopback (m08.network.loopback-reachability)

Envie uma única sonda limitada ao loopback IPv4 numérico; política ICMP pode impedir resposta.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Diagnóstico local somente leitura; loopback numérico só para sonda ativa, timeout externo; sem DNS externo, varredura ou configuração.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.network.loopback-reachability.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `ping -c 1 -W 1 127.0.0.1`
  - Operandos fixos: `-c 1 -W 1 127.0.0.1`
  - Dependências: `ping` · `tool`
  - Entrada: `local-network` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-bash** · `m08.network.loopback-reachability.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `ping -c 1 -W 1000 127.0.0.1`
  - Operandos fixos: `-c 1 -W 1000 127.0.0.1`
  - Dependências: `ping` · `tool`
  - Entrada: `local-network` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-zsh** · `m08.network.loopback-reachability.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `ping -c 1 -W 1000 127.0.0.1`
  - Operandos fixos: `-c 1 -W 1000 127.0.0.1`
  - Dependências: `ping` · `tool`
  - Entrada: `local-network` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-cmd** · `m08.network.loopback-reachability.windows-cmd` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `ping -n 1 -w 1000 127.0.0.1`
  - Operandos fixos: `-n 1 -w 1000 127.0.0.1`
  - Dependências: `ping.exe` · `tool`
  - Entrada: `local-network` · Saída: `text`
  - Resultado / erro: Confira ERRORLEVEL imediato quando documentado e saída/estado real; sem contrato universal para builtins CMD. %ERRORLEVEL% exige command extensions e nenhuma variável chamada ERRORLEVEL (limpe com set "ERRORLEVEL=" antes).
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-5.1** · `m08.network.loopback-reachability.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Test-Connection -ComputerName 127.0.0.1 -Count 1`
  - Operandos fixos: `-ComputerName 127.0.0.1 -Count 1`
  - Dependências: `Test-Connection` · `tool`
  - Entrada: `local-network` · Saída: `object`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-7** · `m08.network.loopback-reachability.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Test-Connection -TargetName 127.0.0.1 -Count 1`
  - Operandos fixos: `-TargetName 127.0.0.1 -Count 1`
  - Dependências: `Test-Connection` · `tool`
  - Entrada: `local-network` · Saída: `object`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`

### Listar serviços locais em escuta (m08.network.list-listeners)

Consulte apenas endpoints locais em escuta; sem varrer outras máquinas e oculte endereços e processos reais.

Detalhes: Filtro textual macOS não é inventário estruturado exaustivo de listeners.

Fixture: Diagnóstico local somente leitura; loopback numérico só para sonda ativa, timeout externo; sem DNS externo, varredura ou configuração.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Inventários locais gerais são apenas referência no M08; diagnóstico real segue a atividade restrita do M04 com registros fictícios. Sem contato externo, sem publicar inventários reais, sem crédito nativo.

- **ubuntu-bash** · `m08.network.list-listeners.ubuntu-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `ss -ltn`
  - Operandos fixos: `-ltn`
  - Dependências: `ss` · `tool`
  - Entrada: `local-network` · Saída: `text`
  - Resultado / erro: Confira exit status imediato; consulte resultados não zero específicos.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-bash** · `m08.network.list-listeners.macos-bash` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `netstat -an -p tcp | grep LISTEN`
  - Operandos fixos: `-an -p tcp | grep LISTEN`
  - Dependências: `netstat`, `grep` · `tool`
  - Entrada: `local-network` · Saída: `text`
  - Resultado / erro: Diferencie match, ausência e falha de leitura/sintaxe; confira status específicos e registros.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-zsh** · `m08.network.list-listeners.macos-zsh` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `netstat -an -p tcp | grep LISTEN`
  - Operandos fixos: `-an -p tcp | grep LISTEN`
  - Dependências: `netstat`, `grep` · `tool`
  - Entrada: `local-network` · Saída: `text`
  - Resultado / erro: Diferencie match, ausência e falha de leitura/sintaxe; confira status específicos e registros.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-cmd** · `m08.network.list-listeners.windows-cmd` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-5.1** · `m08.network.list-listeners.windows-powershell-5.1` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-NetTCPConnection -State Listen`
  - Operandos fixos: `-State Listen`
  - Dependências: `Get-NetTCPConnection` · `tool`
  - Entrada: `local-network` · Saída: `object`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-7** · `m08.network.list-listeners.windows-powershell-7` · `documentary`. Sintaxe ilustrativa; sem crédito nativo.
  - Invocação fixa: `Get-NetTCPConnection -State Listen`
  - Operandos fixos: `-State Listen`
  - Dependências: `Get-NetTCPConnection` · `tool`
  - Entrada: `local-network` · Saída: `object`
  - Resultado / erro: Confira sucesso e registros de erro; ErrorAction Stop quando aplicável. Booleano falso pode ser válido, não exit code.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`

### Verificar porta loopback própria (m08.network.check-owned-port)

Observe listener loopback conhecido próprio do harness descartável; porta fixa da fixture isolada, não alvo de varredura.

Detalhes: Só operandos fixos exibidos no escopo; consulte ajuda para outras opções.

Fixture: Diagnóstico local somente leitura; loopback numérico só para sonda ativa, timeout externo; sem DNS externo, varredura ou configuração.

Efeito: Ler ou observar apenas; saída local pode ser sensível.

Segurança: Use fixture descartável ou inspeção local somente leitura; oculte dados do host. Confira ferramenta, versão e saída.

- **ubuntu-bash** · `m08.network.check-owned-port.ubuntu-bash` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-bash** · `m08.network.check-owned-port.macos-bash` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-zsh** · `m08.network.check-owned-port.macos-zsh` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-cmd** · `m08.network.check-owned-port.windows-cmd` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-5.1** · `m08.network.check-owned-port.windows-powershell-5.1` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-7** · `m08.network.check-owned-port.windows-powershell-7` · `unverified`. Sem variante exata segura especificada; não inferir suporte nem impossibilidade.
  - Invocação fixa: Não especificada; não execute.
  - Evidência: `none` · `m04.network-diagnostics` · `lookup-only`

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior](../system-resources/README.pt-BR.md) · [Próximo](../archive-integrity/README.pt-BR.md)
