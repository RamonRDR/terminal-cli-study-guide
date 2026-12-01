# Redirecionamento

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Redirecionar saída e distinguir anexar de sobrescrever

## Pré-requisitos

[Fluxos de entrada e saída](../streams/README.pt-BR.md)

## Conceitos

Redirecionamento cria destino ou conecta fluxos. `>` trunca; `>>` anexa. Em CMD e POSIX, `2>` redireciona stderr e `2>&1` o une ao destino atual de stdout; ordem importa. PowerShell redireciona seus próprios fluxos e codifica arquivos conforme a versão; não aceita redirecionamento de stdin no estilo POSIX.

## Exemplos

Use laboratório M00 novo, conferido e descartável, sem links/junções ou saídas existentes. Crie records.txt com beta, alpha, beta, gamma, uma palavra por linha, quebra final, UTF-8 sem BOM e finais de linha nativos. Exemplos didáticos; apenas casos fixos no [escopo de evidências M02](../../../docs/specs/pipelines-redirection-text/README.pt-BR.md) são testados pelo CI. Sem certificação de Git Bash, WSL ou emuladores.

Confira out.txt ausente. POSIX: `printf 'alpha\n' > out.txt`, depois `printf 'beta\n' >> out.txt`. CMD: `echo alpha>out.txt`, depois `echo beta>>out.txt`. PowerShell: `Write-Output 'alpha' > out.txt`, depois `Write-Output 'beta' >> out.txt`. Repita o primeiro somente na saída descartável. Diagnóstico POSIX: `{ printf 'err\n' >&2; } 2> err.txt`; CMD `echo err>&2` demonstra stderr; PowerShell `Write-Error 'example' 2> err.txt` redireciona seu fluxo de erro (didático).

## Resultados esperados

Após anexar, alpha e beta; após sobrescrever, apenas alpha. POSIX LF, CMD CRLF; PowerShell 5.1 normalmente escreve UTF-16LE BOM e 7 UTF-8 sem BOM.

## Erros comuns

Não redirecione para entrada. Espaços antes do operador CMD podem virar saída; anexar em arquivo alheio pode misturar codificações.

## Segurança

Confira localização absoluta, arquivos regulares e destinos ausentes antes de criar. Nunca redirecione para entrada, sistema ou arquivos pessoais; sem elevação. Preserve origem e sentinela separada.

## Atividade guiada

Preveja e inspecione os três estados de out.txt; confira bytes da origem intactos.

## Resumo

Anexar e sobrescrever diferem; confira destino e codificação.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Fluxos de entrada e saída](../streams/README.pt-BR.md) · [Próxima: Pipelines e objetos](../pipelines/README.pt-BR.md)
