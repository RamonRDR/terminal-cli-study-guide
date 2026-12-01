# Fluxos de entrada e saída

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Distinguir entrada, saída e erro padrão

## Pré-requisitos

[Metadados e links](../../m01/metadata-links/README.pt-BR.md)

## Conceitos

Programas nativos normalmente usam stdin, stdout e stderr; descritores POSIX 0, 1 e 2 os identificam. CMD redireciona fluxos nativos. PowerShell tem fluxo de objetos de sucesso e fluxos adicionais de erro, aviso, verbose, debug e informação; entrada de objetos não é stdin nativo. Código de saída é independente da saída.

## Exemplos

Use laboratório M00 novo, conferido e descartável, sem links/junções ou saídas existentes. Crie records.txt com beta, alpha, beta, gamma, uma palavra por linha, quebra final, UTF-8 sem BOM e finais de linha nativos. Exemplos didáticos; apenas casos fixos no [escopo de evidências M02](../../../docs/specs/pipelines-redirection-text/README.pt-BR.md) são testados pelo CI. Sem certificação de Git Bash, WSL ou emuladores.

POSIX: `cat < records.txt`; `printf 'out\n'; printf 'err\n' >&2`. CMD: `findstr /x /c:"alpha" < records.txt`; `echo out&echo err>&2`. PowerShell: `Get-Content -LiteralPath records.txt | Select-Object -First 1`; `Write-Output 'out'; [Console]::Error.WriteLine('err')`. Console.Error é stderr nativo, não registro de erro.

## Resultados esperados

Os exemplos de entrada retornam quatro registros, alpha e beta respectivamente. Os fluxos emitem out em stdout e err em stderr; ordem de exibição não garantida.

## Erros comuns

Diagnóstico não equivale a status diferente de zero. Entrada de objetos não é stdin.

## Segurança

Confira localização absoluta, arquivos regulares e destinos ausentes antes de criar. Nunca redirecione para entrada, sistema ou arquivos pessoais; sem elevação. Preserve origem e sentinela separada.

## Atividade guiada

Identifique entrada, saída e diagnóstico; explique como um comando bem-sucedido pode emitir stderr.

## Resumo

Fluxos carregam dados e diagnósticos separadamente; status informa sucesso ou falha.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Redirecionamento](../redirection/README.pt-BR.md)
