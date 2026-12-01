# Pipelines e objetos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar pipelines de texto e objetos do PowerShell

## Pré-requisitos

[Redirecionamento](../redirection/README.pt-BR.md)

## Conceitos

Pipe nativo liga stdout a stdin. Cmdlets PowerShell passam objetos com propriedades; formatação exibida não é o objeto. Programas nativos ainda podem trocar texto/bytes. Status do último estágio não prova sucesso dos anteriores.

## Exemplos

Use laboratório M00 novo, conferido e descartável, sem links/junções ou saídas existentes. Crie records.txt com beta, alpha, beta, gamma, uma palavra por linha, quebra final, UTF-8 sem BOM e finais de linha nativos. Exemplos didáticos; apenas casos fixos no [escopo de evidências M02](../../../docs/specs/pipelines-redirection-text/README.pt-BR.md) são testados pelo CI. Sem certificação de Git Bash, WSL ou emuladores.

POSIX: `cat records.txt | grep -Fx beta`. CMD: `type records.txt | findstr /x /c:"beta"`. PowerShell: `Get-ChildItem -LiteralPath . -File | Where-Object { $_.Name -eq 'records.txt' } | ForEach-Object { $_.Name }`. Substitua beta ou records.txt por absent no filtro em segundo teste.

## Resultados esperados

Texto retorna beta duas vezes; objetos retornam records.txt uma vez. Status nativo sem correspondência é 1; resultado de objetos vazio pode ser sucesso.

## Erros comuns

Não insira Format-Table antes do filtro nem deduza sucesso de todos os estágios pelo último status.

## Segurança

Confira localização absoluta, arquivos regulares e destinos ausentes antes de criar. Nunca redirecione para entrada, sistema ou arquivos pessoais; sem elevação. Preserve origem e sentinela separada.

## Atividade guiada

Identifique produtor, consumidor, tipo de entrada e saída; interprete resultado vazio.

## Resumo

Pipelines conectam estágios; escolha operações pelo tipo de dados.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Redirecionamento](../redirection/README.pt-BR.md) · [Próxima: Leitura de texto](../read-text/README.pt-BR.md)
