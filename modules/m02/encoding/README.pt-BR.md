# Codificação e finais de linha

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Reconhecer diferenças de codificação e finais de linha

## Pré-requisitos

[Ordenação e transformação](../transform-text/README.pt-BR.md)

## Conceitos

Codificação mapeia caracteres em bytes. ASCII é subconjunto de UTF-8; café tem caractere multibyte. BOM UTF-8 é EF BB BF, LF 0A, CRLF 0D 0A. Padrões de arquivo PowerShell 5.1 e 7 diferem; exibição não prova bytes.

## Exemplos

Use laboratório M00 novo, conferido e descartável, sem links/junções ou saídas existentes. Crie records.txt com beta, alpha, beta, gamma, uma palavra por linha, quebra final, UTF-8 sem BOM e finais de linha nativos. Exemplos didáticos; apenas casos fixos no [escopo de evidências M02](../../../docs/specs/pipelines-redirection-text/README.pt-BR.md) são testados pelo CI. Sem certificação de Git Bash, WSL ou emuladores.

Use editor com escolha explícita de encoding/finais de linha: crie utf8.txt com café e LF, utf8-copy.txt idêntico, bom.txt com BOM UTF-8 e LF, crlf.txt sem BOM e CRLF. POSIX `od -An -tx1 -v utf8.txt`; `cmp -s utf8.txt utf8-copy.txt`; compare bom.txt e crlf.txt separadamente. CMD `fc /b utf8.txt utf8-copy.txt`; compare variantes. PowerShell `[BitConverter]::ToString([IO.File]::ReadAllBytes((Get-Item -LiteralPath utf8.txt).FullName))`; repita para variantes; `Get-Content -Encoding UTF8 -LiteralPath utf8.txt`.

## Resultados esperados

UTF-8 LF é 63 61 66 C3 A9 0A; BOM acrescenta EF BB BF; CRLF troca 0A final por 0D 0A. Cópias iguais comparam iguais; outras variantes diferem. cmp e fc retornam 1 nessas diferenças.

## Erros comuns

Nunca remova CR/LF nem decodifique cegamente antes de comparar bytes. Não dependa de echo para fixtures Unicode.

## Segurança

Confira localização absoluta, arquivos regulares e destinos ausentes antes de criar. Nunca redirecione para entrada, sistema ou arquivos pessoais; sem elevação. Preserve origem e sentinela separada.

## Atividade guiada

Compare as três variantes e explique por que igualdade visual não é igualdade binária.

## Resumo

Escolha encoding explicitamente e compare bytes separados do texto decodificado.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Ordenação e transformação](../transform-text/README.pt-BR.md)
