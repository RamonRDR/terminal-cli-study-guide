# Diagnóstico básico de rede

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Interpretar indicadores locais de rede sem alterar configurações

## Pré-requisitos

[Informações de sistema e recursos](../system-info/README.pt-BR.md)

## Conceitos

Interface pode ter vários endereços. Loopback permanece no host local; socket escutando não prova serviço remoto funcionando. Porta é endpoint de transporte, não identidade aplicação. DNS resolve nomes; nenhuma resolução ou contato externo necessário nesta aula.

## Exemplos

Preparação de toda atividade real: siga as aulas de [workspace seguro](../../m00/safe-workspace/README.pt-BR.md) e [ambiente descartável](../../m03/environment/README.pt-BR.md) em diretório novo, vazio, regular e verificado e conta/sessão dedicada de treinamento sem elevação e sem segredos reais. Confira localização absoluta e cada componente do caminho, use somente executáveis confiáveis de sistema resolvidos a caminhos absolutos verificados e pare se um comando falhar inesperadamente. Não reutilize laboratório anterior nem carregue perfis pessoais. Sem essas condições, faça somente a atividade fictícia. São exemplos didáticos, não evidência M04 testada. Casos fixos representativos e separados em Linux Bash, macOS Bash/Zsh, Windows CMD e PowerShell 5.1/7 foram verificados no CI da Sprint 06 (106 de 108 slots nativos; os dois slots de job do PowerShell 5.1 permanecem somente ilustrativos), conforme registrado na [especificação M04](../../../docs/specs/processes-permissions/README.pt-BR.md); Git Bash, WSL, emuladores e job control interativo não estão certificados.

Use só registros fictícios, sem enumerar interfaces reais: interface lo, endereço 127.0.0.1, endpoint 127.0.0.1:49152, estado LISTEN; interface sample0, endereço 192.0.2.10, endpoint 192.0.2.10:49153, estado LISTEN. Último é endereço fictício de documentação, nunca alvo. Terceiro registro CLOSED não tem listener. Interprete cada em texto.

Ilustrações comandos somente leitura, não comandos a executar aqui: Linux `ip addr show dev lo` e `ss -ltn`; macOS `ifconfig lo0` e `netstat -an`; Windows CMD `ipconfig` e `netstat -an`; PowerShell 5.1/7 `Get-NetIPAddress` e `Get-NetTCPConnection` (disponibilidade varia SO/módulos). ip/ss Linux não são sintaxe macOS; flags/saída netstat Windows/BSD diferem. Comandos podem revelar interfaces e conexões reais. Não execute inventários sem filtro nesta atividade.

Para experimento local supervisionado futuro, especificação exige servidor próprio vinculado explicitamente a `127.0.0.1` ou `::1` numérico, porta efêmera do SO, conexão limitada com marcador fictício exato, confirmação endereços peer/bind e fechamento ambos sockets. Não use listener existente, adivinhe porta, vincule todas interfaces nem faça experimento real sem supervisor. Interpretação offline desta aula não é experimento socket testado.

## Resultados esperados

Primeiro registro fictício escuta loopback; segundo endereço fictício não loopback, não permissão de contato; terceiro sem listener. LISTEN sozinho não prova troca bem-sucedida. Payload local supervisionado coincidente provaria só aquela troca local, não DNS, Internet ou política firewall.

## Erros comuns

Não iguale IP a identidade, LISTEN a alcance remoto ou conexão local a saúde Internet. Não suponha colunas ou disponibilidade iguais Linux, macOS e Windows. Nunca trate endereços de documentação como alvos.

## Segurança

Sem ping hosts públicos, DNS, scans portas, conexão a processos alheios, mudanças adaptador/firewall ou bind wildcard. Sem IP bruto, inventário portas ou lista conexões em relatórios. Só dados fictícios, salvo supervisão loopback própria futura aprovada conforme especificação; sem elevação.

## Atividade guiada

Classifique três registros como loopback, não loopback ou sem listener. Explique o que troca local própria adicional demonstraria e o que não. Registre só classificações fictícias.

## Resumo

Interprete indicadores locais sem mudar configuração; evidência fictícia e observação loopback verificada são distintas.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Informações de sistema e recursos](../system-info/README.pt-BR.md) · [Próxima: Diagnóstico de erros](../error-diagnostics/README.pt-BR.md)
