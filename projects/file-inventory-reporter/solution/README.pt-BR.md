# File Inventory Reporter: solução de referência

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Como usar esta página

Termine primeiro a sua versão. Esta é uma resposta completa, não a única: compare o que ela confere e o que ela deixa intacto, não as palavras. Ela mostra o relatório só quando o inventário inteiro está certo.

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

Com os dois arquivos da fixture, toda execução retorna status 0 e este relatório:

```text
data/a.txt|1
data/demo report.txt|3
count=2
```

Uma entrada a mais, oculta ou ausente, um diretório ou outro tamanho retorna status 2, nenhum relatório e `error=unexpected-inventory`. O diretório data fica intacto.

O status 9 indica uma falha inesperada, como uma escrita negada. Pare e inspecione a raiz antes de tentar de novo.

## Por que funciona

- Os caminhos e tamanhos vêm do disco. As linhas esperadas são escritas à parte e servem só para a comparação.
- Entradas ocultas contam. Um * simples no Bash, ou DIR sem /a no CMD, não as veria e o relatório pareceria certo.
- Os nomes nunca são divididos no espaço: aspas no Bash e no Zsh, delims= no CMD, -LiteralPath no PowerShell.
- A ordem não depende do idioma do sistema: LC_ALL=C no Bash e no Zsh, ordenação ordinal no PowerShell. DIR /on no CMD basta para estes dois nomes fixos, não para qualquer conjunto.

## Evidências para entregar

- Shell e versão, comando exato, status, stdout e stderr de cada execução.
- O tamanho de cada arquivo medido com outro comando, como ls -l ou dir.
- Os dois relatórios da raiz válida, idênticos, e data intacto entre eles.
- Uma rejeição para cada contraste: extra.txt, um arquivo ausente e um tamanho errado.

## Outras respostas boas

- Um relatório salvo em um arquivo fora de data, em vez de stdout.
- Uma mensagem específica para cada rejeição, desde que nenhum relatório seja aceito.
- Não basta: imprimir as três linhas esperadas depois de conferir só que os arquivos existem.

## Navegação

[Voltar ao projeto](../README.pt-BR.md)
