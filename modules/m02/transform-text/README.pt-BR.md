# Ordenação e transformação

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Ordenar, contar e transformar registros de exemplo

## Pré-requisitos

[Filtragem de texto](../filter-text/README.pt-BR.md)

## Conceitos

Ordenar muda ordem, não pertencimento. Contar e deduplicar são distintos; uniq colapsa duplicatas adjacentes. Locale afeta ordenação; campos de texto diferem de propriedades.

## Exemplos

Use laboratório M00 novo, conferido e descartável, sem links/junções ou saídas existentes. Crie records.txt com beta, alpha, beta, gamma, uma palavra por linha, quebra final, UTF-8 sem BOM e finais de linha nativos. Exemplos didáticos; apenas casos fixos no [escopo de evidências M02](../../../docs/specs/pipelines-redirection-text/README.pt-BR.md) são testados pelo CI. Sem certificação de Git Bash, WSL ou emuladores.

POSIX: `LC_ALL=C sort records.txt`, `grep -c -Fx beta records.txt`, `LC_ALL=C sort records.txt | uniq`. CMD: `sort records.txt`, `find /c "beta" < records.txt` (contagem de substring nesta fixture). PowerShell: `Get-Content -LiteralPath records.txt | Sort-Object`; `(Get-Content -LiteralPath records.txt | Where-Object { $_ -ceq 'beta' } | Measure-Object).Count`. Opcional fields.txt com a,1 e b,2 em linhas separadas: `cut -d, -f1 fields.txt` em POSIX; `Get-ChildItem -LiteralPath . -File | Select-Object Name` projeta propriedades em PowerShell.

## Resultados esperados

Ordenado: alpha, beta, beta, gamma; contagem beta 2; únicos após ordenar: alpha, beta, gamma. Campos retornam a e b.

## Erros comuns

Não confunda ordenação e deduplicação nem exemplo delimitado com parser CSV. Contagem CMD por substring não equivale a linha inteira.

## Segurança

Confira localização absoluta, arquivos regulares e destinos ausentes antes de criar. Nunca redirecione para entrada, sistema ou arquivos pessoais; sem elevação. Preserve origem e sentinela separada.

## Atividade guiada

Preveja registros ordenados, contagem e únicos; confira bytes originais.

## Resumo

Valide ordem, multiplicidade, contagem e campos separadamente.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Filtragem de texto](../filter-text/README.pt-BR.md) · [Próxima: Codificação e finais de linha](../encoding/README.pt-BR.md)
