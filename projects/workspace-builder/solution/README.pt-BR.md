# Workspace Builder: solução de referência

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Como usar esta página

Termine primeiro a sua versão. Esta é uma resposta completa, não a única: compare o que ela confere e o que ela deixa intacto, não as palavras. Ela cria o workspace só em uma raiz vazia.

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
| Raiz vazia | 0 | `created` | Os três diretórios e o arquivo READY |
| Workspace exato já existe | 0 | `unchanged` | Intacta |
| Qualquer outra coisa: output é um arquivo, falta um diretório, há uma entrada a mais ou outros bytes | 2 | `error=conflict` | Intacta |

O status 9 indica uma falha inesperada, como uma escrita negada. Pare e inspecione a raiz antes de tentar de novo.

## Por que funciona

- Uma só verificação, exact_workspace, responde a duas perguntas: o trabalho já está feito e a criação deu certo. A mensagem de sucesso só sai depois dela.
- Uma raiz que não está vazia nem exata é um conflito. O script decide isso antes da primeira escrita, então não há nada a desfazer.
- O arquivo é comparado por bytes. Um READY com quebra de linha final tem seis bytes e é rejeitado.
- A criação recusa um arquivo existente: noclobber no Bash e no Zsh, CreateNew no PowerShell. O CMD não tem equivalente, então depende da verificação da raiz vazia e de um único escritor.

## Evidências para entregar

- Shell e versão, comando exato, status, stdout e stderr de cada execução.
- Inventário com tipos, tamanhos e horários de modificação antes da primeira execução, depois dela e depois da repetição. Os dois últimos são iguais.
- Na raiz em conflito, output ainda tem os quatro bytes KEEP e não existe outra entrada.
- A sentinela externa, igual antes e depois.

## Outras respostas boas

- Outra mensagem ou outros nomes para as funções, com os mesmos três status.
- Não basta: mkdir -p seguido de uma escrita. Parece repetível, mas aceita uma árvore parcial e regrava o arquivo.

## Navegação

[Voltar ao projeto](../README.pt-BR.md)
