# Leitura de texto

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Inspecionar arquivos de texto e trechos com segurança

## Pré-requisitos

[Pipelines e objetos](../pipelines/README.pt-BR.md)

## Conceitos

Leitores exibem todos os registros ou parte; paginadores são interativos. Decodificação e tokenização podem mudar apresentação sem alterar a origem.

## Exemplos

Use laboratório M00 novo, conferido e descartável, sem links/junções ou saídas existentes. Crie records.txt com beta, alpha, beta, gamma, uma palavra por linha, quebra final, UTF-8 sem BOM e finais de linha nativos. Exemplos didáticos; apenas casos fixos no [escopo de evidências M02](../../../docs/specs/pipelines-redirection-text/README.pt-BR.md) são testados pelo CI. Sem certificação de Git Bash, WSL ou emuladores.

POSIX: `cat records.txt`, `head -n 2 records.txt`, `tail -n 2 records.txt`. CMD: `type records.txt`; `for /f "usebackq skip=1 tokens=*" %I in ("records.txt") do @echo %I` (CMD interativo; batch usa porcentagem dupla). PowerShell: `Get-Content -LiteralPath records.txt`, `Get-Content -LiteralPath records.txt -TotalCount 2`, `Get-Content -LiteralPath records.txt -Tail 2`. less/more opcionais exigem saída manual.

## Resultados esperados

Leitura completa: quatro linhas; primeiras duas beta e alpha; últimas beta e gamma. CMD pula primeira e retorna alpha, beta, gamma.

## Erros comuns

FOR /F pula linhas vazias e tokeniza; Get-Content retorna linhas por padrão. Não exiba binários como texto.

## Segurança

Confira localização absoluta, arquivos regulares e destinos ausentes antes de criar. Nunca redirecione para entrada, sistema ou arquivos pessoais; sem elevação. Preserve origem e sentinela separada.

## Atividade guiada

Compare saída integral e parcial, depois confira a origem intacta.

## Resumo

Leia apenas o necessário; diferencie texto de bytes.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Pipelines e objetos](../pipelines/README.pt-BR.md) · [Próxima: Filtragem de texto](../filter-text/README.pt-BR.md)
