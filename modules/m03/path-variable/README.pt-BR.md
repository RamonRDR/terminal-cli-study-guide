# PATH e resolução

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar descoberta de executáveis e precedência do PATH

## Pré-requisitos

[Variáveis de ambiente](../environment/README.pt-BR.md)

## Conceitos

PATH lista diretórios de busca, não identidades de executáveis. POSIX usa dois-pontos e Windows ponto e vírgula; internos, funções, aliases, diretório atual, extensões e caches podem afetar resolução. Caminho completo seleciona arquivo específico.

## Exemplos

Use dois diretórios descartáveis conferidos first e second com executável m03-probe no POSIX ou m03-probe.cmd no Windows, imprimindo first e second. Somente em shell filho, defina PATH com os dois diretórios absolutos nessa ordem; inverta em novo filho. Inspecione resolução antes de executar. where.exe é ferramenta do sistema; use caminho absoluto conferido se estiver fora do PATH restrito.

POSIX: `command -v m03-probe`; CMD: `where.exe m03-probe.cmd`; PowerShell: `Get-Command m03-probe.cmd -CommandType Application`.

POSIX: `m03-probe`; CMD: `m03-probe.cmd`; PowerShell: `& 'm03-probe.cmd'`.

[Escopo fixo de evidências](../../../docs/specs/environment-configuration/README.pt-BR.md).

## Resultados esperados

O executável fictício imprime first, depois second na ordem invertida. A busca depende do caminho do laboratório; CI testa execução efetiva, não apresentação absoluta específica.

## Erros comuns

Nunca adicione diretório não confiável ao PATH persistente nem suponha que busca bem-sucedida escolheu o executável pretendido.

## Segurança

Use somente ambiente filho descartável novo e conferido; nunca inspecione segredos reais, arquivos pessoais de perfil/histórico nem persista configurações. Feche o filho para descartar mudanças do processo. Sem elevação. Casos fixos de CI são separados dos exemplos didáticos; sem certificação Git Bash, WSL, emuladores ou histórico interativo.

## Atividade guiada

Preveja ambas as resoluções, inspecione caminho selecionado e compare execução por caminho completo e por nome.

## Resumo

Precedência importa; confira executável efetivamente selecionado.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Variáveis de ambiente](../environment/README.pt-BR.md) · [Variáveis e escopo](../variable-scope/README.pt-BR.md)
