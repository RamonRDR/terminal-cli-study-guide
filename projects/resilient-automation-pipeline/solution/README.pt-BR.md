# Resilient Automation Pipeline: solução de referência

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Como usar esta página

Termine primeiro a sua versão. Esta é uma resposta completa, não a única: compare o que ela confere e o que ela deixa intacto, não as palavras. Ela tem quatro etapas: validar, olhar, preparar e publicar.

## A solução

| Shell | Arquivo | Comando, a partir da raiz |
| --- | --- | --- |
| Bash | [solution.sh](solution.sh) | `bash ../solution.sh` |
| Zsh | [solution.sh](solution.sh) | `zsh ../solution.sh` |
| CMD | [solution.cmd](solution.cmd) | `cmd /d /c ..\solution.cmd` |
| Windows PowerShell 5.1 | [solution.ps1](solution.ps1) | `powershell -NoProfile -File ..\solution.ps1` |
| PowerShell 7 | [solution.ps1](solution.ps1) | `pwsh -NoProfile -File ..\solution.ps1` |

Salve o script uma pasta acima da raiz privada, para que ele nunca apareça no inventário. Se copiar o texto do CMD à mão, salve com fim de linha CRLF. Não mude a política de execução: se ela bloquear o script, apenas leia o exemplo. Para injetar a falha, acrescente o argumento inject ao comando.

Os testes unitários executam exatamente estes arquivos. A CI cobre Bash no Linux, e CMD, PowerShell 5.1 e PowerShell 7 no Windows. O Zsh foi testado só no Linux, fora da CI. O macOS não é verificado.

## Resultados esperados

Depois de uma execução correta, result.txt tem uma linha:

```text
total=5
```

| Situação | Status | Saída | Raiz depois |
| --- | --- | --- | --- |
| Entrada válida, sem resultado | 0 | `published` | result.txt é novo, sem stage.txt |
| Repetição | 0 | `unchanged` | Intacta |
| inject, com ou sem resultado anterior | 7 | `error=injected` | Intacta, sem stage.txt |
| Registro malformado, ID repetido, terceiro registro ou registro em branco, sem quebra de linha final | 2 | `error=input` | Intacta |
| Registros válidos com outro total | 2 | `error=total` | Intacta |
| result.txt tem outro conteúdo | 2 | `error=result-conflict` | Intacta |
| stage.txt já existe | 2 | `error=stage-exists` | Intacta |
| Argumento desconhecido | 2 | `error=mode` | Intacta |

No CMD as linhas de entrada e o resultado terminam com CRLF. Nos outros shells o resultado termina com LF. Não misture shells na mesma raiz.

O status 9 indica uma falha inesperada, como uma escrita negada. Pare e inspecione a raiz antes de tentar de novo.

## Por que funciona

- result.txt nunca tem conteúdo parcial. O trabalho acontece em stage.txt, e a renomeação só vem depois que os bytes preparados são relidos e comparados.
- O total é calculado a partir da entrada, e o registro esperado é escrito à parte. Se a soma estivesse errada, a comparação encontraria.
- No CMD, SET /P lê só a primeira linha e FOR /F pula linhas em branco. O script compara o SHA-256 do registro, então uma linha a mais não passa despercebida.
- A repetição ainda valida a entrada e o resultado anterior. Ela só pula a escrita.
- O script remove stage.txt só se esta execução o criou. Um arquivo que já estava lá pode ser evidência de outra falha, então ele para.

## Evidências para entregar

- Shell e versão, comando exato, status, stdout e stderr de cada execução.
- Uma linha para cada fase: entrada válida, total calculado, preparação verificada, resultado publicado.
- Bytes e horário de modificação de result.txt, iguais depois da repetição e depois da falha injetada.
- orders.txt intacto em todas as raízes, e a sentinela externa também.
- O limite: isto protege contra falhas no meio da execução, não contra outro programa escrevendo na mesma raiz.

## Outras respostas boas

- Um trap no Bash ou no Zsh que remove o stage.txt próprio em qualquer saída.
- Um log separado das fases, fora da raiz.
- Não basta: escrever direto em result.txt e apagar se falhar. Um bom resultado anterior se perderia.

## Navegação

[Voltar ao projeto](../README.pt-BR.md)
