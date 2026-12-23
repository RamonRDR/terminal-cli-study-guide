# Cross-Platform Health Check: solução de referência

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Como usar esta página

Termine primeiro a sua versão. Esta é uma resposta completa, não a única: compare o que ela confere e o que ela deixa intacto, não as palavras. A versão em PowerShell confere o cmd.exe, então é só para Windows.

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

Com a fixture, o status é 0 e o relatório tem quatro linhas. As duas primeiras dependem da máquina. Um exemplo do Linux:

```text
os=linux
shell=bash 5.2.21(1)-release
tool=OK
read=OK
```

No Windows a primeira linha é os=windows, e a segunda começa com shell=cmd ou shell=powershell, seguido da versão. No CMD esse número é a compilação do Windows.

Se health.txt não existir ou tiver outros bytes, o status é 2, não há relatório e o stderr tem `error=read`. As outras verificações falham do mesmo modo, com os, shell ou tool na mensagem.

O status 9 indica uma falha inesperada, como uma escrita negada. Pare e inspecione a raiz antes de tentar de novo.

## Por que funciona

- O relatório só é impresso no fim, depois de todas as verificações. Um relatório parcial não pode ser confundido com um saudável.
- O sistema e a versão são observados na execução. O script lê a variável do shell que o executa, não $SHELL, que indica o shell de login.
- O caminho da ferramenta é comparado com o arquivo de sistema conhecido. Ele nunca é executado nem impresso, porque um caminho pode conter o nome do usuário.
- OK tem um sentido restrito: esta ferramenta foi encontrada e este arquivo foi lido. Não diz nada sobre disco, memória ou rede.

## Evidências para entregar

- Shell e versão, comando exato, status, stdout e stderr de cada execução.
- O sistema e a versão confirmados por outro comando, como uname -s e bash --version, ou ver.
- A rejeição sem health.txt e a raiz intacta.
- Uma tabela de comparação só com os sistemas que você realmente usou. Marque os outros como não testados.

## Outras respostas boas

- Mais detalhes no campo shell, se não tiver caminho, nome de usuário ou da máquina.
- Uma lista das verificações que falharam em vez de só a primeira, sempre com status 2.
- Não basta: uname -a ou systeminfo. Eles mostram o nome da máquina e muito mais do que o projeto permite.

## Navegação

[Voltar ao projeto](../README.pt-BR.md)
