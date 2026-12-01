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

Antes da primeira escrita, confira caminho absoluto do laboratório e ausência de out.txt e err.txt (inclusive entradas ocultas e links pendentes). Antes de anexar ou repetir sobrescrita, inspecione novamente: o destino deve ser arquivo regular esperado dentro do laboratório, não symlink, junction ou hard link. Em GNU/Linux, confira a contagem de links com `stat -c %h -- out.txt`; no macOS use `stat -f %l out.txt`. Exija 1. No Windows inspecione atributos reparse/tipo de link (CMD `dir /a:l`, PowerShell `Get-Item -LiteralPath out.txt -Force`); só isso não exclui hard links. Onde suportado e permitido, `fsutil hardlink list out.txt` deve listar exatamente o nome pretendido no laboratório. Repita as verificações para err.txt se existir. Não eleve privilégios nem prossiga se identidade/tipo/contagem de links não puderem ser estabelecidos. Bytes iguais não provam identidade. Confira origem e sentinela separada após cada etapa. Verificação sequencial em laboratório descartável, sem garantia contra substituição concorrente.

## Atividade guiada

Preveja e inspecione os três estados de out.txt; confira bytes da origem intactos.

## Resumo

Anexar e sobrescrever diferem; confira destino e codificação.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Fluxos de entrada e saída](../streams/README.pt-BR.md) · [Próxima: Pipelines e objetos](../pipelines/README.pt-BR.md)
