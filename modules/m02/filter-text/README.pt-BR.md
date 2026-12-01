# Filtragem de texto

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Selecionar linhas ou objetos usando padrões adequados

## Pré-requisitos

[Leitura de texto](../read-text/README.pt-BR.md)

## Conceitos

Correspondência literal e regex diferem; linha inteira exclui registros maiores. Caixa e dialetos variam. Select-String emite MatchInfo; Where-Object filtra por predicado.

## Exemplos

Use laboratório M00 novo, conferido e descartável, sem links/junções ou saídas existentes. Crie records.txt com beta, alpha, beta, gamma, uma palavra por linha, quebra final, UTF-8 sem BOM e finais de linha nativos. Exemplos didáticos; apenas casos fixos no [escopo de evidências M02](../../../docs/specs/pipelines-redirection-text/README.pt-BR.md) são testados pelo CI. Sem certificação de Git Bash, WSL ou emuladores.

POSIX: `grep -Fx beta records.txt`; `grep -Fx absent records.txt`. CMD: `findstr /x /l /c:"beta" records.txt`; repita com absent. PowerShell: `Get-Content -LiteralPath records.txt | Where-Object { $_ -ceq 'beta' }`; repita com absent. Opcional `Select-String -LiteralPath records.txt -SimpleMatch -Pattern 'beta' | ForEach-Object { $_.Line }`.

## Resultados esperados

Duas linhas beta; absent não emite nada. grep/findstr retornam 1 nesses casos sem correspondência; predicado PowerShell tem sucesso sem objetos.

## Erros comuns

Substring não é linha inteira; Select-String ignora caixa por padrão.

## Segurança

Confira localização absoluta, arquivos regulares e destinos ausentes antes de criar. Nunca redirecione para entrada, sistema ou arquivos pessoais; sem elevação. Preserve origem e sentinela separada.

## Atividade guiada

Preveja a quantidade de correspondências e explique status sem correspondência.

## Resumo

Escolha semântica intencionalmente; preserve duplicatas.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Leitura de texto](../read-text/README.pt-BR.md) · [Próxima: Ordenação e transformação](../transform-text/README.pt-BR.md)
