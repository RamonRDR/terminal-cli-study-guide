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

POSIX: `LC_ALL=C sort records.txt`, `grep -c -Fx beta records.txt`, `LC_ALL=C sort records.txt | uniq`. CMD: `sort records.txt`, `find /c "beta" < records.txt` (contagem de linhas contendo a substring). PowerShell: `Get-Content -LiteralPath records.txt | Sort-Object`; `(Get-Content -LiteralPath records.txt | Where-Object { $_ -ceq 'beta' } | Measure-Object).Count`.

Crie fields.txt com estas três linhas (incluindo cabeçalho), UTF-8 sem BOM e finais de linha nativos:

```text
name,value
a,1
b,2
```

POSIX: `cut -d, -f1 fields.txt`. CMD: `for /f "tokens=1 delims=," %I in (fields.txt) do @echo %I`. PowerShell: `Import-Csv -LiteralPath fields.txt | ForEach-Object { $_.name }`.

Reutilize contrast.txt da aula Filtragem de texto. Compare contagens de linhas correspondentes:

POSIX: `grep -c -Fx beta contrast.txt`. CMD: `find /c "beta" < contrast.txt`. PowerShell: `(Get-Content -LiteralPath contrast.txt | Where-Object { $_ -ceq 'beta' } | Measure-Object).Count`.

## Resultados esperados

Ordenado: alpha, beta, beta, gamma; contagem beta 2; únicos após ordenar: alpha, beta, gamma. Projeção textual (cut e FOR /F) retorna name, a, b em ordem, incluindo cabeçalho; Import-Csv usa cabeçalho como nomes de propriedades e retorna a, b. Em contrast.txt as contagens de linha inteira são 2 em POSIX e PowerShell, enquanto FIND /C retorna 5 linhas contendo beta (betabeta conta como uma linha, não duas ocorrências).

## Erros comuns

Não confunda ordenação e deduplicação nem exemplo delimitado com parser CSV. Contagem CMD por substring não equivale a linha inteira.

## Segurança

Confira localização absoluta, arquivos regulares e destinos ausentes antes de criar. Nunca redirecione para entrada, sistema ou arquivos pessoais; sem elevação. Preserve origem e sentinela separada.

## Atividade guiada

Preveja registros ordenados, contagem e únicos; compare projeção textual com cabeçalho à projeção de propriedade CSV estruturada e explique as duas contagens de contrast. Confira bytes originais.

## Resumo

Valide ordem, multiplicidade, contagem e campos separadamente.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Filtragem de texto](../filter-text/README.pt-BR.md) · [Próxima: Codificação e finais de linha](../encoding/README.pt-BR.md)
