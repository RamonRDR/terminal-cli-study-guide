# Backup & Restore Utility: solução de referência

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Como usar esta página

Termine primeiro a sua versão. Esta é uma resposta completa, não a única: compare o que ela confere e o que ela deixa intacto, não as palavras. Ela confere os três diretórios antes da primeira cópia.

## A solução

| Shell | Arquivo | Comando, a partir da raiz |
| --- | --- | --- |
| Bash | [solution.sh](solution.sh) | `bash ../solution.sh` |
| Zsh | [solution.sh](solution.sh) | `zsh ../solution.sh` |
| CMD | [solution.cmd](solution.cmd) | `cmd /d /c ..\solution.cmd` |
| Windows PowerShell 5.1 | [solution.ps1](solution.ps1) | `powershell -NoProfile -File ..\solution.ps1` |
| PowerShell 7 | [solution.ps1](solution.ps1) | `pwsh -NoProfile -File ..\solution.ps1` |

Salve o script uma pasta acima da raiz privada, para que ele nunca apareça no inventário. Se copiar o texto do CMD à mão, salve com fim de linha CRLF. Não mude a política de execução: se ela bloquear o script, apenas leia o exemplo.

Os testes unitários executam exatamente estes arquivos. A CI cobre Bash no Linux, e CMD, PowerShell 5.1 e PowerShell 7 no Windows. O Zsh foi testado só no Linux, fora da CI. O macOS não é verificado.

## Resultados esperados

| Situação | Status | Saída | Raiz depois |
| --- | --- | --- | --- |
| Só source | 0 | `restored` | source intacto; backup e restored com os mesmos dois arquivos |
| source e um backup válido | 0 | `restored` | Só restored é novo |
| Os três diretórios, todos válidos | 0 | `already-verified` | Intacta |
| source não é a fixture | 2 | `error=source` | Intacta |
| Backup com ABD em vez de ABC | 2 | `error=backup` | Intacta, sem o diretório restored |
| restored está ocupado | 2 | `error=restored` | Intacta, KEEP continua lá |
| restored existe sem backup | 2 | `error=backup-missing` | Intacta |

O status 9 indica uma falha inesperada, como uma escrita negada. Pare e inspecione a raiz antes de tentar de novo.

## Por que funciona

- Um backup só serve se puder ser restaurado. O backup é verificado antes de qualquer restauração.
- Os bytes são comparados, não os tamanhos. ABD tem o mesmo tamanho de ABC, três bytes.
- Os três diretórios são comparados com a mesma fixture. Se cada um é igual a ela, eles são iguais entre si.
- Os arquivos são copiados pelo nome para um diretório que esta execução criou. Não há curinga, recursão nem sobrescrita.

## Evidências para entregar

- Shell e versão, comando exato, status, stdout e stderr de cada execução.
- Inventário e SHA-256 dos seis arquivos. Cada nome tem o mesmo hash nos três diretórios.
- Horários de modificação iguais antes e depois da repetição.
- Os dois contrastes, cada um na sua própria raiz.
- O que fazer depois do status 9: manter source, inspecionar o diretório incompleto, remover só os arquivos que você reconhece e executar de novo.

## Outras respostas boas

- Comparar hashes em vez de bytes, ou comparar cada cópia direto com source.
- Comandos separados de backup e restauração, se a restauração verificar o backup de novo.
- Não basta: confiar no status de cp ou copy. Ele diz que a cópia terminou, não que a origem era a esperada.

## Navegação

[Voltar ao projeto](../README.pt-BR.md)
